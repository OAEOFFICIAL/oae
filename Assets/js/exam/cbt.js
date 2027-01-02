/** OAE CBT screen, used by JAMB practice and Post-UTME. Needs core.js. */
(function () {
  'use strict';
  const X = window.OAEExam, L = 'ABCDEFGH', PAPER = 'oae_cbt_paper', STATE = 'oae_cbt_state';
  const $ = (sel, el) => (el || document).querySelector(sel);
  const el = (html) => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } };
  const get = k => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } };
  const drop = () => { try { localStorage.removeItem(PAPER); localStorage.removeItem(STATE); localStorage.removeItem('oae_quiz_state'); } catch (e) { /* nothing to clear */ } };

  /* Maths signs: only loaded when a question needs them */
  let mathJax;
  function maths(node) {
    if (!/\\\(|\\\[|\$[^$\n]+\$/.test(node.textContent)) return;
    if (!mathJax) {
      window.MathJax = { tex: { inlineMath: [['$', '$'], ['\\(', '\\)']] }, startup: { typeset: false } };
      mathJax = new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js'; s.onload = ok; s.onerror = no; document.head.append(s); }).then(() => window.MathJax.startup.promise);
    }
    mathJax.then(() => window.MathJax.typesetPromise([node])).catch(() => {});
  }

  function candidate() { const u = get('oae_user') || {}; return u.fullName || u.fullname || u.name || 'Candidate'; }

  function reportLink(q, subject) {
    const plain = String(q.q).replace(/<[^>]+>/g, '');
    return `<a class="xm-report" href="mailto:oaeofficial123@gmail.com?subject=${encodeURIComponent('Question to check: ' + q.id)}&body=${encodeURIComponent(`Subject: ${subject}\nQuestion: ${plain}\n\nWhat is wrong with it?\n`)}">Report a mistake</a>`;
  }

  /* Students must always know which questions are ours and which are past questions */
  const source = q => q.oae ? '<span class="xm-ours">OAE practice question</span>' : q.year ? `<span>${q.year} past question</span>` : '';

  /* One finished question with its answer: used in review and in the past-question page */
  function answered(q, given, opt) {
    return `<div class="xm-opts">${q.o.map((o, i) => {
      const c = i === q.a ? 'right' : i === given ? 'wrong' : '';
      const say = i === q.a ? (given === i ? 'Your answer, correct' : 'Correct answer') : i === given ? 'Your answer' : '';
      return `<div class="xm-opt ${c}"><i>${L[i]}</i><span>${o}${say ? `<em>${say}</em>` : ''}</span></div>`;
    }).join('')}</div>${q.e ? `<div class="xm-why"><b>Explanation</b><br>${q.e}</div>` : ''}${opt === false ? '' : reportLink(q, opt || '')}`;
  }

  /**
   * exam: { title, mode:'exam'|'quiz'|'study', minutes, subjects:[from core], calculator, again:url, after(result, node) }
   */
  function start(exam, saved) {
    const root = el('<div class="xm xm-exam"></div>');
    const S = saved || { left: exam.minutes * 60, answers: {}, flags: {}, at: exam.subjects.map(() => 0), sub: 0 };
    const study = exam.mode === 'study', timed = !study && exam.minutes > 0;
    let deadline = Date.now() + S.left * 1000, timer, over = false, shownPassage = null;

    if (!saved) { drop(); put(PAPER, { ...exam, after: undefined, afterKind: exam.afterKind }); X.remember(exam.subjects.flatMap(s => s.items.map(q => q.id))); }
    const save = () => { if (!over) { if (timed) S.left = Math.max(0, Math.round((deadline - Date.now()) / 1000)); put(STATE, S); } };

    const others = [...document.body.children].filter(n => !['SCRIPT', 'STYLE', 'LINK'].includes(n.tagName));
    others.forEach(n => { n.dataset.xmHid = n.hidden ? '1' : ''; n.hidden = true; });
    document.body.classList.add('xm-open'); document.body.append(root); window.scrollTo(0, 0);

    root.innerHTML = `
      <header class="xm-bar"><div class="who"><b>${esc(candidate())}</b><span>${esc(exam.title)}</span></div>
        <div class="xm-time" role="timer" aria-label="Time left">${timed ? X.clock(S.left) : 'No timer'}</div>
        <button type="button" class="calc"${exam.calculator === false ? ' hidden' : ''} aria-label="Calculator">Calc<span class="long">ulator</span></button><button type="button" class="end">${study ? 'Finish' : 'Submit'}</button></header>
      <div class="xm-tabs" role="tablist" aria-label="Subjects"></div>
      <main class="xm-paper"><div class="xm-pass" tabindex="0" role="region" aria-label="Passage" hidden></div><section class="xm-q" aria-live="off"></section></main>
      <div class="xm-foot"><div class="xm-nav"><button type="button" class="xm-btn prev">Previous</button><button type="button" class="xm-btn main next">Next</button><span class="gapper"></span>
        <button type="button" class="xm-btn clear">Clear</button><button type="button" class="xm-btn flag" aria-pressed="false"><span>Mark<span class="long"> for later</span></span></button></div></div>
      <nav class="xm-grid" aria-label="Question numbers"></nav>
      <p class="xm-key"><span>Green: answered</span><span>Gold dot: marked for later</span><span class="xm-keys">Keys: A to D to answer, N next, P previous, S submit</span></p>
      <p class="xm-live" aria-live="assertive" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"></p>`;
    const sub = () => exam.subjects[S.sub], item = () => sub().items[S.at[S.sub]], id = q => X.key(sub(), q || item());

    function tabs() {
      const box = $('.xm-tabs', root);
      box.innerHTML = exam.subjects.map((s, i) => `<button type="button" role="tab" aria-selected="${i === S.sub}">${esc(s.name)}<small>${s.items.filter(q => S.answers[X.key(s, q)] !== undefined).length}/${s.items.length}</small></button>`).join('');
      [...box.children].forEach((b, i) => { b.onclick = () => { S.sub = i; draw(true); }; });
    }
    function grid() {
      const box = $('.xm-grid', root);
      box.innerHTML = sub().items.map((q, i) => { const k = id(q), d = S.answers[k] !== undefined, f = S.flags[k]; return `<button type="button" class="${d ? 'done' : ''}${f ? ' mark' : ''}${i === S.at[S.sub] ? ' now' : ''}" aria-label="Question ${i + 1}${d ? ', answered' : ''}${f ? ', marked for later' : ''}"${i === S.at[S.sub] ? ' aria-current="true"' : ''}>${i + 1}</button>`; }).join('');
      [...box.children].forEach((b, i) => { b.onclick = () => go(i); });
    }
    function draw(top) {
      const q = item(), k = id(), given = S.answers[k], n = S.at[S.sub], box = $('.xm-q', root), reveal = study && given !== undefined;
      box.innerHTML = `<div class="xm-meta"><b>Question ${n + 1} of ${sub().items.length}</b><span>${esc(q.section || (study ? q.topic : '') || '')}</span>${source(q)}</div>
        ${q.note ? `<p class="xm-note">${q.note}</p>` : ''}<p class="xm-stem" id="xm-stem">${q.q}</p>${q.img ? `<img class="xm-img" src="${esc(q.img)}" alt="Diagram for this question">` : ''}
        ${reveal ? answered(q, given, sub().name) : `<div class="xm-opts" role="radiogroup" aria-labelledby="xm-stem">${q.o.map((o, i) => `<button type="button" role="radio" aria-checked="${i === given}" class="xm-opt${i === given ? ' pick' : ''}"><i>${L[i]}</i><span>${o}</span></button>`).join('')}</div>`}`;
      if (!reveal) box.querySelectorAll('.xm-opt').forEach((b, i) => { b.onclick = () => choose(i); });
      const pane = $('.xm-pass', root), p = q.passage && sub().passages[q.passage], tag = p ? S.sub + q.passage : null;
      pane.hidden = !p; $('.xm-paper', root).classList.toggle('two', !!p);
      if (p && tag !== shownPassage) { pane.innerHTML = `<h3>${p.title || 'Read the passage'}</h3><p>${p.text}</p>`; pane.scrollTop = 0; maths(pane); }
      shownPassage = tag;
      if (p) pane.querySelectorAll('.gap').forEach(g => {
        const here = +g.dataset.gap === q.gap, it = sub().items.find(x => x.passage === q.passage && x.gap === +g.dataset.gap), a = it && S.answers[X.key(sub(), it)];
        g.classList.toggle('here', here); g.innerHTML = `(${g.dataset.gap}) ${a !== undefined && it ? it.o[a] : '______'}`;
        if (here) pane.scrollTop = Math.max(0, g.offsetTop - pane.offsetTop - pane.clientHeight / 2);
      });
      $('.prev', root).disabled = n === 0 && S.sub === 0; $('.next', root).disabled = n === sub().items.length - 1 && S.sub === exam.subjects.length - 1;
      $('.clear', root).disabled = given === undefined || study;
      const f = $('.flag', root); f.classList.toggle('on', !!S.flags[k]); f.setAttribute('aria-pressed', !!S.flags[k]);
      tabs(); grid(); maths(box); save();
      if (top) window.scrollTo(0, 0);
    }
    function choose(i) { const q = item(); if (i >= q.o.length || (study && S.answers[id()] !== undefined)) return; S.answers[id()] = i; draw(); const b = root.querySelectorAll('.xm-q .xm-opt')[i]; if (b && b.focus) b.focus({ preventScroll: true }); }
    function go(i) { S.at[S.sub] = i; draw(true); }
    function step(d) {
      const n = S.at[S.sub] + d;
      if (n >= 0 && n < sub().items.length) return go(n);
      if (S.sub + d < 0 || S.sub + d >= exam.subjects.length) return;
      S.sub += d; S.at[S.sub] = d > 0 ? 0 : sub().items.length - 1; draw(true);
    }

    const box = el(`<dialog class="xm"><h2>${study ? 'Finish this session?' : 'Submit your exam?'}</h2><p class="say"></p><table></table><div class="xm-acts"><button type="button" class="xm-btn back">Go back</button><button type="button" class="xm-btn main yes">${study ? 'Finish' : 'Submit now'}</button></div></dialog>`);
    root.append(box); $('.back', box).onclick = () => box.close(); $('.yes', box).onclick = () => { box.close(); finish(); };
    function ask() {
      const r = X.mark(exam.subjects, S.answers), miss = r.totalQuestions - r.answered;
      $('.say', box).textContent = miss ? `You have not answered ${miss} of ${r.totalQuestions} questions.` : 'You answered every question.';
      $('table', box).innerHTML = r.subjects.map(s => `<tr><td>${esc(s.name)}</td><td>${s.answered} of ${s.total} answered</td></tr>`).join(''); box.showModal();
    }

    let calc;
    $('.calc', root).onclick = () => { if (!calc) { calc = calculator(); root.append(calc); } else calc.hidden = !calc.hidden; };
    $('.end', root).onclick = ask; $('.prev', root).onclick = () => step(-1); $('.next', root).onclick = () => step(1);
    $('.clear', root).onclick = () => { delete S.answers[id()]; draw(); };
    $('.flag', root).onclick = () => { const k = id(); if (S.flags[k]) delete S.flags[k]; else S.flags[k] = 1; draw(); };
    const keys = e => {
      if (e.ctrlKey || e.metaKey || e.altKey || box.open || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName) || (calc && !calc.hidden && calc.contains(e.target))) return;
      const k = e.key.toLowerCase(), i = 'abcde'.indexOf(k);
      if (i >= 0 && k.length === 1) choose(i); else if (k === 'n' || k === 'arrowright') step(1); else if (k === 'p' || k === 'arrowleft') step(-1); else if (k === 's') ask(); else return;
      e.preventDefault();
    };
    document.addEventListener('keydown', keys);
    const leaving = () => save(); window.addEventListener('pagehide', leaving); document.addEventListener('visibilitychange', leaving);

    let warned = S.left <= 300, ticks = 0;
    function tick() {
      const left = Math.round((deadline - Date.now()) / 1000), t = $('.xm-time', root);
      t.textContent = X.clock(left); t.classList.toggle('low', left <= 300);
      if (left <= 300 && !warned) { warned = true; $('.xm-live', root).textContent = 'Five minutes left.'; }
      if (left <= 0) return finish(true);
      if (++ticks % 10 === 0) save();
    }
    if (timed) timer = setInterval(tick, 500);

    function finish(timeUp) {
      if (over) return; over = true; clearInterval(timer);
      document.removeEventListener('keydown', keys); window.removeEventListener('pagehide', leaving); document.removeEventListener('visibilitychange', leaving);
      if (box.open) box.close(); drop();
      const used = timed ? exam.minutes * 60 - Math.max(0, Math.round((deadline - Date.now()) / 1000)) : 0;
      const r = X.mark(exam.subjects, S.answers); if (r.answered) X.saveHistory(r, exam.historyMode || exam.mode, exam.title);
      results(root, exam, S.answers, r, { timeUp, used });
    }
    draw(true);
    return { finish };
  }

  function calculator() {
    const c = el('<div class="xm-calc" role="group" aria-label="Calculator"><output>0</output><div></div></div>'), out = $('output', c); let s = '', done = false;
    'C ( ) ÷ 7 8 9 × 4 5 6 − 1 2 3 + 0 . √ ='.split(' ').forEach(k => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = k; if (k === '=') b.className = 'eq';
      b.onclick = () => {
        if (k === 'C') s = ''; else if (k === '=') {
          try { const v = Function('"use strict";return (' + s.replace(/√(\d+\.?\d*|\([^()]*\))/g, 'Math.sqrt($1)').replace(/÷/g, '/').replace(/×/g, '*').replace(/−/g, '-') + ')')(); s = Number.isFinite(v) ? String(+v.toPrecision(10)).replace('-', '−') : ''; if (!s) { out.textContent = 'Error'; return; } } catch (e) { s = ''; out.textContent = 'Error'; return; } done = true;
        } else { if (done && /[\d.√(]/.test(k)) s = ''; done = false; s += k; }
        out.textContent = s || '0';
      }; $('div', c).append(b);
    });
    return c;
  }

  function results(root, exam, answers, r, how) {
    document.body.classList.remove('xm-open'); document.querySelectorAll('.quiz-navbar').forEach(n => { n.hidden = false; });
    const weak = r.subjects.flatMap((s, i) => Object.entries(s.topics).map(([t, v]) => ({ t, s: s.name, ...v, read: X.notesFor(exam.subjects[i], v) }))).filter(x => x.total >= 2 && x.correct / x.total < .6).sort((a, b) => a.correct / a.total - b.correct / b.total || b.total - a.total).slice(0, 6);
    root.className = 'xm xm-page';
    const mins = Math.round(how.used / 60);
    root.innerHTML = `<h1 tabindex="-1">${how.timeUp ? 'Time is up. Here is your result.' : 'Your result'}</h1><p class="xm-lead">${esc(exam.title)}${how.used ? `. You used ${mins < 1 ? 'less than a minute' : mins + (mins === 1 ? ' minute' : ' minutes')} of ${exam.minutes}.` : ''}</p>
      <div class="xm-score"><strong>${r.totalMarks}<small> / ${r.maxMarks}</small></strong><span>${r.totalCorrect} correct out of ${r.totalQuestions}. ${r.answered < r.totalQuestions ? `${r.totalQuestions - r.answered} not answered.` : 'You answered every question.'}</span></div>
      <p class="xm-lead">Each subject is marked over 100. This is a practice score, so your real exam score may differ.</p>
      <h2>Your subjects</h2><div class="xm-subs">${r.subjects.map(s => `<div><span>${esc(s.name)}</span><b>${s.marks}/100</b><div class="bar"><i style="width:${s.marks}%"></i></div><small>${s.correct} correct, ${s.answered - s.correct} wrong, ${s.total - s.answered} not answered</small></div>`).join('')}</div>
      ${weak.length ? `<h2>Read these topics again</h2>${weak.some(x => x.read.length) ? '<p class="xm-lead">These notes teach the questions you missed.</p>' : ''}<ul class="xm-weak">${weak.map(x => `<li><span>${esc(x.t)}${r.subjects.length > 1 ? `, ${esc(x.s)}` : ''}</span><b>${x.correct} of ${x.total}</b>${x.read.length ? `<span class="xm-read">${x.read.map(n => `<a href="${esc(n.u)}">${esc(n.t)}<small>${n.missed} missed</small></a>`).join('')}</span>` : ''}</li>`).join('')}</ul>` : ''}
      <div class="after"></div>
      <div class="xm-acts"><a class="xm-btn main" href="${esc(exam.again || '/quizzes/practice/')}">Try another</a><button type="button" class="xm-btn print">Print or save as PDF</button><a class="xm-btn" href="/quizzes/">All quizzes</a></div>
      <h2>Check your answers</h2><div class="xm-seg pick"></div><div class="list"></div>`;
    const bar = $('.pick', root), list = $('.list', root); let show = r.totalCorrect < r.totalQuestions ? 'wrong' : 'all', only = 0;
    const kinds = { wrong: 'Wrong', skip: 'Not answered', right: 'Correct', all: 'All' };
    function drawList() {
      const s = exam.subjects[only], st = q => { const a = answers[X.key(s, q)]; return a === undefined ? 'skip' : a === q.a ? 'right' : 'wrong'; };
      bar.innerHTML = (exam.subjects.length > 1 ? exam.subjects.map((x, i) => `<button type="button" data-s="${i}" aria-pressed="${i === only}">${esc(x.name)}</button>`).join('') : '') + Object.entries(kinds).map(([k, v]) => `<button type="button" data-k="${k}" aria-pressed="${k === show}">${v} (${s.items.filter(q => k === 'all' || st(q) === k).length})</button>`).join('');
      bar.querySelectorAll('button').forEach(b => { b.onclick = () => { if (b.dataset.k) show = b.dataset.k; else only = +b.dataset.s; drawList(); }; });
      const rows = s.items.map((q, i) => [q, i]).filter(([q]) => show === 'all' || st(q) === show);
      list.innerHTML = rows.length ? rows.map(([q, i]) => { const p = q.passage && s.passages[q.passage]; return `<article class="xm-item"><div class="xm-meta"><b>Question ${i + 1}</b><span>${esc(q.section || q.topic || '')}</span>${source(q)}</div>${p ? `<details><summary>Show the passage</summary><p>${p.text}</p></details>` : ''}${q.note ? `<p class="xm-note">${q.note}</p>` : ''}<p class="xm-stem">${q.q}</p>${q.img ? `<img class="xm-img" src="${esc(q.img)}" alt="Diagram for this question">` : ''}${answered(q, answers[X.key(s, q)], s.name)}</article>`; }).join('') : '<p class="xm-lead">Nothing here.</p>';
      maths(list);
    }
    drawList(); $('.print', root).onclick = () => { show = 'all'; drawList(); window.print(); };
    if (exam.afterKind && window.OAECBT.after[exam.afterKind]) window.OAECBT.after[exam.afterKind]($('.after', root), r, exam);
    window.scrollTo(0, 0); $('h1', root).focus({ preventScroll: true });
  }

  /* An exam that was closed before it was submitted */
  function unfinished() { const p = get(PAPER), s = get(STATE); return p && s && p.subjects && p.subjects.length && (p.mode === 'study' || s.left > 0) ? { exam: p, state: s } : null; }

  window.OAECBT = { start, unfinished, forget: drop, answered, maths, esc, el, reportLink, after: {} };
})();
