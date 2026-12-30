/** WAEC, NECO, GCE and NABTEB: past-question papers. Objective first, theory below, answers when the student asks. */
(async function () {
  'use strict';
  const X = window.OAEExam, C = window.OAECBT, app = document.getElementById('exam-app'), P = new URLSearchParams(location.search), L = 'ABCDEFGH', PAGE = 20;
  const EXAMS = { waec: 'WAEC', neco: 'NECO', gce: 'GCE', nabteb: 'NABTEB' };
  let exam = EXAMS[(P.get('exam') || '').toLowerCase()] ? P.get('exam').toLowerCase() : 'waec', index, data, list = [], page = 0, test = false, marked = false, all = false, picked = {}, open = new Set(), loading = 0;
  try { index = await X.load('index'); } catch (e) { app.innerHTML = '<p class="xm-say">The questions could not load. Check your internet connection, then refresh this page.</p>'; return; }
  const subs = index.subjects, ids = Object.keys(subs).filter(i => i !== 'general-paper');
  let subject = X.subjectId(P.get('subject')), topic = '', year = P.get('year') || ''; if (!ids.includes(subject)) subject = 'english';
  const opt = (v, t, on) => `<option value="${C.esc(v)}"${on ? ' selected' : ''}>${C.esc(t)}</option>`, say = id => id === 'english' ? 'English Language' : subs[id].name;

  app.innerHTML = `<h1></h1><p class="xm-lead">Read the questions like a past question. Open an answer when you want it, or test yourself and mark it at the end.</p>
    <form class="xm-form"><fieldset><legend>Exam</legend><div class="xm-seg">${Object.entries(EXAMS).map(([k, v]) => `<label><input type="radio" name="exam" value="${k}">${v}</label>`).join('')}</div></fieldset>
    <div class="xm-pickers"><label><span class="lab">Subject</span><select name="subject">${ids.map(i => opt(i, say(i), i === subject)).join('')}</select></label>
      <label class="py"><span class="lab">Paper</span><select name="year"></select></label><label><span class="lab">Topic</span><select name="topic"></select></label></div></form>
    <div class="paper"></div>`;
  const f = app.querySelector('form'), out = app.querySelector('.paper'); f.elements.exam.value = exam; f.onsubmit = e => e.preventDefault();

  // Years without a paper show as locked. A year opens by itself once its file is in quizzes/data/papers
  const YEARS = Array.from({ length: 10 }, (_, i) => new Date().getFullYear() - i);
  const real = () => index.papers.filter(p => p.exam === exam && p.subject === subject).sort((a, b) => b.year - a.year);
  async function load() {
    const turn = ++loading, papers = real(), one = papers.find(p => String(p.year) === String(year)); if (!one) year = '';
    f.elements.year.innerHTML = opt('', 'OAE practice paper', !one) + [...new Set([...papers.map(p => p.year), ...YEARS])].sort((a, b) => b - a).map(y => { const p = papers.find(x => x.year === y); return p ? opt(y, `${EXAMS[exam]} ${y}`, p === one) : `<option disabled>${EXAMS[exam]} ${y} (coming soon)</option>`; }).join('');
    app.querySelector('h1').textContent = `${EXAMS[exam]} ${say(subject)}`; document.title = `${EXAMS[exam]} ${say(subject)} questions and answers | OAE`;
    history.replaceState(null, '', `?exam=${exam}&subject=${subject}${year ? '&year=' + year : ''}`);
    out.innerHTML = '<p class="xm-lead">Loading the questions</p>';
    let d; try { d = await X.load(one ? one.file.replace('.json', '') : subject); } catch (e) { if (turn === loading) out.innerHTML = '<p class="xm-say">The questions could not load. Check your internet connection, then choose the subject again.</p>'; return; }
    if (turn !== loading) return;
    data = d; topic = ''; const t = {}; d.questions.forEach(q => { if (q.part !== 'novel' && q.topic) t[q.topic] = (t[q.topic] || 0) + 1; });
    f.elements.topic.innerHTML = opt('', 'All topics') + Object.entries(t).sort((a, b) => b[1] - a[1]).map(([k, n]) => opt(k, `${k} (${n})`)).join('');
    reset(); draw(one);
  }
  function reset() { list = data.questions.filter(q => q.part !== 'novel' && (!topic || q.topic === topic)); page = 0; marked = all = false; picked = {}; open = new Set(); }

  function draw(one) {
    one = one === undefined ? year : one;
    out.innerHTML = `${one ? '' : `<p class="xm-say">These are OAE practice questions. Most come from JAMB past questions on the same topics, because ${real().length ? `this is not a real ${EXAMS[exam]} paper. Choose a year above for the real ones` : `we don't have full ${EXAMS[exam]} papers yet. Each year will open here when it is ready`}.</p>`}
      <div class="xm-tools"><button type="button" class="xm-btn mode">${test ? 'Back to reading' : 'Test myself'}</button><button type="button" class="xm-btn all"></button>${data.theory.length ? '<a class="xm-btn" href="#theory">Go to theory</a>' : ''}</div>
      <h2 id="objective">Objective questions</h2><div class="score"></div><div class="obj"></div>
      <h2 id="theory" ${data.theory.length ? '' : 'hidden'}>Theory questions</h2><p class="xm-lead" ${data.theory.length ? '' : 'hidden'}>Try each one on paper before you open the answer.</p><div class="th"></div>${data.theory.length ? '' : `<h2>Theory questions</h2><p class="xm-say">Coming soon for ${C.esc(say(subject))}.</p>`}`;
    out.querySelector('.mode').onclick = () => { test = !test; marked = all = false; picked = {}; open = new Set(); page = 0; draw(); };
    out.querySelector('.all').onclick = () => { all = !all; if (!all) open = new Set(); drawObj(); drawTheory(); };
    drawObj(); drawTheory();
  }
  const shown = q => test ? marked : all || open.has(q.id);
  function drawObj() {
    const box = out.querySelector('.obj'), pages = Math.max(1, Math.ceil(list.length / PAGE)), part = list.slice(page * PAGE, page * PAGE + PAGE), btn = out.querySelector('.all');
    btn.hidden = test; btn.textContent = all ? 'Hide all answers' : 'Show all answers'; let last = null;
    box.innerHTML = (part.map((q, i) => {
      const n = page * PAGE + i + 1, p = q.passage && data.passages[q.passage], head = p && q.passage !== last ? `<div class="xm-set"><h3>${p.title || 'Read this passage, then answer the questions'}</h3><p>${p.text}</p></div>` : ''; last = q.passage || null;
      const pick = picked[q.id];
      return `${head}<article class="xm-item" data-i="${page * PAGE + i}"><div class="xm-meta"><b>${n}.</b>${q.topic ? `<span>${C.esc(q.topic)}</span>` : ''}${q.year ? `<span>${q.year}</span>` : ''}</div>${q.note ? `<p class="xm-note">${q.note}</p>` : ''}<p class="xm-stem">${q.q}</p>${q.img ? `<img class="xm-img" src="${C.esc(q.img)}" alt="Diagram for this question">` : ''}
        ${shown(q) ? C.answered(q, pick, say(subject)) : `<div class="xm-opts">${q.o.map((o, j) => test ? `<button type="button" class="xm-opt${pick === j ? ' pick' : ''}" aria-pressed="${pick === j}" data-o="${j}"><i>${L[j]}</i><span>${o}</span></button>` : `<div class="xm-opt"><i>${L[j]}</i><span>${o}</span></div>`).join('')}</div>`}
        ${test || all ? '' : `<div class="xm-acts" style="margin-top:12px"><button type="button" class="xm-btn see" aria-expanded="${open.has(q.id)}">${open.has(q.id) ? 'Hide answer' : 'Show answer'}</button></div>`}</article>`;
    }).join('') || '<p class="xm-lead">No objective questions here yet.</p>')
      + (pages > 1 ? `<div class="xm-pager"><button type="button" class="xm-btn back"${page ? '' : ' disabled'}>Previous page</button><span>Page ${page + 1} of ${pages}</span><button type="button" class="xm-btn fwd"${page < pages - 1 ? '' : ' disabled'}>Next page</button></div>` : '')
      + (test && !marked && list.length ? '<div class="xm-acts"><button type="button" class="xm-btn main done">Mark this page</button></div>' : '');
    box.querySelectorAll('.xm-item').forEach(a => {
      const q = list[+a.dataset.i], see = a.querySelector('.see');
      if (see) see.onclick = () => { open.has(q.id) ? open.delete(q.id) : open.add(q.id); drawObj(); const again = box.querySelector(`[data-i="${a.dataset.i}"] .see`); if (again) again.focus({ preventScroll: true }); };
      a.querySelectorAll('[data-o]').forEach(b => { b.onclick = () => { picked[q.id] = +b.dataset.o; a.querySelectorAll('[data-o]').forEach(x => { x.classList.toggle('pick', x === b); x.setAttribute('aria-pressed', x === b); }); }; });
    });
    const turn = d => { page += d; if (test) { marked = false; picked = {}; } out.querySelector('.score').innerHTML = ''; drawObj(); out.querySelector('#objective').scrollIntoView(); };
    if (pages > 1) { box.querySelector('.back').onclick = () => turn(-1); box.querySelector('.fwd').onclick = () => turn(1); }
    const done = box.querySelector('.done'); if (done) done.onclick = () => {
      const s = { id: subject, name: say(subject), items: part }, ans = {}; part.forEach(q => { if (picked[q.id] !== undefined) ans[X.key(s, q)] = picked[q.id]; });
      const r = X.mark([s], ans); marked = true; if (r.answered) X.saveHistory(r, exam, `${EXAMS[exam]} ${say(subject)}`); drawObj();
      out.querySelector('.score').innerHTML = `<div class="xm-score" role="status"><strong>${r.totalCorrect}<small> / ${r.totalQuestions}</small></strong><span>${r.percentage}% on this page. ${r.totalQuestions - r.answered ? `${r.totalQuestions - r.answered} not answered. ` : ''}The corrections are below.</span></div>`;
      out.querySelector('#objective').scrollIntoView();
    };
    C.maths(box);
  }
  function drawTheory() {
    const box = out.querySelector('.th');
    box.innerHTML = data.theory.map((t, i) => { const on = all || open.has(t.id); return `<article class="xm-item"><div class="xm-meta"><b>${i + 1}.</b>${t.topic ? `<span>${C.esc(t.topic)}</span>` : ''}${t.marks ? `<span>${t.marks} marks</span>` : ''}</div><p class="xm-stem">${C.esc(t.q)}</p>
      ${t.a ? (all && !test ? '' : `<button type="button" class="xm-btn" data-t="${C.esc(t.id)}" aria-expanded="${on}">${on ? 'Hide answer' : 'Show answer'}</button>`) : '<p class="xm-lead">The answer is not ready yet.</p>'}${on && t.a ? `<div class="xm-why"><b>Model answer</b><div class="xm-model">${C.esc(t.a)}</div></div>` : ''}</article>`; }).join('');
    box.querySelectorAll('[data-t]').forEach(b => { b.onclick = () => { const k = b.dataset.t; open.has(k) ? open.delete(k) : open.add(k); drawTheory(); const a = box.querySelector(`[data-t="${k}"]`); if (a) a.focus({ preventScroll: true }); }; });
    C.maths(box);
  }

  f.addEventListener('change', e => {
    exam = f.elements.exam.value; const s = f.elements.subject.value;
    if (e.target.name === 'topic') { topic = e.target.value; reset(); draw(); return; }
    if (e.target.name === 'year') year = e.target.value; else if (s !== subject) year = '';
    subject = s; load();
  });
  load();
})();
