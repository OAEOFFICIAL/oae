/* Full-length notes: the quiz, the story and the "Mark as read" button. */
{
const $ = i => document.getElementById(i), ALL = JSON.parse($('qdata').textContent);
let Q = ALL;
let at = 0, got = 0, on = -1;
/* Some quizzes have passages. q[4] is the passage, and q[5] is the proof in it, or the number of a gap. */
const PS = $('pdata') ? JSON.parse($('pdata').textContent) : null;
const paint = done => {
  const q = Q[at], P = PS[q[4]], fresh = on !== q[4]; on = q[4];
  let h = `<p class="pn">Passage ${on + 1} of ${PS.length}</p><h3>${P[0]}</h3>` + P[1].map(x => `<p>${x}</p>`).join('');
  if (done && Array.isArray(q[5])) q[5].forEach(x => { h = h.replace(x, () => `<mark>${x}</mark>`); });
  $('ps').innerHTML = h;
  $('ps').querySelectorAll('.gp').forEach(g => { const k = Q.findIndex(x => x[4] === on && x[5] === +g.dataset.g); if (k < at || (done && k === at)) { g.textContent = Q[k][1][Q[k][2]]; g.classList.add('in'); } if (k === at) g.classList.add('now'); });
  return fresh;
};
const show = () => {
  const q = Q[at]; $('qn').textContent = `Question ${at + 1} of ${Q.length}`; $('qt').innerHTML = q[0]; $('qy').textContent = ''; $('next').hidden = true; $('qo').textContent = '';
  const fresh = PS && paint(false);
  q[1].forEach((t, i) => { const b = document.createElement('button'), k = document.createElement('b'), s = document.createElement('span'); b.type = 'button'; k.textContent = 'ABCD'[i]; s.innerHTML = t; b.append(k, s); b.onclick = () => pick(i); $('qo').append(b); });
  return fresh;
};
const pick = i => {
  const q = Q[at], bs = [...$('qo').children], ok = i === q[2]; bs.forEach(b => { b.disabled = true; }); bs[q[2]].className = 'ok'; if (ok) got++; else bs[i].className = 'no';
  $('qy').innerHTML = (ok ? 'Correct. ' : 'Not this one. The answer is ' + 'ABCD'[q[2]] + '. ') + q[3]; if (PS) paint(true); $('next').textContent = at === Q.length - 1 ? 'See my score' : 'Next question'; $('next').hidden = false;
};
$('next').onclick = () => {
  if (at === Q.length) { at = got = 0; on = -1; if (PS) $('ps').hidden = false; show(); if (PS) $('ps').scrollIntoView(); return; }
  if (++at < Q.length) { const fresh = show(); (fresh ? $('ps') : $('qt')).focus({ preventScroll: true }); if (fresh) $('ps').scrollIntoView(); return; }
  if (PS) $('ps').hidden = true; const r = got / Q.length; $('qn').textContent = 'Your score'; $('qt').textContent = `${got} out of ${Q.length}. ` + (r >= .9 ? 'You understand this topic very well.' : r >= .6 ? 'Good work. Read the parts you missed, then try again.' : 'Read the note again slowly, then try again. It gets easier.');
  $('qo').textContent = $('qy').textContent = ''; $('next').textContent = 'Start again';
  if (lv) { const b = lv.children[level], k = `${location.pathname}|${level}`; best[k] = Math.max(best[k] || 0, got); save(); paintBest(); if (level < 2 && r >= .6) { $('qy').textContent = `Good. You are ready for ${lv.children[level + 1].firstChild.textContent}. Tap it above.`; } }
};
/* Easy, Medium and Hard. Each level has its own questions, and the best score stays on this phone. */
const lv = $('lv'); let level = 0, best = {};
try { best = JSON.parse(localStorage.oaeBest || '{}'); } catch {}
/* Notes moved from /quizzes/study-notes/ to /learn/ in January 2027. Scores saved under the old address still count. */
Object.keys(best).forEach(k => { if (k.startsWith('/quizzes/study-notes/')) { const m = k.replace('/quizzes/study-notes/', '/learn/'); best[m] = Math.max(best[m] || 0, best[k]); delete best[k]; } });
const save = () => { try { localStorage.oaeBest = JSON.stringify(best); } catch {} };
const paintBest = () => [...lv.children].forEach((b, i) => { const v = best[`${location.pathname}|${i}`]; b.lastChild.textContent = v === undefined ? `${b.dataset.n} questions` : `Best: ${v} of ${b.dataset.n}`; });
const setLevel = i => { level = i; const n = [...lv.children].map(b => +b.dataset.n), from = n.slice(0, i).reduce((a, b) => a + b, 0); Q = ALL.slice(from, from + n[i]); at = got = 0; [...lv.children].forEach((b, k) => b.setAttribute('aria-pressed', k === i)); $('lt').textContent = lv.children[i].dataset.t; show(); };
if (lv) { [...lv.children].forEach((b, i) => { b.onclick = () => setLevel(i); }); paintBest(); setLevel(0); } else show();

document.querySelectorAll('.story').forEach(box => {
  const all = [...box.querySelectorAll('.ch')], tell = box.nextElementSibling; let n = 0, right = 0;
  all.forEach(c => [...c.children].forEach(b => { b.onclick = () => {
    const ok = b.textContent === c.dataset.a; [...c.children].forEach(x => { x.disabled = true; if (x.textContent === c.dataset.a) x.className = 'ok'; }); if (ok) right++; else b.className = 'no';
    tell.textContent = ++n < all.length ? (ok ? 'Correct.' : `The right one is "${c.dataset.a}".`) : `You got ${right} out of ${all.length}.`;
  }; }));
});

const d = $('done'), ids = d.dataset.s.split(' '), list = () => { try { return JSON.parse(localStorage[d.dataset.k] || '[]'); } catch { return []; } };
const mark = () => { const l = list(), r = ids.every(x => l.includes(x)); d.setAttribute('aria-pressed', r); d.textContent = r ? 'Read. Tap to undo' : 'Mark as read'; };
d.onclick = () => { const l = list(), r = ids.every(x => l.includes(x)), rest = l.filter(x => !ids.includes(x)); try { localStorage[d.dataset.k] = JSON.stringify(r ? rest : [...rest, ...ids]); } catch {} mark(); };
mark();

/* Word banks: hide the meanings, then tap one to see it. */
document.querySelectorAll('.cover').forEach(b=>{b.onclick=()=>{const k=b.nextElementSibling,h=k.classList.toggle('hid');b.setAttribute('aria-pressed',h);b.textContent=h?'Show the answers':'Hide the answers and test me';k.querySelectorAll('.open').forEach(x=>x.classList.remove('open'))}});
document.addEventListener('click',e=>{const x=e.target.closest('.hid .mean b');if(x)x.classList.add('open')});

/* Words that speak. The voice belongs to the phone or computer, so a British voice is used when there is one. */
const syn = window.speechSynthesis, hears = document.querySelectorAll('.hear');
if (hears.length) {
  let voice = null;
  const find = () => { const v = syn ? syn.getVoices() : [], of = r => v.find(x => r.test(x.lang.replace('_', '-'))); voice = of(/^en-GB/i) || of(/^en-(AU|NZ|ZA|IE|NG|KE)/i) || of(/^en/i) || null; };
  if (syn) { find(); if (syn.addEventListener) syn.addEventListener('voiceschanged', find); }
  window.oaeSay = (t, b) => {
    if (!syn || !window.SpeechSynthesisUtterance) { document.documentElement.classList.add('novoice'); return; }
    syn.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; if (voice) u.voice = voice; u.rate = .8;
    if (b) { b.classList.add('on'); u.onend = u.onerror = () => b.classList.remove('on'); setTimeout(() => b.classList.remove('on'), 4000); } syn.speak(u);
  };
  document.addEventListener('click', e => { const b = e.target.closest('.hear'); if (b) window.oaeSay(b.dataset.t, b); });
}
}
