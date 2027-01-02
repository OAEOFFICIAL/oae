/**
 * OAE exam core. No page code in here: it loads questions, sets papers and marks them.
 * It also runs in Node, so tools/test_exam.mjs can test it.
 */
(function (root) {
  'use strict';

  const BANK = '/quizzes/bank/';

  // JAMB Use of English, 2027 syllabus: 60 questions
  const JAMB_ENGLISH = [
    { part: 'comprehension', n: 5, label: 'Comprehension', passage: true },
    { part: 'cloze', n: 10, label: 'Cloze passage', passage: true },
    { part: 'novel', n: 10, label: 'Reading text' },
    { part: 'interpretation', n: 5, label: 'Sentence interpretation' },
    { part: 'antonym', n: 5, label: 'Antonyms' },
    { part: 'synonym', n: 5, label: 'Synonyms' },
    { part: 'grammar', n: 10, label: 'Basic grammar' },
    { part: 'vowel', n: 2, label: 'Oral forms: vowels' },
    { part: 'consonant', n: 2, label: 'Oral forms: consonants' },
    { part: 'rhyme', n: 2, label: 'Oral forms: rhymes' },
    { part: 'stress', n: 2, label: 'Oral forms: word stress' },
    { part: 'emphatic', n: 2, label: 'Oral forms: emphatic stress' }
  ];
  const LEXIS = ['interpretation', 'antonym', 'synonym', 'grammar'];

  const JAMB = { minutes: 120, english: 60, other: 40, marks: 100 };

  const GROUPS = {
    science: ['english', 'mathematics', 'physics', 'chemistry'],
    medical: ['english', 'biology', 'physics', 'chemistry'],
    arts: ['english', 'literature', 'government', 'crs'],
    commercial: ['english', 'mathematics', 'economics', 'accounting'],
    social: ['english', 'mathematics', 'economics', 'government']
  };

  const ALIASES = { 'english-language': 'english', maths: 'mathematics', agriculture: 'agricultural-science', 'literature-in-english': 'literature' };
  const subjectId = id => { const s = String(id || '').trim().toLowerCase(); return ALIASES[s] || s; };

  /* ---------- loading ---------- */
  const cache = new Map();
  function load(name) {
    if (!cache.has(name)) {
      cache.set(name, fetch(`${BANK}${name}.json`).then(r => {
        if (!r.ok) throw new Error(`Could not load ${name} (${r.status})`);
        return r.json();
      }).catch(e => { cache.delete(name); throw e; }));
    }
    return cache.get(name);
  }

  /* ---------- remembering what a student has seen ---------- */
  const SEEN = 'oae_seen_questions';
  function seen() { try { return JSON.parse(localStorage.getItem(SEEN)) || {}; } catch (e) { return {}; } }
  function remember(ids) {
    try {
      const s = seen(); ids.forEach(id => { s[id] = (s[id] || 0) + 1; });
      localStorage.setItem(SEEN, JSON.stringify(s));
    } catch (e) { /* storage is full or blocked: the quiz still works */ }
  }

  /* ---------- picking ---------- */
  function shuffle(list, rng) {
    const a = list.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rng() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  // Questions the student has met least come first
  const fresh = (list, used, rng) => shuffle(list, rng).sort((a, b) => (used[a.id] || 0) - (used[b.id] || 0));

  // Share n questions between topics by the size of each topic
  function acrossTopics(pool, n, used, rng) {
    if (pool.length <= n) return shuffle(pool, rng);
    const topics = new Map();
    pool.forEach(q => { const t = q.topic || 'General'; if (!topics.has(t)) topics.set(t, []); topics.get(t).push(q); });
    const share = [...topics.values()].map(list => { const want = n * list.length / pool.length; return { list, take: Math.floor(want), rest: want % 1 }; });
    let left = n - share.reduce((s, x) => s + x.take, 0);
    share.map(x => [x, Math.pow(rng(), 1 / (x.rest || 1e-9))]).sort((a, b) => b[1] - a[1]).forEach(([x]) => { if (left > 0 && x.take < x.list.length) { x.take++; left--; } });
    return shuffle(share.flatMap(x => fresh(x.list, used, rng).slice(0, x.take)), rng);
  }

  function onePassage(pool, n, used, rng, skip) {
    const sets = new Map();
    pool.forEach(q => { if (!skip.has(q.passage)) { if (!sets.has(q.passage)) sets.set(q.passage, []); sets.get(q.passage).push(q); } });
    const best = shuffle([...sets.values()].filter(s => s.length >= n), rng)
      .sort((a, b) => a.reduce((s, q) => s + (used[q.id] || 0), 0) / a.length - b.reduce((s, q) => s + (used[q.id] || 0), 0) / b.length)[0];
    if (!best) return [];
    skip.add(best[0].passage);
    const chosen = new Set(fresh(best, used, rng).slice(0, n));
    return best.filter(q => chosen.has(q));
  }

  // JAMB pattern. If there are no novel questions yet, their 10 places go to a second passage and more grammar.
  function jambEnglish(bank, used, rng) {
    const by = part => bank.questions.filter(q => q.part === part);
    const skip = new Set(), hasNovel = by('novel').length >= 10, out = [];
    JAMB_ENGLISH.forEach(s => {
      if (s.part === 'novel' && !hasNovel) return;
      let n = s.n;
      if (!hasNovel && s.part === 'grammar') n += 5;
      const pick = s.passage ? onePassage(by(s.part), n, used, rng, skip) : fresh(by(s.part), used, rng).slice(0, n);
      out.push(...pick.map(q => ({ ...q, section: s.label })));
      if (!hasNovel && s.part === 'comprehension') out.push(...onePassage(by(s.part), 5, used, rng, skip).map(q => ({ ...q, section: s.label })));
    });
    return { items: out, hasNovel };
  }

  // Keep "All of the above" last, and never move options that the explanation calls by letter
  function shuffleOptions(q, rng) {
    if (/\boptions?\s+\(?[A-E]\b|\([a-e]\)/i.test(q.e || '')) return q;
    const fixed = /\b(all|none|both|neither|any)\b.*\b(above|these|options)\b/i;
    // JAMB now gives four options, so an old question with five loses one wrong option
    let idx = q.o.map((_, i) => i);
    if (idx.length > 4 && !/\b(I|II|III|IV)\b/.test(q.q)) { const out = shuffle(idx.filter(i => i !== q.a && !fixed.test(q.o[i])), rng).slice(0, idx.length - 4); idx = idx.filter(i => !out.includes(i)); }
    const free = shuffle(idx.filter(i => !fixed.test(q.o[i])), rng);
    const order = idx.map(i => fixed.test(q.o[i]) ? i : free.shift());
    return { ...q, o: order.map(i => q.o[i]), a: order.indexOf(q.a) };
  }

  /**
   * Set one subject.
   * want: { n, pattern:'jamb', level, topic, year, first:[questions to use before the bank], tag }
   */
  function setSubject(bank, want, rng, used) {
    rng = rng || Math.random; used = used || {};
    let pool = bank.questions, note = '', items;
    const jambPattern = bank.subject === 'english' && want.pattern === 'jamb' && !want.topic && !want.year && !want.level;
    if (jambPattern) {
      const r = jambEnglish(bank, used, rng); items = r.items;
      if (!r.hasNovel) note = 'novel';
    } else {
      if (want.topic) pool = pool.filter(q => q.topic === want.topic);
      if (want.chapter !== undefined && want.chapter !== '') pool = pool.filter(q => q.ch === +want.chapter);
      if (want.year) pool = pool.filter(q => q.year === +want.year);
      if (want.tag) pool = pool.filter(q => !q.tag || q.tag === 'general' || q.tag === want.tag);
      if (want.level) {
        const at = pool.filter(q => q.level === want.level);
        if (at.length >= 5) pool = at; else note = 'level';
      }
      const first = fresh(want.first || [], used, rng).slice(0, want.n);
      const taken = new Set(first.map(q => q.q));
      let rest = pool.filter(q => !taken.has(q.q));
      const need = want.n - first.length, more = [];
      if (bank.subject === 'english') {
        // Passage questions must stay together, so they are picked as a set
        if (!want.topic && !want.year && need >= 15) more.push(...onePassage(rest.filter(q => q.part === 'comprehension'), 5, used, rng, new Set()));
        if (want.topic || want.year) {
          const loose = rest.filter(q => !q.passage), skip = new Set(); let set;
          while (more.length < need && (set = onePassage(rest.filter(q => q.passage), 1, used, rng, skip)).length) {
            const id = set[0].passage; more.push(...rest.filter(q => q.passage === id));
          }
          more.push(...fresh(loose, used, rng)); more.splice(need);
          rest = [];
        } else rest = rest.filter(q => LEXIS.includes(q.part));
      }
      items = more.concat(rest.length ? acrossTopics(rest, Math.max(0, need - more.length), used, rng) : []).slice(0, need).concat(first);
      if (first.length) items = items.filter(q => q.passage).concat(shuffle(items.filter(q => !q.passage), rng));
    }
    const passages = {};
    items.forEach(q => { if (q.passage) passages[q.passage] = bank.passages[q.passage]; });
    return { id: bank.subject, name: bank.name, items: items.map(q => shuffleOptions(q, rng)), passages, notes: bank.notes || {}, note };
  }

  /* ---------- past questions, OAE's own questions, or both ---------- */
  // kind: '' (the bank as it is), 'past', 'oae' or 'both'. The topics marked basic are only used when a student chooses them.
  function withOurs(bank, mine, kind, want, rng, used) {
    if (!kind) return { bank, want };
    if (kind === 'past') return { bank: { ...bank, questions: bank.questions.filter(q => !q.oae) }, want: { ...want, pattern: '' } };
    const own = mine ? mine.questions.filter(q => want.topic || !q.basic) : [], notes = { ...bank.notes, ...(mine || {}).notes };
    if (kind === 'oae') return { bank: { ...bank, notes, questions: own }, want: { ...want, pattern: '', year: '' } };
    if (want.pattern === 'jamb' && !want.level && bank.subject === 'english') return { bank, want };
    if (want.topic || want.year) return { bank: { ...bank, notes, questions: bank.questions.concat(own) }, want };
    // A mixed test is half past questions and half ours, as far as we have them
    const fits = q => !want.level || q.level === want.level, past = bank.questions.filter(q => !q.oae && fits(q)).length;
    const take = want.n - Math.min(Math.floor(want.n / 2), past);
    return { bank: { ...bank, notes, questions: bank.questions.filter(q => !q.oae) }, want: { ...want, first: acrossTopics(own.filter(fits), take, used, rng) } };
  }

  /* ---------- marking ---------- */
  // answers: { questionId: optionIndex }. Every subject is marked over 100, whatever its number of questions.
  function mark(subjects, answers) {
    const out = subjects.map(s => {
      const topics = {}; let correct = 0, answered = 0;
      s.items.forEach(q => {
        const t = q.section || q.topic || 'General', a = answers[key(s, q)];
        topics[t] = topics[t] || { correct: 0, total: 0, notes: {} }; topics[t].total++;
        if (a !== undefined && a !== null) answered++;
        if (a === q.a) { correct++; topics[t].correct++; } else if (q.n) topics[t].notes[q.n] = (topics[t].notes[q.n] || 0) + 1;
      });
      const total = s.items.length;
      return { id: s.id, name: s.name, correct, answered, total, marks: total ? Math.round(correct / total * JAMB.marks) : 0, totalMarks: JAMB.marks, topics };
    });
    const sum = k => out.reduce((n, s) => n + s[k], 0), total = sum('total');
    return { subjects: out, totalCorrect: sum('correct'), answered: sum('answered'), totalQuestions: total, totalMarks: sum('marks'), maxMarks: sum('totalMarks'), percentage: total ? Math.round(sum('correct') / total * 1000) / 10 : 0 };
  }
  // The notes that teach the questions a student missed in one topic, the most missed first
  const notesFor = (subject, topic) => Object.entries(topic.notes || {}).filter(([n]) => (subject.notes || {})[n]).sort((x, y) => y[1] - x[1]).slice(0, 4).map(([n, missed]) => ({ ...subject.notes[n], missed }));
  // The subject is part of the key, so two subjects can never share an answer
  const key = (s, q) => `${s.id}|${q.id}`;

  function saveHistory(result, mode, title) {
    try {
      const list = JSON.parse(localStorage.getItem('oae_quiz_history')) || [];
      list.push({
        id: 'quiz_' + Date.now(), timestamp: new Date().toISOString(), mode, title, percentage: result.percentage, totalCorrect: result.totalCorrect,
        totalQuestions: result.totalQuestions, totalMarks: result.totalMarks, maxMarks: result.maxMarks,
        subjects: result.subjects.map(({ id, name, correct, total, marks, totalMarks }) => ({ id, name, correct, total, marks, totalMarks }))
      });
      localStorage.setItem('oae_quiz_history', JSON.stringify(list));
      return true;
    } catch (e) { return false; }
  }

  /* ---------- Post-UTME: what each school sets ---------- */
  function schoolPlan(school, faculty) {
    const four = { science: ['english', 'mathematics', 'physics', 'chemistry'], arts: ['english', 'literature', 'government', 'crs'], commercial: ['english', 'mathematics', 'economics', 'accounting'] }[faculty] || GROUPS.science;
    const p = (...x) => x.map(([id, n]) => ({ id, n })), [a, b, c, d] = four;
    switch (school) {
      case 'unilag': return p(['mathematics', 15], ['english', 15], ['general-paper', 10]);
      case 'unilorin': case 'lasu': return p(['english', 20], ['mathematics', 15], ['general-paper', 15]);
      case 'oau': return p(['general-paper', 10], [a, 10], [b, 10], [c, 10]);
      case 'ui': return p([a, 25], [b, 25], [c, 25], [d, 25]);
      case 'unn': return p([a, 15], [b, 15], [c, 15], [d, 15]);
      case 'abu': return p(['english', 15], ['mathematics', 15], ['general-paper', 10], [c, 10]);
      case 'uniben': return p(['english', 25], ['general-paper', 25], [b, 25], [c, 25]);
      case 'funaab': return p(['english', 15], ['mathematics', 15], ['biology', 15], ['chemistry', 15]);
      case 'futa': return p(['english', 15], ['mathematics', 15], ['physics', 10], ['chemistry', 10]);
      case 'uniport': return p(['english', 15], ['mathematics', 15], [c, 10], [d, 10]);
      default: return p([a, 15], [b, 15], [c, 10], [d, 10]);
    }
  }

  const clock = sec => {
    const s = Math.max(0, Math.round(sec)), h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), two = n => String(n).padStart(2, '0');
    return h ? `${h}:${two(m)}:${two(s % 60)}` : `${two(m)}:${two(s % 60)}`;
  };

  const api = { JAMB, JAMB_ENGLISH, GROUPS, LEXIS, subjectId, load, seen, remember, shuffle, setSubject, withOurs, mark, notesFor, key, saveHistory, schoolPlan, clock };
  root.OAEExam = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
