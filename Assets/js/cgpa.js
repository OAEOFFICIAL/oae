/* CGPA calculator. The maths is first, so tools/test_cgpa.mjs can check it without a page. */
var CGPA = {
  SCALES: {
    5: { points: { A: 5, B: 4, C: 3, D: 2, E: 1, F: 0 }, classes: [['First class', 4.5], ['Second class upper', 3.5], ['Second class lower', 2.4], ['Third class', 1.5], ['Pass', 1]] },
    4: { points: { A: 4, B: 3, C: 2, D: 1, E: 0, F: 0 }, classes: [['First class', 3.5], ['Second class upper', 3], ['Second class lower', 2], ['Third class', 1]] }
  },
  round: function (x) { return Math.round((x + 1e-9) * 100) / 100; },
  /* courses: [[units, grade]]. before: {cgpa, units} */
  sum: function (scale, courses, before) {
    var p = this.SCALES[scale].points, units = before ? before.units : 0, pts = before ? before.units * before.cgpa : 0;
    courses.forEach(function (c) { units += c[0]; pts += c[0] * p[c[1]]; });
    return { units: units, points: pts, gpa: units ? this.round(pts / units) : 0 };
  },
  klass: function (scale, gpa) { var c = this.SCALES[scale].classes.filter(function (x) { return gpa >= x[1]; })[0]; return c ? c[0] : ''; },
  /* The average needed over the units left. Rounded up, so that reaching it is always enough. */
  need: function (now, left, target) { return Math.ceil((target * (now.units + left) - now.points) / left * 100 - 1e-6) / 100; }
};
if (typeof module !== 'undefined') module.exports = CGPA;
if (typeof document !== 'undefined') (function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, K = 'oaeCgpa', blank = function () { return { c: '', u: 0, g: '' }; }, fresh = function () { return { scale: 5, sems: [[blank(), blank(), blank(), blank()]], pc: '', pu: '', want: 0, left: '' }; }, S = fresh();
  try { var o = JSON.parse(localStorage.getItem(K)); if (o && CGPA.SCALES[o.scale] && Array.isArray(o.sems) && o.sems.length) S = o; } catch (x) {}
  var make = function (t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x) n.textContent = x; return n; };
  var drop = function (list, v, label) { var s = make('select'); s.setAttribute('aria-label', label); s.appendChild(new Option('', '')); list.forEach(function (x) { s.appendChild(new Option(x, x)); }); s.value = v || ''; return s; };
  var num = function (v) { return /^\d+(\.\d+)?$/.test(v) ? +v : NaN; };
  function draw() {
    var box = $('sems'); box.textContent = '';
    S.sems.forEach(function (sem, i) {
      var d = make('section', 'sem'), h = make('div', 'sem-h'), out = make('output'); h.appendChild(make('h2', '', 'Semester ' + (i + 1))); h.appendChild(out); d.appendChild(h);
      var lab = make('div', 'cr lab'); ['Course', 'Units', 'Grade', ''].forEach(function (x) { lab.appendChild(make('span', '', x)); }); lab.setAttribute('aria-hidden', 'true'); d.appendChild(lab);
      sem.forEach(function (c, k) {
        var r = make('div', 'cr'), name = make('input'), who = 'semester ' + (i + 1) + ', course ' + (k + 1); name.type = 'text'; name.maxLength = 12; name.placeholder = k ? '' : 'MTH 101'; name.value = c.c; name.setAttribute('aria-label', 'Course code, ' + who);
        var u = drop([1, 2, 3, 4, 5, 6, 8, 10, 12, 15], c.u, 'Units, ' + who), g = drop(['A', 'B', 'C', 'D', 'E', 'F'], c.g, 'Grade, ' + who), x = make('button', '', '×'); x.type = 'button'; x.setAttribute('aria-label', 'Remove ' + who);
        name.addEventListener('input', function () { c.c = name.value; keep(); }); u.addEventListener('change', function () { c.u = +u.value; work(); }); g.addEventListener('change', function () { c.g = g.value; work(); });
        x.addEventListener('click', function () { sem.splice(k, 1); if (!sem.length) sem.push(blank()); draw(); });
        [name, u, g, x].forEach(function (n) { r.appendChild(n); }); d.appendChild(r);
      });
      var acts = make('div', 'acts'), add = make('button', 'txt', 'Add a course'); add.type = 'button'; add.addEventListener('click', function () { sem.push(blank()); draw(); $('sems').children[i].querySelectorAll('.cr:not(.lab) input')[sem.length - 1].focus(); }); acts.appendChild(add);
      if (S.sems.length > 1) { var rm = make('button', 'txt rm', 'Remove semester'); rm.type = 'button'; rm.addEventListener('click', function () { var full = sem.some(function (c) { return c.g || c.c; }); if (full && !confirm('Remove semester ' + (i + 1) + ' and its courses?')) return; S.sems.splice(i, 1); draw(); }); acts.appendChild(rm); }
      d.appendChild(acts); box.appendChild(d);
    });
    work();
  }
  function keep() { try { localStorage.setItem(K, JSON.stringify(S)); } catch (x) {} }
  function work() {
    var top = S.scale, sc = CGPA.SCALES[top], good = function (s) { return s.filter(function (c) { return c.u && c.g; }).map(function (c) { return [c.u, c.g]; }); }, flat = [];
    S.sems.forEach(function (s, i) { var l = good(s), r = CGPA.sum(top, l); flat = flat.concat(l); $('sems').children[i].querySelector('output').textContent = l.length ? 'GPA ' + r.gpa.toFixed(2) : ''; });
    var pc = num(S.pc), pu = num(S.pu), er = '', before = null;
    if (S.pc || S.pu) { if (pc > top) er = 'A CGPA on this scale cannot be more than ' + top + '.00.'; else if (isNaN(pc) || !(pu > 0)) er = S.pc && S.pu ? 'Use numbers only, like 3.85 and 40.' : ''; else before = { cgpa: pc, units: pu }; }
    $('old-er').textContent = er;
    var r = CGPA.sum(top, flat, before), name = CGPA.klass(top, r.gpa), any = r.units > 0;
    $('total').textContent = r.gpa.toFixed(2); $('of').textContent = 'out of ' + top + '.00';
    var up = sc.classes.filter(function (x) { return r.gpa < x[1]; }).pop();
    $('say').textContent = !any ? 'Add your first course to start.' : (name ? name + '.' : 'Below a pass for now. One good semester starts to change this.') + (up ? ' ' + (up[1] - r.gpa).toFixed(2) + ' more to reach ' + up[0].toLowerCase() + '.' : ' Keep it up.');
    $('tot').textContent = any ? r.units + ' units counted' : '';
    var lad = $('ladder'), marks = [0].concat(sc.classes.map(function (x) { return x[1]; }).reverse(), top); if (lad.children.length !== marks.length - 1) { lad.textContent = ''; for (var i = 1; i < marks.length; i++) lad.appendChild(make('i')); }
    [].forEach.call(lad.children, function (x, k) { x.style.flex = marks[k + 1] - marks[k]; x.style.setProperty('--f', any ? Math.max(0, Math.min(1, (r.gpa - marks[k]) / (marks[k + 1] - marks[k]))) : 0); });
    aim(r, any); $('dock').hidden = !any; $('dock-n').textContent = r.gpa.toFixed(2); $('dock-t').textContent = name || 'Below a pass'; keep();
  }
  function aim(r, any) {
    var n = $('need'), left = num(S.left), c = CGPA.SCALES[S.scale].classes[S.want]; n.textContent = '';
    if (!any) { n.textContent = 'Add some results first, then we can work this out.'; return; }
    if (!(left > 0)) { n.textContent = 'Put in the units left until you graduate. Your department can tell you the total.'; return; }
    var g = CGPA.need(r, left, c[1]), name = c[0].toLowerCase();
    if (g > S.scale) { var best = CGPA.round((r.points + left * S.scale) / (r.units + left)); n.textContent = 'With ' + left + ' units left, ' + name + ' is out of reach, even with all As. The highest you can finish with is ' + best.toFixed(2) + (CGPA.klass(S.scale, best) ? ', ' + CGPA.klass(S.scale, best).toLowerCase() : '') + '.'; return; }
    if (g <= 0) { n.textContent = 'You already have enough points for ' + name + '. Keep passing your courses.'; return; }
    n.appendChild(make('b', '', g.toFixed(2))); n.appendChild(document.createTextNode('That is the average GPA you need over your last ' + left + ' units to finish with ' + name + '.'));
  }
  function wants() { var w = $('want'); w.textContent = ''; CGPA.SCALES[S.scale].classes.forEach(function (c, i) { w.appendChild(new Option(c[0], i)); }); if (S.want >= w.options.length) S.want = 0; w.value = S.want; }
  function fill() { document.querySelector('[name=sc][value="' + S.scale + '"]').checked = true; $('pc').value = S.pc; $('pu').value = S.pu; $('left').value = S.left; $('old').open = !!(S.pc || S.pu); wants(); draw(); }
  $('cg').addEventListener('submit', function (e) { e.preventDefault(); });
  $('scale').addEventListener('change', function (e) { S.scale = +e.target.value; wants(); work(); });
  ['pc', 'pu', 'left'].forEach(function (i) { $(i).addEventListener('input', function () { S[i] = $(i).value.trim(); work(); }); });
  $('want').addEventListener('change', function () { S.want = +$('want').value; work(); });
  $('addsem').addEventListener('click', function () { S.sems.push([blank(), blank(), blank(), blank()]); draw(); $('sems').lastElementChild.querySelector('input').focus(); });
  $('wipe').addEventListener('click', function () { if (!confirm('Clear all your courses and start again?')) return; S = fresh(); fill(); });
  fill();
  if ('IntersectionObserver' in window) new IntersectionObserver(function (l) { $('dock').classList.toggle('up', !l[0].isIntersecting && l[0].boundingClientRect.top > 0); }).observe($('result'));
})();
