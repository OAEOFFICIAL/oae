/* Career advisor: shows the questions one at a time, then the courses. The scoring is in career-match.js */
(function () {
  'use strict';
  var A = window.OAE, M = window.CAREER, $ = function (i) { return document.getElementById(i); }, KEY = 'oae-career';
  var el = function (t, x, c) { var n = document.createElement(t); if (x != null) n.textContent = x; if (c) n.className = c; return n; };
  var plain = function (s) { return s.toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, ' ').trim(); }, slug = function (s) { return plain(s).replace(/ /g, '-'); };
  var list = [], cuts = null, p, at, box = $('step'), moved = false, wait;
  var fresh = function () { return { subj: [], best: [], like: {}, pick: [], more: {}, real: {} }; };
  var save = function () { try { localStorage.setItem(KEY, JSON.stringify({ v: 1, p: p, at: at })); } catch (e) {} };
  var load = function () {
    p = fresh(); at = 'subj'; var d; try { d = JSON.parse(localStorage.getItem(KEY)); } catch (e) {} if (!d || d.v !== 1 || !d.p) return;
    var ok = function (x) { return !!A.SUBJECTS[x]; };
    if (Array.isArray(d.p.subj)) p.subj = d.p.subj.filter(ok); if (Array.isArray(d.p.best)) p.best = d.p.best.filter(function (x) { return p.subj.indexOf(x) > -1; }); if (Array.isArray(d.p.pick)) p.pick = d.p.pick.filter(function (x) { return !!M.AREAS[x]; });
    ['like', 'more', 'real'].forEach(function (k) { if (d.p[k] && typeof d.p[k] === 'object') p[k] = d.p[k]; }); if (typeof d.at === 'string') at = d.at;
  };

  /* The path changes with the answers, so it is worked out again each time */
  function path() {
    var s = ['subj', 'best'].concat(M.ORDER.map(function (a) { return 'like:' + a; }));
    if (M.ORDER.every(function (a) { return p.like[a] != null; })) {
      if (M.liked(p).length > 2) s.push('pick');
      if (M.liked(p).length <= 2 || done('pick')) { M.top(p).forEach(function (a) { s.push('more:' + a + ':0', 'more:' + a + ':1'); }); M.real(p).forEach(function (k) { s.push('real:' + k); }); s.push('end'); }
    }
    return s;
  }
  function done(id) {
    var x = id.split(':');
    if (x[0] === 'subj') return p.subj.length >= 4; if (x[0] === 'best') return p.best.length > 0; if (x[0] === 'like') return p.like[x[1]] != null;
    if (x[0] === 'pick') return p.pick.filter(function (a) { return M.liked(p).indexOf(a) > -1; }).length === 2;
    if (x[0] === 'more') return !!M.question(x[1], +x[2], p).o[p.more[x[1] + x[2]]] || p.more[x[1] + x[2]] === 'none'; if (x[0] === 'real') return p.real[x[1]] != null; return true;
  }
  function go(id) { at = id; moved = true; save(); draw(); }
  function next() { var s = path(), i = s.indexOf(at); go(s[i + 1] || 'end'); }
  function back() { var s = path(), i = s.indexOf(at); go(s[Math.max(0, i - 1)]); }

  var GROUPS = [['Science', ['MAT', 'PHY', 'CHE', 'BIO', 'AGR', 'GEO', 'CMP', 'PHE', 'HEC']], ['Business and social sciences', ['ECO', 'GOV', 'COM', 'ACC']], ['Arts and languages', ['LIT', 'HIS', 'CRS', 'IRS', 'ART', 'MUS', 'YOR', 'IGB', 'HAU', 'FRE', 'ARA']]];
  var title = function (t, hint) { var h = el('h2', t); h.tabIndex = -1; box.appendChild(h); if (hint) box.appendChild(el('p', hint, 'hint')); };
  function nav(ready, label) {
    var d = el('div', null, 'steps-nav'), b;
    if (ready != null) { b = el('button', label || 'Continue', 'btn'); b.type = 'button'; b.id = 'next'; b.disabled = !ready; b.addEventListener('click', next); d.appendChild(b); }
    if (at !== 'subj') { b = el('button', 'Back', 'txt'); b.type = 'button'; b.addEventListener('click', back); d.appendChild(b); }
    box.appendChild(d);
  }
  function chips(groups, set, max, onChange) {
    groups.forEach(function (g) {
      if (!g[1].length) return; var f = el('fieldset', null, 'chips'); f.appendChild(el('legend', g[0]));
      g[1].forEach(function (k) { var l = el('label'), i = el('input'); i.type = 'checkbox'; i.value = k; i.checked = set.indexOf(k) > -1; l.appendChild(i); l.appendChild(el('span', A.SUBJECTS[k])); f.appendChild(l);
        i.addEventListener('change', function () { var n = set.indexOf(k); if (i.checked && n < 0) set.push(k); else if (!i.checked && n > -1) set.splice(n, 1); lock(); save(); onChange(); }); });
      box.appendChild(f);
    });
    function lock() { [].forEach.call(box.querySelectorAll('.chips input'), function (i) { i.disabled = !i.checked && set.length >= max; }); } lock();
  }
  /* One answer moves on by itself */
  function one(opts, now, choose, cls) {
    var d = el('div', null, 'pick ' + (cls || '')); d.setAttribute('role', 'group');
    opts.forEach(function (o) { var b = el('button', o[1]); b.type = 'button'; b.setAttribute('aria-pressed', now === o[0]); b.addEventListener('click', function () { if (wait) return; [].forEach.call(d.children, function (x) { x.setAttribute('aria-pressed', x === b); }); choose(o[0]); save(); wait = setTimeout(function () { wait = 0; next(); }, 220); }); d.appendChild(b); });
    box.appendChild(d);
  }

  function draw() {
    var s = path(), i = s.indexOf(at); if (i < 0) { i = s.length - 1; while (i > 0 && !done(s[i - 1])) i--; at = s[i]; }
    for (var j = 0; j < i; j++) if (!done(s[j])) { at = s[j]; i = j; break; }
    var x = at.split(':'); box.textContent = ''; box.className = ''; void box.offsetWidth; box.className = 'go' + (at === 'end' ? ' wideout' : '');
    $('prog').hidden = at === 'end';
    var PART = { subj: 'Part 1 of 4: Your subjects', best: 'Part 1 of 4: Your subjects', like: 'Part 2 of 4: What you enjoy', pick: 'Part 2 of 4: What you enjoy', more: 'Part 3 of 4: A closer look', real: 'Part 4 of 4: Being practical' };
    $('part').textContent = PART[x[0]] || ''; $('fill').style.transform = 'scaleX(' + Math.min(1, (i + 1) / 24) + ')';
    if (at === 'subj') {
      title('Which subjects are you offering for WAEC or NECO?', 'Tick every one you offer, at least four. Leave out English, because everyone offers it. If a subject is not here, skip it.');
      chips(GROUPS, p.subj, 99, function () { p.best = p.best.filter(function (k) { return p.subj.indexOf(k) > -1; }); $('next').disabled = !done('subj'); }); nav(done('subj'));
    } else if (at === 'best') {
      title('Which of them do you do best in?', 'Pick up to three. Be honest, because this helps us a lot.');
      chips([['Your subjects', Object.keys(A.SUBJECTS).filter(function (k) { return p.subj.indexOf(k) > -1; })]], p.best, 3, function () { $('next').disabled = !done('best'); }); nav(done('best'));
    } else if (x[0] === 'like') {
      title(M.AREAS[x[1]].act, 'Would you enjoy this? Don\u2019t think about money or marks yet.'); one([[2, 'Yes, I would like it'], [1, 'Not sure'], [0, 'No, not for me']], p.like[x[1]], function (v) { p.like[x[1]] = v; }, 'three'); nav();
    } else if (at === 'pick') {
      var l = M.liked(p), d = el('div', null, 'pick many'); p.pick = p.pick.filter(function (a) { return l.indexOf(a) > -1; }); title('You like a few things. Which two matter most to you?', 'Pick two. We will ask you more about them.'); d.setAttribute('role', 'group');
      var show = function () { [].forEach.call(d.children, function (b, k) { var on = p.pick.indexOf(l[k]) > -1; b.setAttribute('aria-pressed', on); b.disabled = !on && p.pick.length > 1; }); var n = $('next'); if (n) n.disabled = !done('pick'); };
      l.forEach(function (a) { var b = el('button', M.AREAS[a].name); b.type = 'button'; b.addEventListener('click', function () { var n = p.pick.indexOf(a); if (n > -1) p.pick.splice(n, 1); else p.pick.push(a); save(); show(); }); d.appendChild(b); });
      box.appendChild(d); nav(done('pick')); show();
    } else if (x[0] === 'more') {
      var q = M.question(x[1], +x[2], p), k = x[1] + x[2]; title(q.q, M.AREAS[x[1]].name); one(Object.keys(q.o).map(function (o) { return [o, q.o[o]]; }).concat([['none', 'None of these']]), p.more[k], function (v) { if (p.more[k] !== v && x[2] === '0') delete p.more[x[1] + '1']; p.more[k] = v; }); nav();
    } else if (x[0] === 'real') {
      title(M.REAL[x[1]].q); one([[2, 'Yes, that\u2019s fine'], [1, 'Not sure'], [0, 'I would rather not']], p.real[x[1]], function (v) { p.real[x[1]] = v; }, 'three'); nav();
    } else results();
    if (moved) { var h = box.querySelector('h2'); if (h) h.focus({ preventScroll: true }); var y = $('ca').getBoundingClientRect().top; if (y < 60 || y > innerHeight * .6 || at === 'end') scrollTo(0, Math.max(0, y + scrollY - 92)); }
  }

  var join = function (a) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; };
  var names = function (a) { return join(a.map(function (k) { return A.SUBJECTS[k]; })); };
  var dots = function (a) { var u = el('ul', null, 'dots'); a.forEach(function (t) { u.appendChild(el('li', t)); }); return u; };
  var part = function (h, n) { var d = el('div'); d.appendChild(el('h4', h)); if (n) d.appendChild(typeof n === 'string' ? el('p', n) : n); return d; };
  var link = function (t, h) { var a = el('a', t); a.href = h; return a; };

  function marks(c) {
    if (!cuts) return null; var w = [c.n, c.c].concat(c.w || [], c.k || []).filter(Boolean).map(plain), d = el('div', null, 'cuts');
    Object.keys(cuts).forEach(function (s) { var x = cuts[s].c.filter(function (r) { return w.indexOf(plain(r[0])) > -1; }).sort(function (a, b) { return w.indexOf(plain(a[0])) - w.indexOf(plain(b[0])); })[0]; if (!x || x[2][0] == null) return; var q = el('span'); q.appendChild(document.createTextNode(A.SCHOOLS[s].a + ' ')); q.appendChild(el('b', String(x[2][0]))); q.appendChild(el('small', ' (' + cuts[s].years[0] + ')')); d.appendChild(q); });
    return d.children.length ? d : null;
  }
  /* The facts about a course. r is the match result, or null when someone is only reading about it */
  function facts(c, r) {
    var d = el('div'), g = el('div', null, 'cols'), j, x;
    g.appendChild(part('What you will study', dots(c.l))); g.appendChild(part('Work you can do after', dots(c.j)));
    j = part('JAMB subjects', dots(['Use of English'].concat(c.s.map(function (s, i) { return c.s.indexOf(s) < i ? 'One more from the same list' : A.slotName(s); }))));
    if (r && !r.miss.n) j.appendChild(el('p', 'From your subjects, you can register ' + names(r.miss.put) + '.', 'have')); g.appendChild(j);
    g.appendChild(part('Five O\u2019Level credits', M.olevel(c).t)); d.appendChild(g);
    g = el('div', null, 'cols'); g.appendChild(part('Good to know', c.g)); x = marks(c);
    if (x) { j = part('Merit cut-off marks we have, out of 100', x); g.appendChild(j); } d.appendChild(g);
    var l = el('div', null, 'links'); if (c.listed) l.appendChild(link('Open in the subject checker', '/admission/subject-combinations/#' + slug(c.listed))); l.appendChild(link('See all cut-off marks', '/admission/cut-off-marks/'));
    if (c.e) { var b = el('p', null, 'alt'); b.appendChild(document.createTextNode('Want a second choice beside this one? Look at ')); b.appendChild(link(c.e, '#' + slug(c.e))); b.appendChild(document.createTextNode('.')); b.style.marginTop = '18px'; d.appendChild(b); }
    d.appendChild(l); return d;
  }
  function card(c, o) {
    var a = el('article', null, 'course' + (o.first ? ' first' : '')), lv = el('p', null, 'lv'); if (o.level) lv.appendChild(document.createTextNode(o.level + ' ')); lv.appendChild(el('i', (o.level ? '\u00b7 ' : '') + 'Usually ' + c.y)); a.appendChild(lv);
    a.appendChild(el(o.h || 'h3', c.n)); if (o.h) a.lastChild.tabIndex = -1; if (c.w) a.appendChild(el('p', 'Also offered as ' + join(c.w) + '. Subjects can differ a little, so check.', 'also')); a.appendChild(el('p', c.d, 'abt'));
    if (o.r) {
      var w = o.r.why, t = []; if (w.best.length) t.push('You do well in ' + names(w.best) + ', which this course needs.'); if (o.r.area && p.like[o.r.area] === 2) t.push('You enjoy ' + M.AREAS[o.r.area].like + '.'); w.tags.forEach(function (s) { t.push('You chose \u201c' + s + '\u201d.'); }); if (w.real.length) t.push('You said ' + join(w.real) + '.');
      if (t.length) { var y = part('Why it fits you', dots(t)); y.style.marginTop = '18px'; a.appendChild(y); }
      if (o.r.miss.n) a.appendChild(el('p', 'You would need to add: ' + join(o.r.miss.names) + '.', 'need')); w.bad.forEach(function (s) { a.appendChild(el('p', 'Think about this: ' + s, 'need')); });
    }
    if (o.first || o.h) a.appendChild(facts(c, o.r)); else { var q = el('details', null, 'full'); q.appendChild(el('summary', 'See what you study, jobs and subjects needed')); q.appendChild(facts(c, o.r)); a.appendChild(q); }
    return a;
  }
  function results() {
    var m = M.match(list, p), t = M.top(p), yes = t.filter(function (a) { return p.like[a] === 2; });
    title(m.five.length ? 'Courses that fit you' : 'Your subjects do not open a course on our list yet');
    box.appendChild(el('p', m.five.length ? (yes.length ? 'You enjoy ' + join(yes.map(function (a) { return M.AREAS[a].like; })) + ', so we looked there first. ' : 'You did not say yes to any activity, so we leaned on your best subjects. For a better list, change your answers and say yes to a few. ') + 'The subjects you ticked cover all of these.' + (m.five[0].level === 'Worth a look' ? ' None of them is a close match, because your subjects and your interests point in different directions. Talk to a teacher before you choose.' : '') : 'Most courses need more subjects than you ticked. Go back and check that you ticked every subject you offer.', 'sum'));
    m.five.forEach(function (r, i) { box.appendChild(card(r.c, { r: r, level: r.level, first: !i })); });
    if (m.more.length) { box.appendChild(el('h2', m.five.length ? 'These may suit you more, but you need another subject' : 'Closest courses', 'morehead')); box.appendChild(el('p', 'You can add the subject when you register for your next O\u2019Level exam. Speak to your teacher or parents first.', 'sum')); m.more.forEach(function (r) { box.appendChild(card(r.c, { r: r })); }); }
    var d = el('div', null, 'steps-nav'), b, said = el('p'); said.id = 'said'; said.setAttribute('role', 'status');
    if (m.five.length) { b = el('button', 'Share my list', 'btn'); b.type = 'button'; b.addEventListener('click', function () {
      var text = 'Courses that fit me: ' + m.five.map(function (r, i) { return (i + 1) + '. ' + r.c.n; }).join(' ') + ' Find yours on OAE:', url = location.origin + location.pathname;
      if (navigator.share) navigator.share({ text: text, url: url }).catch(function () {}); else if (navigator.clipboard) navigator.clipboard.writeText(text + ' ' + url).then(function () { said.textContent = 'Copied. You can paste it anywhere.'; }, function () { said.textContent = 'Your browser would not copy it.'; }); else said.textContent = text + ' ' + url; }); d.appendChild(b); }
    b = el('button', 'Change my answers', 'txt'); b.type = 'button'; b.addEventListener('click', function () { go('subj'); }); d.appendChild(b);
    b = el('button', 'Start again', 'txt'); b.type = 'button'; b.addEventListener('click', function () { p = fresh(); go('subj'); }); d.appendChild(b); box.appendChild(d); box.appendChild(said);
  }

  /* Reading about one course: the address ends in #law, for example */
  function look() {
    var h = decodeURIComponent(location.hash.slice(1)), c = h && list.filter(function (x) { return slug(x.n) === h; })[0], l = $('look'); if (!c) { l.hidden = true; l.textContent = ''; return; }
    l.textContent = ''; l.hidden = false; l.appendChild(card(c, { h: 'h2', first: true })); l.scrollIntoView({ block: 'start' }); l.focus({ preventScroll: true });
  }
  addEventListener('hashchange', look);
  document.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('main a[href^="#"]'); if (a && a.getAttribute('href') === location.hash) { e.preventDefault(); look(); } });

  var get = function (u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); };
  Promise.all([get('/Assets/data/career-courses.json'), get('/Assets/data/course-subjects.json'), get('/Assets/data/cutoffs.json').catch(function () { return null; })]).then(function (d) { list = M.join(d[0], d[1]); cuts = d[2]; load(); draw(); look(); })
    .catch(function () { box.textContent = ''; box.appendChild(el('p', 'The questions could not load. Check your internet and open the page again.')); });
})();
