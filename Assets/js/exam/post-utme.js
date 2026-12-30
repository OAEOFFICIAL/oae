/** Post-UTME exam: same CBT as JAMB, set the way each school sets it. Needs post-utme-prep.js for the school list. */
(async function () {
  'use strict';
  const X = window.OAEExam, C = window.OAECBT, app = document.getElementById('exam-app'), P = new URLSearchParams(location.search);
  const id = P.get('school'), faculty = ['science', 'arts', 'commercial'].includes(P.get('faculty')) ? P.get('faculty') : 'science', study = P.get('mode') === 'study';
  const school = typeof schoolDatabase !== 'undefined' && schoolDatabase[id];
  if (!school) { location.replace('/quizzes/post-utme/'); return; }

  // The aggregate box on the result page
  C.after.school = (box, r, exam) => {
    const s = exam.school, need = { unilag: 20, oau: 10 }[s];
    box.innerHTML = `<h2>Work out your aggregate</h2><p class="xm-lead">This uses your practice score, so it is only an estimate. Confirm the formula and cut-off mark with the school.</p>
      <form class="xm-form" style="margin-top:14px"><div class="xm-pickers">${[['jamb', 'JAMB score (out of 400)', 400], ...(need ? [['olevel', `O'Level points (out of ${need})`, need]] : []), ['cut', 'Cut-off mark for your course (if you know it)', 100]].map(([n, t, m]) => `<label><span class="lab">${t}</span><input class="xm-btn" style="width:100%;justify-content:start;font-weight:400" type="number" step="any" name="${n}" min="0" max="${m}"${n === 'cut' ? '' : ' required'}></label>`).join('')}</div>
      <div><button class="xm-btn main">Calculate</button></div><p class="xm-say out" role="status" hidden></p></form>`;
    box.querySelector('form').onsubmit = e => {
      e.preventDefault(); const f = e.target.elements, j = +f.jamb.value, p = r.percentage / 100;
      const [score, how] = s === 'unilag' ? [j / 8 + p * 30 + +f.olevel.value, "JAMB ÷ 8, plus Post-UTME out of 30, plus O'Level out of 20"] : s === 'oau' ? [j / 8 + p * 40 + +f.olevel.value, "JAMB ÷ 8, plus Post-UTME out of 40, plus O'Level out of 10"]
        : ['unn', 'uniben', 'abu'].includes(s) ? [(j + p * 400) / 8, 'Average of JAMB and Post-UTME, both out of 400, as a percentage'] : [j / 8 + p * 50, 'JAMB ÷ 8, plus Post-UTME out of 50'];
      const o = box.querySelector('.out'), cut = parseFloat(f.cut.value); o.hidden = false;
      o.innerHTML = `<b>Estimated aggregate: ${score.toFixed(2)}</b><br>${how}.${isNaN(cut) ? '' : score >= cut ? ` That is ${(score - cut).toFixed(2)} above the cut-off you entered.` : ` That is ${(cut - score).toFixed(2)} below the cut-off you entered.`}`;
    };
  };

  let plan = X.schoolPlan(id, faculty);
  const chosen = study && P.get('subjects') ? P.get('subjects').split(',') : null;
  if (chosen) { const p = plan.filter(x => chosen.includes(x.id)); if (p.length) plan = p; }
  try {
    const index = await X.load('index'), own = index.schools[id] ? (await X.load('post-utme/' + id)).subjects : {}, used = X.seen();
    const banks = await Promise.all(plan.map(x => X.load(x.id)));
    const ours = plan.map(x => (own[x.id] || []).filter(q => !q.tag || q.tag === 'general' || q.tag === faculty));
    const set = () => plan.map((x, i) => X.setSubject(banks[i], { n: x.n, first: ours[i], tag: faculty }, Math.random, used));
    const mins = parseInt((school.time.match(/\d+/) || [30])[0], 10), total = plan.reduce((t, x) => t + x.n, 0);
    const extra = plan.reduce((t, x, i) => t + Math.max(0, x.n - ours[i].length), 0), u = C.unfinished();
    app.innerHTML = `<h1>${C.esc(school.name)}</h1><p class="xm-lead">${study ? 'Study session. No timer, and you see each answer as you go.' : `${total} questions in ${mins} minutes.`}</p>
      ${u && u.exam.school === id ? `<div class="xm-say"><b>You have an unfinished session here.</b><div class="xm-acts" style="margin-top:10px"><button type="button" class="xm-btn yes">Continue it</button></div></div>` : ''}
      <h2>Your paper</h2><ul class="xm-plan">${plan.map((x, i) => `<li><span>${C.esc(banks[i].name)}</span><b>${x.n} questions</b></li>`).join('')}</ul>
      ${extra ? `<p class="xm-say">${extra === total ? 'We do not have questions made for this school yet, so this paper uses JAMB-level questions.' : `${extra} of these ${total} questions come from our JAMB-level bank, because we have only a few made for this school.`}</p>` : ''}
      <div class="xm-acts"><button type="button" class="xm-btn main go">Start</button><a class="xm-btn" href="/quizzes/post-utme/">Change school</a></div>`;
    app.querySelector('.go').onclick = () => C.start({ title: `${school.name} ${study ? 'study' : 'mock'}`, mode: study ? 'study' : 'exam', historyMode: 'post-utme', minutes: study ? 0 : mins, subjects: set(), calculator: !/not allowed/i.test(school.calculator || ''), again: location.pathname + location.search, afterKind: 'school', school: id });
    const y = app.querySelector('.yes'); if (y) y.onclick = () => C.start(u.exam, u.state);
  } catch (e) { app.innerHTML = '<p class="xm-say">The questions could not load. Check your internet connection, then refresh this page.</p>'; }
})();
