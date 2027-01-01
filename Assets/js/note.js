/* Full-length notes: the quiz, the story and the "Mark as read" button. */
{
const $ = i => document.getElementById(i), Q = JSON.parse($('qdata').textContent);
let at = 0, got = 0;
const show = () => {
  const q = Q[at]; $('qn').textContent = `Question ${at + 1} of ${Q.length}`; $('qt').textContent = q[0]; $('qy').textContent = ''; $('next').hidden = true; $('qo').textContent = '';
  q[1].forEach((t, i) => { const b = document.createElement('button'), k = document.createElement('b'), s = document.createElement('span'); b.type = 'button'; k.textContent = 'ABCD'[i]; s.textContent = t; b.append(k, s); b.onclick = () => pick(i); $('qo').append(b); });
};
const pick = i => {
  const q = Q[at], bs = [...$('qo').children], ok = i === q[2]; bs.forEach(b => { b.disabled = true; }); bs[q[2]].className = 'ok'; if (ok) got++; else bs[i].className = 'no';
  $('qy').innerHTML = (ok ? 'Correct. ' : 'Not this one. The answer is ' + 'ABCD'[q[2]] + '. ') + q[3]; $('next').textContent = at === Q.length - 1 ? 'See my score' : 'Next question'; $('next').hidden = false;
};
$('next').onclick = () => {
  if (at === Q.length) { at = got = 0; show(); return; }
  if (++at < Q.length) { show(); $('qt').focus({ preventScroll: true }); return; }
  const r = got / Q.length; $('qn').textContent = 'Your score'; $('qt').textContent = `${got} out of ${Q.length}. ` + (r >= .9 ? 'You understand this topic very well.' : r >= .6 ? 'Good work. Read the parts you missed, then try again.' : 'Read the note again slowly, then try again. It gets easier.');
  $('qo').textContent = $('qy').textContent = ''; $('next').textContent = 'Start again';
};
show();

document.querySelectorAll('.story').forEach(box => {
  const all = [...box.querySelectorAll('.ch')], tell = box.nextElementSibling; let n = 0, right = 0;
  all.forEach(c => [...c.children].forEach(b => { b.onclick = () => {
    const ok = b.textContent === c.dataset.a; [...c.children].forEach(x => { x.disabled = true; if (x.textContent === c.dataset.a) x.className = 'ok'; }); if (ok) right++; else b.className = 'no';
    tell.textContent = ++n < all.length ? (ok ? 'Correct.' : `The right one is "${c.dataset.a}".`) : `You got ${right} out of ${all.length}.`;
  }; }));
});

const d = $('done'), list = () => { try { return JSON.parse(localStorage.oaeEnglishRead || '[]'); } catch { return []; } };
const mark = () => { const r = list().includes(d.dataset.s); d.setAttribute('aria-pressed', r); d.textContent = r ? 'Read. Tap to undo' : 'Mark as read'; };
d.onclick = () => { const s = d.dataset.s, l = list(); try { localStorage.oaeEnglishRead = JSON.stringify(l.includes(s) ? l.filter(x => x !== s) : [...l, s]); } catch {} mark(); };
mark();
}
