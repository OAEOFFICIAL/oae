/* The three admission tools. The maths is in admission.js */
(function () {
  'use strict';
  var A = window.OAE, $ = function (i) { return document.getElementById(i); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); }, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var el = function (t, x, c) { var n = document.createElement(t); if (x != null) n.textContent = x; if (c) n.className = c; return n; }, two = function (n) { return n.toFixed(2); }, plain = function (s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); };
  var get = function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, put = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  var cut, asked; function marks() { return asked || (asked = fetch('/Assets/data/cutoffs.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { cut = d; }).catch(function () { asked = null; throw 0; })); }
  function share(text, url) {
    var said = function (t) { $('said').textContent = t; };
    if (navigator.share) navigator.share({ text: text, url: url }).catch(function () {});
    else if (navigator.clipboard) navigator.clipboard.writeText(text + ' ' + url).then(function () { said('Copied. You can paste it anywhere.'); }, function () { said('Your browser would not copy it.'); });
    else said(text + ' ' + url);
  }

  var form = $('calc') || $('chance'), onlyChance = !!$('chance');
  if (form) {
    var s = null, v = get('oae-scores') || {}, shown = 0, frame, full = false;
    v.grades = Array.isArray(v.grades) ? v.grades.map(function (g) { return A.GRADES.indexOf(g) > -1 ? g : null; }) : [];
    ['jamb', 'putme'].forEach(function (k) { if (typeof v[k] !== 'number') delete v[k]; });
    var save = function () { put('oae-scores', v); };

    /* A number box with a slider under the thumb */
    var wire = function (k) {
      var t = $(k), r = $(k + '-r'), top = function () { return k === 'jamb' ? 400 : s.pm; };
      var read = function () {
        var x = t.value.trim(), n = x === '' ? undefined : Number(x), bad = x !== '' && (isNaN(n) || n < 0 || n > top());
        $(k + '-er').textContent = bad ? isNaN(n) ? 'Use numbers only.' : 'This score can only be from 0 to ' + top() + '.' : ''; $('f-' + k).classList.toggle('bad', bad); t.setAttribute('aria-invalid', bad);
        if (bad || n === undefined) delete v[k]; else v[k] = n; r.value = v[k] || 0;
      };
      t.addEventListener('input', function () { read(); save(); draw(); });
      r.addEventListener('input', function () { t.value = r.value; read(); save(); draw(); });
      return function () { r.max = top(); t.value = v[k] == null ? '' : v[k]; read(); };
    };
    var fillJ = wire('jamb'), fillP = wire('putme');
    all('.gr input').forEach(function (x) { var i = +x.name.slice(1); x.checked = v.grades[i] === x.value; x.addEventListener('change', function () { v.grades[i] = x.value; save(); draw(); }); });
    all('[name=sit]').forEach(function (x) { x.checked = +x.value === (v.sitting === 2 ? 2 : 1); x.addEventListener('change', function () { v.sitting = +x.value; save(); draw(); }); });
    all('[name=wrote]').forEach(function (x) { if (v.wrote != null) x.checked = +x.value === v.wrote; x.addEventListener('change', function () { v.wrote = +x.value; save(); draw(); }); });

    var pick = function (id) {
      s = A.SCHOOLS[id] || null; $('rest').hidden = !s; if (!s) { draw(); return; }
      if (v.school !== id) { delete v.putme; v.school = id; }
      $('f-putme').hidden = !s.p; if (s.p) $('putme-max').textContent = 'out of ' + s.pm;
      $('f-grades').hidden = !s.g; $('f-sit').hidden = !s.s; all('.gr').forEach(function (x, i) { x.hidden = !s.g || i >= s.n; });
      $('g-hint').textContent = s.n === 4 ? 'Use the same four subjects you wrote in JAMB.' : 'Use the five subjects your course needs.';
      fillJ(); fillP(); save();
      if (onlyChance) { $('f-wrote').hidden = !s.p; marks().then(courses, noList); } else if (['unilag', 'ui', 'oau', 'fuoye'].indexOf(id) > -1) marks().then(draw, function () {});
      draw();
    };
    var noList = function () { $('verdict').textContent = 'The cut-off marks could not load.'; $('say').textContent = 'Check your internet, then choose your school again.'; $('school').value = ''; $('rest').hidden = true; };
    var tween = function (to) {
      cancelAnimationFrame(frame); var from = shown, t0; if (still || document.hidden) { shown = to; $('total').textContent = two(to); return; }
      frame = requestAnimationFrame(function f(t) { t0 = t0 || t; var p = Math.min(1, (t - t0) / 420); shown = from + (to - from) * (1 - Math.pow(1 - p, 3)); $('total').textContent = two(shown); if (p < 1) frame = requestAnimationFrame(f); else shown = to; });
    };
    var ASK = { jamb: 'your JAMB score', putme: 'your Post-UTME score', grades: "all your O'Level grades" };
    var still_need = function (m) { var x = m.map(function (k) { return ASK[k]; }); return 'Add ' + (x.length > 1 ? x.slice(0, -1).join(', ') + ' and ' + x[x.length - 1] : x[0]) + ' to finish.'; };
    var dock = function (n, t) { $('dock').hidden = !n; $('dock-n').textContent = n || ''; $('dock-t').textContent = t || ''; };
    if ('IntersectionObserver' in window) new IntersectionObserver(function (x) { $('dock').classList.toggle('up', !x[0].isIntersecting && x[0].boundingClientRect.top > 0); }, { threshold: .12 }).observe($('result'));

    /* The list of courses under the result */
    var rows = [];
    var list = function () {
      var q = plain($('get-q').value), hit = rows.filter(function (x) { return !q || plain(x.c[0] + ' ' + x.c[1]).indexOf(q) > -1; }), ul = $('get-l'), cap = full || q ? hit.length : 8; ul.textContent = '';
      hit.slice(0, cap).forEach(function (x, i) {
        var li = el('li', null, x.d >= 0 ? 'yes' : ''), m = el('em', x.show), name;
        if (onlyChance) { name = el('button', x.c[0]); name.type = 'button'; name.addEventListener('click', function () { $('course').value = x.c[0]; v.course = x.c[0]; save(); draw(); $('result').scrollIntoView({ block: 'start' }); }); } else name = el('b', x.c[0]);
        li.style.setProperty('--i', i); li.appendChild(name); li.appendChild(el('small', x.c[1])); m.appendChild(el('small', x.note)); li.appendChild(m); ul.appendChild(li);
      });
      if (!hit.length) ul.appendChild(el('li', 'No course by that name in this list.'));
      $('get-m').hidden = hit.length <= cap; $('get-m').textContent = 'Show all ' + hit.length;
    };
    $('get-q').addEventListener('input', list); $('get-m').addEventListener('click', function () { full = true; list(); });

    var drawCalc = function () {
      if (!s) { $('who').textContent = 'Your aggregate'; $('say').textContent = 'Choose your school to start.'; $('parts').textContent = ''; $('stack').textContent = ''; tween(0); $('of').textContent = 'out of 100'; ['done', 'tip', 'warn', 'get'].forEach(function (i) { $(i).hidden = true; }); dock(); return; }
      var r = A.work(s.id, v), ok = !r.missing.length; tween(r.total); $('of').textContent = 'out of ' + r.of;
      $('who').textContent = s.other ? 'Your aggregate' : 'Your ' + s.a + ' aggregate'; $('say').textContent = ok ? '' : still_need(r.missing);
      if ($('stack').children.length !== r.parts.length || $('stack').dataset.s !== s.id) { $('stack').dataset.s = s.id; $('stack').textContent = ''; $('parts').textContent = ''; r.parts.forEach(function (p, i) { $('stack').appendChild(el('i', null, 'c' + i)); var li = el('li'); li.appendChild(el('i', null, 'c' + i)); li.appendChild(el('span', p.k)); li.appendChild(el('b')); $('parts').appendChild(li); }); void $('stack').offsetWidth; }
      r.parts.forEach(function (p, i) { $('stack').children[i].style.width = p.v / r.of * 100 + '%'; var b = $('parts').children[i].lastChild; b.textContent = two(p.v) + ' '; b.appendChild(el('small', 'of ' + A.round(p.max))); });
      var ten = A.round(10 / 400 * s.j); $('tip').hidden = !ok; $('tip').textContent = s.p ? '10 more marks in JAMB add ' + two(ten) + '. ' + (s.pm > 50 ? 10 : 5) + ' more in Post-UTME add ' + two((s.pm > 50 ? 10 : 5) / s.pm * s.p) + '.' : '10 more marks in JAMB add ' + two(ten) + '. This aggregate has no Post-UTME mark.';
      $('warn').hidden = !!(s.ok || s.other); $('warn').textContent = s.ok || s.other ? '' : "We're still confirming the " + s.a + ' formula, so treat this as an estimate. Check with the school before you decide.';
      $('done').hidden = !ok; $('chan').href = s.ch; $('chan').textContent = s.other ? 'Join the OAE WhatsApp channel for admission updates' : 'Join our ' + s.a + ' WhatsApp channel for updates';
      if (ok) put('oae_saved_aggregate', { score: two(r.total), school: s.a });
      dock(r.total ? two(r.total) : '', ok ? 'See what this can get you' : still_need(r.missing));
      var C = cut && cut[s.id]; $('get').hidden = !(ok && C); if (!ok) return; if (!C) { $('dock-t').textContent = 'See your result'; return; }
      rows = C.c.map(function (c) { var d = A.round(r.total - c[2][0]); return { c: c, d: d, show: two(c[2][0]), note: d >= 0 ? 'Passed' : two(-d) + ' short' }; }).sort(function (a, b) { return (b.d >= 0) - (a.d >= 0) || (a.d >= 0 ? a.d - b.d : b.d - a.d); });
      var n = rows.filter(function (x) { return x.d >= 0; }).length;
      $('get-h').textContent = n ? 'Your score passes ' + n + ' of ' + rows.length + ' ' + s.a + ' courses' : 'Your score is below every ' + s.a + ' cut-off on our list';
      var p = $('get-p'), a = el('a', 'Check your admission chances'); a.href = '/admission/chance-predictor/index.html'; p.textContent = 'These are the merit cut-off marks for ' + C.years[0] + '. Your JAMB subjects must match the course too. Some states have a lower mark. '; p.appendChild(a); p.appendChild(document.createTextNode(' to see yours.')); list();
    };

    var course = function () { var C = s && cut && cut[s.id]; return C && C.c.filter(function (c) { return c[0] === $('course').value; })[0]; };
    var courses = function () {
      if (!s || !cut) return; var sel = $('course'), G = {}; sel.textContent = ''; var o = el('option', 'Choose a course'); o.value = ''; sel.appendChild(o);
      cut[s.id].c.forEach(function (c) { if (!G[c[1]]) { G[c[1]] = el('optgroup'); G[c[1]].label = c[1]; sel.appendChild(G[c[1]]); } G[c[1]].appendChild(el('option', c[0])); });
      if (v.course) sel.value = v.course; if (sel.selectedIndex < 0) sel.value = ''; draw();
    };
    var line = function (name, n, top, cls, i) { var li = el('li'), d = el('div'), t = el('span', null, 'track'), b = el('i', null, cls), lo = top * .3; d.appendChild(el('span', name)); d.appendChild(el('b', two(n))); t.appendChild(b); li.appendChild(d); li.appendChild(t); var w = 'scaleX(' + Math.max(.02, Math.min(1, (n - lo) / (top - lo))) + ')'; var old = $('lines').dataset['w' + i]; b.style.transform = old || 'scaleX(0)'; $('lines').dataset['w' + i] = w; requestAnimationFrame(function () { requestAnimationFrame(function () { b.style.transform = w; }); }); return li; };
    var drawChance = function () {
      var c = course(), wrote = !s || !s.p || all('[name=wrote]')[0].checked, say = function (big, t, n, dt) { $('verdict').textContent = big; $('say').textContent = t || ''; dock(n, dt); };
      if (s) $('f-putme').hidden = !s.p || !wrote;
      var clear = function () { ['tip', 'done', 'get'].forEach(function (i) { $(i).hidden = true; }); $('lines').textContent = ''; $('past').textContent = ''; };
      if (!s) { clear(); $('who').textContent = 'Your chances'; say('Choose your school to start.'); return; }
      $('who').textContent = s.a + (c ? ', ' + c[0] : '');
      if (!c) { clear(); say('Now choose your course.'); return; }
      var r = A.work(s.id, v), miss = r.missing.filter(function (k) { return wrote || k !== 'putme'; }), merit = c[2][0], st = $('state').value, mine = A.stateMark(c, st), low = mine == null ? merit : mine, years = cut[s.id].years;
      $('lines').textContent = ''; $('past').textContent = '';
      if (!miss.length && wrote) $('lines').appendChild(line('You', r.total, r.of, 'c0', 0));
      $('lines').appendChild(line('Merit cut-off', merit, r.of, 'c2', 1)); if (mine != null && mine < merit) $('lines').appendChild(line('Cut-off for ' + st, mine, r.of, 'c1', 2));
      var seen = years.map(function (y, i) { return [y, c[2][i]]; }).filter(function (x) { return x[1] != null; }).reverse();
      if (seen.length > 1) { var vals = seen.map(function (x) { return x[1]; }), lo = Math.min.apply(0, vals) - 4, hi = Math.max.apply(0, vals), ul = el('ul', null, 'yrs'); $('past').appendChild(el('h3', 'Merit cut-off over the years')); seen.forEach(function (x) { var li = el('li'), b = el('i'); li.appendChild(el('b', two(x[1]))); b.style.height = Math.round(14 + (x[1] - lo) / (hi - lo) * 40) + 'px'; li.appendChild(b); li.appendChild(document.createTextNode(x[0])); ul.appendChild(li); }); $('past').appendChild(ul); }
      $('done').hidden = !!miss.length; $('yr').textContent = years[0]; $('tip').hidden = true; $('get').hidden = !!miss.length;
      if (miss.length) { say('The cut-off is ' + two(merit) + '.', still_need(miss)); return; }
      var noState = st && mine == null ? ' ' + s.a + ' has no separate cut-off for ' + st + ' on our list, so merit is the one to beat.' : !st && Object.keys(c[3]).length ? ' Choose your state too. Your cut-off may be lower.' : '', others;
      if (wrote) {
        var d = A.round(r.total - merit), e = A.round(r.total - low);
        if (d >= 2) say('You are ' + two(d) + ' above the merit cut-off.', 'This is a strong position. Upload your documents early and watch for the admission list.', two(r.total), two(d) + ' above the cut-off');
        else if (d >= 0) say('You passed the merit cut-off, but only just.', 'You have ' + two(r.total) + ' and the mark was ' + two(merit) + '. If it goes up this year you could miss it, so keep a second course in mind.', two(r.total), 'Just above the cut-off');
        else if (e >= 0) say('You passed the cut-off for ' + st + '.', 'You are ' + two(-d) + ' below merit, but ' + two(e) + ' above the ' + st + ' mark. Make sure your state is correct on your JAMB profile.', two(r.total), 'Above the cut-off for ' + st);
        else if (e >= -3) say('You are close, but ' + two(-e) + ' short.', 'Cut-off marks move a little every year. Think about a course below that you have already passed.' + noState, two(r.total), two(-e) + ' below the cut-off');
        else say('You are ' + two(-e) + ' below the cut-off.', 'This course is out of reach with this score. Look at the courses below that you have already passed.' + noState, two(r.total), two(-e) + ' below the cut-off');
        others = cut[s.id].c.map(function (x) { var y = A.stateMark(x, st), use = y == null ? x[2][0] : Math.min(y, x[2][0]), q = A.round(r.total - use); return { c: x, d: q, show: two(use), note: q >= 0 ? use < x[2][0] ? 'Passed for ' + st : 'Passed' : two(-q) + ' short' }; });
      } else {
        var n = A.need(s.id, v, low), nm = A.need(s.id, v, merit), f = function (x) { return x % 1 ? x.toFixed(1) : String(x); };
        if (n > s.pm) say('This one is out of reach.', 'Even ' + s.pm + ' out of ' + s.pm + ' in the Post-UTME would not reach ' + two(low) + '. Look at the courses below.' + noState, s.pm + '+', 'Out of reach for this course');
        else { say('You need ' + f(n) + ' out of ' + s.pm + ' in the Post-UTME.', (mine != null && mine < merit ? 'That reaches the ' + st + ' cut-off. For merit you need ' + (nm > s.pm ? 'more than ' + s.pm : f(nm)) + '. ' : 'That reaches the merit cut-off of ' + two(merit) + '. ') + (n / s.pm < .5 ? 'Most schools also set a pass mark, so aim for at least half.' : n / s.pm <= .6 ? 'You can do it with steady practice.' : n / s.pm <= .8 ? 'It is a high mark, so start practising now.' : 'That is a very high mark. Keep a second course in mind.') + noState, f(n), 'out of ' + s.pm + ' needed in Post-UTME'); $('tip').hidden = false; $('tip').textContent = ''; var a = el('a', 'Practise for the ' + s.a + ' Post-UTME'); a.href = '/quizzes/post-utme/'; $('tip').appendChild(a); }
        others = cut[s.id].c.map(function (x) { var y = A.stateMark(x, st), use = y == null ? x[2][0] : Math.min(y, x[2][0]), q = A.need(s.id, v, use); return { c: x, d: s.pm - q, show: q > s.pm ? 'Over ' + s.pm : f(q), note: q > s.pm ? 'Out of reach' : 'needed of ' + s.pm }; });
      }
      var same = function (x) { return x.c[1] === c[1]; }; others = others.filter(function (x) { return x.c[0] !== c[0]; });
      var pass = others.filter(function (x) { return x.d >= 0; }); rows = pass.sort(function (a, b) { return same(b) - same(a) || a.d - b.d; });
      $('get').hidden = !rows.length; $('get-h').textContent = wrote ? rows.length + ' other ' + s.a + (rows.length === 1 ? ' course' : ' courses') + ' you have passed' : 'Other courses within your reach';
      $('get-p').textContent = (wrote ? 'Courses in the same faculty come first. ' : 'This is the Post-UTME mark each one needs. ') + 'Tap a course to check it. Your JAMB subjects must match it too.'; list();
    };
    var draw = function () { full = full && !onlyChance; if (onlyChance) drawChance(); else drawCalc(); };
    if (onlyChance) { if (v.state) $('state').value = v.state; $('state').addEventListener('change', function () { v.state = this.value; save(); draw(); }); $('course').addEventListener('change', function () { v.course = this.value; save(); draw(); }); }
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    $('school').addEventListener('change', function () { full = false; $('get-q').value = ''; pick(this.value); });
    $('share').addEventListener('click', function () { var url = location.origin + location.pathname; if (onlyChance) share($('who').textContent + ': ' + $('verdict').textContent + ' Check yours on OAE:', url); else share('My ' + (s.other ? '' : s.a + ' ') + 'aggregate is ' + two(A.work(s.id, v).total) + '. Work out yours on OAE:', url + '?school=' + s.id); });
    $('print').addEventListener('click', function () { window.print(); });
    var ask = (new URLSearchParams(location.search).get('school') || '').toLowerCase(), start = ask || v.school, can = [].some.call($('school').options, function (o) { return o.value && o.value === start; });
    if (can) { $('school').value = start; pick(start); } else draw();
    return;
  }

  /* School search on the Admission page and the error page */
  if ($('hq')) {
    var HS, hload = function () { return HS ? Promise.resolve() : fetch('/Assets/data/school-list.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { HS = d; }); };
    $('hq').addEventListener('input', function () { hload().then(function () {
      var q = plain($('hq').value), ul = $('hl'); ul.textContent = ''; $('hs').textContent = ''; if (q.length < 2) return;
      var w = q.split(' '), hit = HS.filter(function (s) { var t = plain(s[1] + ' ' + s[2] + ' ' + s[0]); return w.every(function (x) { return t.indexOf(x) > -1; }); }), k = function (s) { return plain(s[2]) === q || s[0] === q ? 0 : plain(s[2]).indexOf(q) === 0 ? 1 : 2; };
      hit.sort(function (a, b) { return k(a) - k(b); }).slice(0, 6).forEach(function (s) { var li = el('li'), a = el('a', s[1]); a.href = '/admission/schools/' + s[0] + '.html'; li.appendChild(a); ul.appendChild(li); });
      $('hs').textContent = hit.length ? hit.length > 6 ? 'Showing 6 of ' + hit.length + '. Keep typing to narrow it down.' : '' : 'No school by that name. Try another word or its short name.';
    }, function () { $('hs').textContent = 'The school list could not load. Check your internet and try again.'; }); });
  }

  /* Subject checker */
  if (!$('subj')) return;
  var L = [], picks = [], tabs = [$('t1'), $('t2')];
  var tab = function (i, focus) { tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === i); t.tabIndex = k === i ? 0 : -1; $('p' + (k + 1)).hidden = k !== i; }); if (focus) tabs[i].focus(); };
  tabs.forEach(function (t, i) { t.addEventListener('click', function () { tab(i); }); t.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); tab(1 - i, true); } }); });
  var slug = function (n) { return plain(n).replace(/ /g, '-'); }, ALIAS = { medicine: 'mbbs doctor', 'mass communication': 'masscom mass comm media', 'computer science': 'comp sci cs', accounting: 'accountancy accounts', 'nursing science': 'nurse', 'medical laboratory science': 'mls med lab', 'electrical electronics engineering': 'elect elect', 'information and communication technology': 'ict it', law: 'llb lawyer', 'hospitality and tourism management': 'hotel' };
  var open = function (c, move) {
    $('cl').textContent = ''; $('cs').textContent = ''; $('cq').value = c[0]; $('cn').textContent = c[0]; $('card').hidden = false; var four = $('four'); four.textContent = '';
    /* When the last places share one rule, say it once as a whole: first, second and third choice */
    var same = c.slice(1).filter(function (x, i, l) { return l.indexOf(x) !== i || l.lastIndexOf(x) !== i; }), k = 0;
    ['ENG'].concat(c.slice(1)).forEach(function (x, i) {
      var li = el('li'); li.style.setProperty('--i', i); var sure = x === 'ENG' || !!A.SUBJECTS[x]; if (sure) li.className = 'sure';
      if (x === 'ENG') { li.appendChild(el('b', 'Use of English')); li.appendChild(el('span', 'For every course')); }
      else if (sure) { li.appendChild(el('b', A.SUBJECTS[x])); li.appendChild(el('span', 'You must have this')); }
      else { var t = A.slotName(x), again = same.indexOf(x) > -1 && k++ > 0, grp = /[@*]/.test(x); li.appendChild(el('b', again ? 'One more from the same list' : grp ? t : 'Choose one')); li.appendChild(el('span', again ? 'Not the one you already chose' : grp ? x === '*' ? 'Pick one that helps your course' : 'Like ' + A.allowed(x).filter(function (y) { return c.indexOf(y) < 0; }).slice(0, 4).map(function (y) { return A.SUBJECTS[y]; }).join(', ') : t)); }
      four.appendChild(li);
    });
    $('olv').textContent = 'You need five credits: English Language, Mathematics and the subjects above.' + (c.slice(1).indexOf('MAT') > -1 ? ' Add any other subject that fits your course to make five.' : '');
    try { history.replaceState(null, '', '#' + slug(c[0])); } catch (e) {} document.title = 'JAMB subjects for ' + c[0] + ' | OAE'; $('said').textContent = ''; if (move) $('card').scrollIntoView({ block: 'start' });
    $('share').onclick = function () { share('JAMB subjects for ' + c[0] + ': Use of English, ' + c.slice(1).map(function (x) { return A.slotName(x); }).join('; ') + '.', location.href); };
  };
  var search = function () {
    var q = plain($('cq').value), ul = $('cl'); ul.textContent = ''; $('cs').textContent = ''; $('card').hidden = true; if (!q) return;
    var w = q.split(' '), hit = L.filter(function (c) { var n = plain(c[0]), t = n + ' ' + (ALIAS[n] || (n.indexOf('medicine and surgery') === 0 ? ALIAS.medicine : '')); return w.every(function (x) { return t.split(' ').some(function (y) { return y.indexOf(x) === 0; }); }); });
    hit.sort(function (a, b) { return (plain(b[0]).indexOf(q) === 0) - (plain(a[0]).indexOf(q) === 0); });
    hit.slice(0, 8).forEach(function (c) { var li = el('li'), b = el('button', c[0]); b.type = 'button'; b.addEventListener('click', function () { open(c); }); li.appendChild(b); ul.appendChild(li); });
    $('cs').textContent = hit.length ? '' : 'We don\'t have that course yet. Try one word, like "engineering".';
  };
  $('cq').addEventListener('input', search); $('cq').addEventListener('focus', function () { this.select(); });
  $('cq').addEventListener('keydown', function (e) { if (e.key === 'Enter') { var b = $('cl').querySelector('button'); if (b) b.click(); } });
  var boxes = all('.chips input'), names = function () { return picks.map(function (x) { return A.SUBJECTS[x]; }); };
  var fits = function () {
    var out = $('fits'), left = 3 - picks.length; out.textContent = ''; $('clr').hidden = !picks.length; boxes.forEach(function (b) { b.checked = picks.indexOf(b.value) > -1; b.disabled = !left && !b.checked; });
    $('pk').textContent = !picks.length ? 'Use of English is for everyone. Pick your other three.' : left ? names().join(', ') + '. Pick ' + left + ' more.' : 'Use of English, ' + names().join(', ') + '.'; if (left) return;
    var yes = [], near = []; L.forEach(function (c) { var f = A.fit(c, picks); if (f.n === 3) yes.push([c]); else if (f.n === 2) near.push([c, c[f.put.indexOf(null) + 1], picks.filter(function (x) { return f.put.indexOf(x) < 0; })[0]]); });
    var ul = function (l, note) { var u = el('ul', null, 'marks'); l.forEach(function (x, i) { var li = el('li'), b = el('button', x[0][0]); li.style.setProperty('--i', i); b.type = 'button'; b.addEventListener('click', function () { tab(0); open(x[0], true); }); li.appendChild(b); if (note) li.appendChild(el('small', note(x))); u.appendChild(li); }); return u; };
    out.appendChild(el('h2', yes.length ? 'You can study ' + yes.length + (yes.length === 1 ? ' course' : ' courses') : 'No course on our list takes these three together')); if (yes.length) { out.appendChild(el('p', 'Tap a course to see its subjects.')); out.appendChild(ul(yes)); }
    near = near.filter(function (x) { return !/[@*]/.test(x[1]); }); if (near.length) { out.appendChild(el('h3', 'Change one subject and you can also study')); out.appendChild(ul(near.slice(0, 20), function (x) { return 'Change ' + A.SUBJECTS[x[2]] + ' to ' + A.slotName(x[1].split('|').filter(function (y) { return picks.indexOf(y) < 0; }).join('|')); })); }
    if (!still) out.animate && out.animate([{ opacity: 0 }, { opacity: 1 }], 250);
  };
  boxes.forEach(function (b) { b.addEventListener('change', function () { if (b.checked) { if (picks.length < 3) picks.push(b.value); } else picks = picks.filter(function (x) { return x !== b.value; }); fits(); if (picks.length === 3 && b.checked) $('fits').scrollIntoView({ block: 'start' }); }); });
  $('clr').addEventListener('click', function () { picks = []; fits(); boxes[0].focus({ preventScroll: true }); $('subj').scrollIntoView({ block: 'start' }); });
  fetch('/Assets/data/course-subjects.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    L = d; fits(); var h = decodeURIComponent(location.hash.slice(1)), c = L.filter(function (x) { return slug(x[0]) === h; })[0]; if (c) open(c); else if ($('cq').value) search();
  }).catch(function () { $('cs').textContent = 'The course list could not load. Check your internet and open the page again.'; });
})();
