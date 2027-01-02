/* The Learn page: one line that becomes each subject, the counts, and the search */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var line = $('line'), tip = $('tip'), N = 420, keys = [].slice.call(document.querySelectorAll('.lr-pick button')), now = null, run = 0, timer = 0;
  /* Each drawing is one line, so any drawing can turn into any other one */
  var orbit = function () { var d = ''; for (var k = 0; k < 3; k++) for (var i = 0; i <= 120; i++) { var t = i / 120 * Math.PI * 2, a = k * Math.PI / 3, x = 150 * Math.cos(t), y = 50 * Math.sin(t); d += (i ? 'L' : 'M') + (200 + x * Math.cos(a) - y * Math.sin(a)).toFixed(1) + ' ' + (150 + x * Math.sin(a) + y * Math.cos(a)).toFixed(1); } return d; };
  var D = {
    english: line.getAttribute('d'),
    mathematics: 'M30 176L62 158L112 262L172 40L372 40M220 110L330 230M330 110L220 230',
    biology: 'M60 268C90 236 120 206 150 176C88 120 150 40 352 34C350 220 250 250 150 176C210 140 260 100 306 74',
    chemistry: 'M158 30L242 30M226 30L226 112L324 250Q332 270 308 270L92 270Q68 270 76 250L174 112L174 30M120 190Q160 170 200 190T280 190',
    physics: orbit(),
    government: 'M50 110L200 34L350 110ZM78 110L78 226M128 110L128 226M178 110L178 226M222 110L222 226M272 110L272 226M322 110L322 226M50 226L350 226M34 260L366 260',
    economics: 'M50 30L50 260L360 260M70 60C120 170 210 220 340 232M70 232C180 220 270 150 326 52',
    commerce: 'M60 120L84 50L316 50L340 120Q312 150 284 120Q256 150 228 120Q200 150 172 120Q144 150 116 120Q88 150 60 120M76 138L76 262L324 262L324 138M110 262L110 180L170 180L170 262M206 180L292 180L292 226L206 226Z',
    accounting: 'M40 60L360 60M200 60L200 262M62 96L170 96M62 130L150 130M62 164L170 164M230 96L338 96M230 130L318 130M62 220L170 220M230 220L338 220M62 232L170 232M230 232L338 232',
    literature: 'M70 46Q200 84 330 46Q344 170 290 222Q200 300 110 222Q56 170 70 46M112 122Q140 98 168 122M232 122Q260 98 288 122M118 176Q200 262 282 176Q200 212 118 176'
  };
  var P = {}, tmp = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  function pts(k) { /* the same number of dots on every drawing; a lifted pen is kept as a gap */
    if (P[k]) return P[k]; var parts = D[k].match(/M[^M]+/g).map(function (d) { tmp.setAttribute('d', d); return [d, tmp.getTotalLength()]; }), all = parts.reduce(function (s, x) { return s + x[1]; }, 0), out = [], left = N;
    parts.forEach(function (x, i) { var n = i === parts.length - 1 ? left : Math.round(N * x[1] / all); left -= n; tmp.setAttribute('d', x[0]); for (var j = 0; j < n; j++) { var q = tmp.getPointAtLength(x[1] * j / (n - 1)); out.push([q.x, q.y, j === 0 && i > 0]); } });
    return P[k] = out;
  }
  function paint(a, end) { line.setAttribute('d', a.map(function (p, i) { return (!i || (end && p[2]) ? 'M' : 'L') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join('')); var l = a[N - 1]; tip.setAttribute('cx', l[0]); tip.setAttribute('cy', l[1]); }
  function draw(k) {
    keys.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.k === k); });
    var to = pts(k), from = now || to, t0 = 0, me = ++run; if (still || !now) { now = to; paint(to, true); return; }
    requestAnimationFrame(function step(t) {
      if (me !== run) return; t0 = t0 || t; var z = (t - t0) / 1000, done = z >= 1.15;
      now = to.map(function (p, i) { var u = Math.min(1, Math.max(0, (z - i / N * .35) / .8)); u = u < .5 ? 4 * u * u * u : 1 - Math.pow(2 - 2 * u, 3) / 2; return [from[i][0] + (p[0] - from[i][0]) * u, from[i][1] + (p[1] - from[i][1]) * u, p[2]]; });
      if (done) { now = to; paint(to, true); } else { paint(now, false); requestAnimationFrame(step); }
    });
  }
  draw('english');
  keys.forEach(function (b) { b.onclick = function () { clearTimeout(timer); draw(b.dataset.k); }; });
  /* It goes round once by itself, then waits for you */
  if (!still) { var turn = ['mathematics', 'biology', 'chemistry', 'physics', 'government', 'economics', 'commerce', 'accounting', 'literature', 'english'], go = function () { var k = turn.shift(); if (!k) return; draw(k); timer = setTimeout(go, 2300); }; timer = setTimeout(go, 1500); }

  /* The bars fill and the numbers count when you reach them */
  if (!still && 'IntersectionObserver' in window) {
    var eye = new IntersectionObserver(function (g) { g.forEach(function (x) { if (!x.isIntersecting) return; eye.unobserve(x.target); x.target.querySelector('.lr-bar').classList.remove('wait'); var b = x.target.querySelector('[data-n]'), n = +b.dataset.n, t0 = 0; requestAnimationFrame(function f(t) { t0 = t0 || t; var u = Math.min(1, (t - t0) / 1100); b.textContent = Math.round(n * (1 - Math.pow(1 - u, 3))); if (u < 1) requestAnimationFrame(f); }); }); }, { threshold: .4 });
    document.querySelectorAll('.lr-c').forEach(function (c) { c.querySelector('.lr-bar').classList.add('wait'); eye.observe(c); });
  }

  /* Search: every ready topic, every subject, and the ones that are coming */
  var box = $('q'), hits = $('hits'), T = null, asked = false;
  var subs = [].map.call(document.querySelectorAll('.lr-ready a'), function (a) { return [a.querySelector('.lr-n b').textContent, a.getAttribute('href'), 'Subject']; }), soon = [].map.call(document.querySelectorAll('.lr-soon li'), function (l, i) { l.id = 'soon-' + i; return [l.querySelector('h4').textContent, '#soon-' + i, 'Coming soon']; });
  function load() { if (asked) return; asked = true; fetch('/Assets/data/learn-topics.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) { T = j; find(); }).catch(function () { asked = false; }); }
  function find() {
    var v = box.value.trim().toLowerCase(), w = v.split(/\s+/); hits.textContent = ''; if (v.length < 2) return;
    var got = subs.concat(T || [], soon).filter(function (x) { var s = (x[0] + ' ' + x[2] + (x[0] === 'Mathematics' ? ' maths' : '')).toLowerCase(); return w.every(function (y) { return s.indexOf(y) > -1; }); }).sort(function (a, b) { return (b[0].toLowerCase().indexOf(v) === 0) - (a[0].toLowerCase().indexOf(v) === 0); }).slice(0, 6);
    got.forEach(function (x) { var li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('small'); a.href = x[1]; a.textContent = x[0]; s.textContent = x[2]; a.appendChild(s); li.appendChild(a); hits.appendChild(li); });
    if (!got.length) { var li = document.createElement('li'), t = document.createElement('span'); t.textContent = T || !asked ? 'We have no topic by that name yet. Try another word.' : 'Searching...'; li.appendChild(t); hits.appendChild(li); }
  }
  box.addEventListener('focus', load); box.addEventListener('input', function () { load(); find(); });
  box.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var a = hits.querySelector('a'); if (a) a.click(); } });
})();
