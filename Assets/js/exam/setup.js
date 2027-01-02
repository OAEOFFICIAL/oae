/** The JAMB practice page: choose what to do, then start the CBT. */
(async function () {
  'use strict';
  const X = window.OAEExam, C = window.OAECBT, app = document.getElementById('exam-app'), P = new URLSearchParams(location.search);
  const PAPERS = ['waec', 'neco', 'gce', 'nabteb'], exam = (P.get('exam') || '').toLowerCase();

  // WAEC, NECO, GCE and NABTEB are past-question papers, and Post-UTME has its own page
  if (PAPERS.includes(exam)) { const s = P.get('subject'); location.replace(`/quizzes/papers/?exam=${exam}${s ? '&subject=' + encodeURIComponent(s) : ''}`); return; }
  if (exam === 'post-utme') { location.replace('/quizzes/post-utme/'); return; }

  let index;
  try { index = await X.load('index'); } catch (e) { app.innerHTML = '<p class="xm-say">The questions could not load. Check your internet connection, then refresh this page.</p>'; return; }
  const subs = index.subjects, ids = Object.keys(subs).filter(id => id !== 'general-paper'), others = ids.filter(id => id !== 'english');
  // Opens by itself once 10 novel questions are in the bank
  const novelCount = subs.english.topics['Reading text'] || 0, novelOpen = novelCount >= 10;
  // OAE's own practice questions, from the study notes. They are kept apart from the past questions.
  const ours = index.oae || {}, num = n => n.toLocaleString('en');
  const KINDS = { past: 'Past questions', oae: 'OAE practice questions', both: 'Both together' };
  // Without a confirmed exam year we do not call a question a past question
  const pastName = id => subs[id].years.length ? KINDS.past : 'Other practice questions';
  const size = (id, kind) => (kind === 'oae' ? 0 : kind === 'past' ? subs[id].past : subs[id].count) + (kind === 'past' || !ours[id] ? 0 : ours[id].count);
  const opt = (v, t, on) => `<option value="${v}"${on ? ' selected' : ''}>${t}</option>`;

  // What the address asks for
  let subject = X.subjectId(P.get('subject')), four = X.GROUPS.science.slice(1), way = 'mock', preset = 'science';
  const group = { 'science-combination': 'science', 'art-combination': 'arts', 'arts-combination': 'arts', 'commercial-combination': 'commercial', 'tough-questions': 'science' }[subject];
  let level = { easy: 'easy', foundation: 'easy', beginner: 'easy', medium: 'medium', intermediate: 'medium', hard: 'hard', advanced: 'hard', expert: 'hard', master: 'hard', elite: 'hard' }[(P.get('difficulty') || '').toLowerCase()] || '';
  if (group) { preset = group; four = X.GROUPS[group].slice(1); if (subject === 'tough-questions') level = 'hard'; } else if (subs[subject]) way = P.get('mode') === 'study' || P.get('topic') || P.get('year') ? 'study' : 'subject';
  if (!subs[subject]) subject = 'english';

  const GROUP_NAMES = { science: 'Engineering, Computing, Sciences', medical: 'Medicine, Nursing, Pharmacy', arts: 'Law, English, Arts', commercial: 'Accounting, Business, Banking', social: 'Economics, Political Science', own: 'I will choose myself' };
  app.innerHTML = `
    <h1>JAMB practice</h1><p class="xm-lead">Practise on a screen like the real CBT. You see your score out of 400 and every correction.</p>
    <div class="resume"></div>
    <form class="xm-form">
      <fieldset><legend>What do you want to do?</legend><div class="xm-ways">
        <label><input type="radio" name="way" value="mock"><b>Full JAMB mock</b><span>4 subjects, 180 questions, 2 hours</span></label>
        <label><input type="radio" name="way" value="subject"><b>One subject</b><span>A timed test in the subject you choose</span></label>
        <label><input type="radio" name="way" value="study"><b>Study</b><span>No timer. See the answer after each question</span></label>
        <label${novelOpen ? '' : ' class="locked"'}><input type="radio" name="way" value="novel"${novelOpen ? '' : ' disabled'}><b>JAMB novel${novelOpen ? '' : ' <i>Coming soon</i>'}</b><span>${index.novel.title} by ${index.novel.author}</span></label></div></fieldset>
      <div data-for="mock" class="xm-form" style="margin:0"><label><span class="lab">What do you want to study?</span><select name="preset">${Object.entries(GROUP_NAMES).map(([k, v]) => opt(k, v, k === preset)).join('')}</select></label>
        <div><span class="lab">Your subjects</span><div class="xm-pickers"><select disabled aria-label="Subject 1">${opt('english', 'Use of English')}</select>${[0, 1, 2].map(i => `<select name="s${i}" aria-label="Subject ${i + 2}"></select>`).join('')}</div>
        <p class="xm-lead">Check the JAMB brochure for the exact subjects your course needs.</p></div></div>
      <div data-for="subject study"><label><span class="lab">Subject</span><select name="subject">${ids.map(id => opt(id, `${subs[id].name} (${num(size(id, 'both'))} questions)`, id === subject)).join('')}</select></label>
        <label class="kinds" style="display:block;margin-top:14px"><span class="lab">Which questions?</span><select name="kind"></select></label></div>
      <div data-for="study" class="xm-pickers"><label><span class="lab">Topic</span><select name="topic"></select></label><label><span class="lab">Year</span><select name="year"></select></label></div>
      <div data-for="subject study" class="xm-pickers"><label><span class="lab">Number of questions</span><select name="n"></select></label><label data-for="subject"><span class="lab">Level</span><select name="level">${opt('', 'Mixed')}${['easy', 'medium', 'hard'].map(l => opt(l, l[0].toUpperCase() + l.slice(1), l === level)).join('')}</select></label></div>
      <div data-for="novel" class="xm-pickers"><label><span class="lab">Number of questions</span><select name="nn">${[10, 20, 40, 60].map(k => opt(k, k === 10 ? '10 (like JAMB)' : k, k === 20)).join('')}</select></label>
        <label><span class="lab">Level</span><select name="nl">${opt('', 'Mixed', true)}${['easy', 'medium', 'hard'].map(l => opt(l, l[0].toUpperCase() + l.slice(1))).join('')}</select></label>
        <label><span class="lab">Chapter</span><select name="nc">${opt('', 'The whole novel', true)}${Array.from({ length: 11 }, (_, i) => opt(i + 1, `Chapter ${i + 1}`)).join('')}</select></label></div>
      <div class="about" aria-live="polite"></div>
      <div class="xm-acts" style="margin:0"><button class="xm-btn main go" type="submit">Start</button></div>
      <p class="xm-say err" role="alert" hidden></p>
    </form>`;
  const f = app.querySelector('form'), v = n => f.elements[n].value, about = app.querySelector('.about');
  f.elements.way.value = way;

  function fillFour() {
    four.forEach((id, i) => { f.elements['s' + i].innerHTML = others.map(o => opt(o, subs[o].name, o === id)).join(''); });
  }
  function fillKind(first) {
    const id = v('subject'), has = !!ours[id], ask = first && P.get('kind');
    const pick = has && KINDS[ask] ? ask : first && (P.get('topic') || P.get('year')) ? 'past' : !has || (id !== 'english' && subs[id].past >= 40) ? 'past' : 'both';
    f.elements.kind.innerHTML = Object.entries(KINDS).filter(([k]) => has || k === 'past').map(([k, t]) => opt(k, `${k === 'past' ? pastName(id) : t} (${num(size(id, k))})`, k === pick)).join('');
    app.querySelector('.kinds').hidden = !has; app.querySelector('.kinds').style.display = has ? 'block' : 'none';
  }
  function fillTopic(first) {
    const id = v('subject'), kind = v('kind'), s = { ...subs[id], count: size(id, kind) }, keep = first ? { topic: P.get('topic'), year: P.get('year') } : {};
    const line = ([t, n]) => opt(C.esc(t), `${C.esc(t)} (${n})`, t === keep.topic), group = (t, rows) => rows.length ? `<optgroup label="${t}">${rows.map(line).join('')}</optgroup>` : '';
    const mine = kind !== 'past' && ours[id] ? ours[id].topics : [], past = kind === 'oae' ? [] : Object.entries(s.topics);
    f.elements.topic.innerHTML = opt('', 'All topics') + (mine.length ? group(pastName(id), past) + group('OAE practice questions', mine.filter(t => !t[2])) + group('OAE practice: the basics', mine.filter(t => t[2])) : past.map(line).join(''));
    f.elements.year.disabled = kind === 'oae';
    f.elements.year.innerHTML = opt('', 'All years') + (kind === 'oae' ? [] : s.years).map(y => opt(y, y, String(y) === keep.year)).join('');
    const full = v('subject') === 'english' ? 60 : 40;
    f.elements.n.innerHTML = [10, 20, 40, 60].filter(n => n < full && n < s.count).concat(Math.min(full, s.count)).map((n, i, a) => opt(n, n === full ? `${n} (like JAMB)` : n, i === a.length - 1)).join('')
      + (s.count < full ? `<option disabled>${full} (opens when we have ${full} questions)</option>` : '');
  }
  function describe() {
    const w = f.elements.way.value;
    app.querySelectorAll('[data-for]').forEach(n => { n.hidden = !n.dataset.for.split(' ').includes(w); });
    const novel = novelOpen, eng = w === 'mock' || (w === 'subject' && v('subject') === 'english' && +v('n') === 60 && !v('level') && v('kind') === 'both');
    const plan = X.JAMB_ENGLISH.reduce((o, s) => { const k = s.label.split(':')[0]; let n = s.n; if (!novel) { if (s.part === 'novel') return o; if (s.part === 'comprehension' || s.part === 'grammar') n += 5; } o[k] = (o[k] || 0) + n; return o; }, {});
    const small = (w === 'mock' ? [0, 1, 2].map(i => v('s' + i)) : w === 'novel' ? [] : [v('subject')]).filter(id => id !== 'english' && (w === 'mock' ? subs[id].count : size(id, 'both')) < 40), one = w === 'subject' || w === 'study';
    about.innerHTML = (one && v('kind') !== 'past' && ours[v('subject')] ? '<p class="xm-say">OAE practice questions come from our study notes. We wrote them in the style of JAMB and WAEC. They are not past questions, and each one is labelled.</p>' : '') + (eng ? `<details class="xm-say"><summary>How your 60 English questions are shared</summary><ul class="xm-plan">${Object.entries(plan).map(([k, n]) => `<li><span>${k}</span><b>${n}</b></li>`).join('')}</ul>${novel ? '' : `<p class="xm-lead">JAMB also asks 10 questions from the ${index.novel.exam} novel, ${index.novel.title} by ${index.novel.author}. We don't have those yet, so you get extra comprehension and grammar questions in their place.</p>`}</details>` : '')
      + small.map(id => `<p class="xm-say">${subs[id].name} has only ${subs[id].count} questions for now. More are coming.</p>`).join('');
  }
  if (P.get('mode') === 'novel' && novelOpen) f.elements.way.value = 'novel';
  fillFour(); fillKind(true); fillTopic(true); describe();
  f.addEventListener('change', e => {
    if (e.target.name === 'preset' && e.target.value !== 'own') { four = X.GROUPS[e.target.value].slice(1); fillFour(); }
    if (/^s\d$/.test(e.target.name)) { f.elements.preset.value = 'own'; }
    if (e.target.name === 'subject') fillKind();
    if (e.target.name === 'subject' || e.target.name === 'kind') fillTopic();
    describe();
  });

  const err = m => { const e = app.querySelector('.err'); e.textContent = m || ''; e.hidden = !m; };
  f.addEventListener('submit', async e => {
    e.preventDefault(); err();
    const w = v('way'), go = f.querySelector('.go');
    const list = w === 'mock' ? ['english', v('s0'), v('s1'), v('s2')] : w === 'novel' ? ['english'] : [v('subject')];
    if (new Set(list).size < list.length) return err('Choose three different subjects.');
    go.disabled = true; go.textContent = 'Setting your questions';
    try {
      const used = X.seen(), n = +v('n');
      const want = id => w === 'mock' ? { n: id === 'english' ? 60 : 40, pattern: 'jamb', level: group && level && id !== 'english' ? level : '' }
        : w === 'novel' ? { n: Math.min(+v('nn'), novelCount), topic: 'Reading text', level: v('nl'), chapter: v('nc') } : w === 'study' ? { n, topic: v('topic'), year: v('year') } : { n, level: v('level'), pattern: n === 60 ? 'jamb' : '' };
      const kind = w === 'subject' || w === 'study' ? v('kind') : '', id = list[0];
      const mine = (kind === 'oae' || kind === 'both') && ours[id] ? await X.load('oae/' + id) : null;
      const set = (await Promise.all(list.map(id => X.load(id)))).map((b, i) => { const r = X.withOurs(b, mine, kind, want(list[i]), Math.random, used); return X.setSubject(r.bank, r.want, Math.random, used); });
      if (!set[0].items.length) throw new Error('empty');
      const total = set.reduce((t, s) => t + s.items.length, 0);
      C.start({ title: w === 'mock' ? 'JAMB mock exam' : w === 'novel' ? `JAMB novel: ${index.novel.title}` : `${set[0].name} ${w === 'study' ? 'study' : 'test'}`, mode: w === 'mock' ? 'exam' : w === 'study' ? 'study' : 'quiz', minutes: w === 'mock' ? X.JAMB.minutes : Math.max(5, Math.ceil(total * 2 / 3)), subjects: set, again: location.pathname + location.search });
    } catch (x) { err(x.message === 'empty' ? 'There are no questions for that topic and year together. Change one of them.' : 'The questions could not load. Check your internet connection, then try again.'); }
    go.disabled = false; go.textContent = 'Start';
  });
  resume(app.querySelector('.resume'));

  function resume(box) {
    const u = C.unfinished(); if (!u) return;
    box.innerHTML = `<div class="xm-say" style="margin-top:18px"><b>You have an unfinished exam: ${C.esc(u.exam.title)}</b><br>${u.exam.mode === 'study' ? '' : `${X.clock(u.state.left)} left. `}${Object.keys(u.state.answers).length} answered.<div class="xm-acts"><button type="button" class="xm-btn main yes">Continue</button><button type="button" class="xm-btn no">Remove it</button></div></div>`;
    box.querySelector('.yes').onclick = () => C.start(u.exam, u.state);
    box.querySelector('.no').onclick = () => { C.forget(); box.innerHTML = ''; };
  }
})();
