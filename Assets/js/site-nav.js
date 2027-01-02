/* The top bar: closes itself, marks the page you are on, and searches the site's pages and schools */
(function () {
  'use strict';
  var bar = document.querySelector('.oae-bar'); if (!bar) return;
  var menu = bar.querySelector('.ob-menu'), box = bar.querySelector('.ob-find input'), hits = bar.querySelector('.ob-hits'), all = function (s) { return [].slice.call(bar.querySelectorAll(s)); };
  document.addEventListener('click', function (e) { if (menu.open && (!menu.contains(e.target) || e.target.closest('a'))) menu.open = false; });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });

  var tidy = function (p) { return p.replace(/index\.html$/, '').replace(/\.html$/, '').replace(/\/?$/, '/'); }, here = tidy(location.pathname), best = null;
  all('.ob-cols li a').forEach(function (a) { if (a.hash) return; var p = tidy(a.pathname); if (here.indexOf(p) === 0 && (!best || p.length > tidy(best.pathname).length)) best = a; });
  if (best) { best.classList.add('here'); if (tidy(best.pathname) === here) best.setAttribute('aria-current', 'page'); var n = all('.ob-cols section').indexOf(best.closest('section')); all('.ob-top a')[n].classList.add('here'); }

  try { if (localStorage.getItem('oae_user')) { var me = bar.querySelector('.ob-me'), d = me.querySelector('a'); d.href = '/dashboard.html'; d.textContent = 'My dashboard'; me.lastElementChild.remove(); } } catch (x) {}

  var plain = function (s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
  var MORE = { '/jamb/': 'utme cbt mock syllabus registration', '/quizzes/post-utme/': 'screening', '/quizzes/': 'quiz past questions cbt mock exam', '/university/cgpa-calculator/': 'gpa grade first class result', '/university/': 'uni undergraduate campus 100 level 200 level', '/admission/subject-combinations/': 'subject combination requirements', '/skills/tech/': 'coding html css javascript python programming', '/community/': 'whatsapp telegram', '/admission/schools/': 'universities polytechnics colleges guides', '/admission/chance-predictor/': 'predictor', '/learn/': 'english mathematics maths biology' };
  var pages = all('.ob-cols section').reduce(function (o, s) { var t = s.querySelector('h2').textContent; [].forEach.call(s.querySelectorAll('li a'), function (a) { var u = a.getAttribute('href'); o.push([u, a.textContent, t, plain(a.textContent + ' ' + t + ' ' + (MORE[u] || ''))]); }); return o; }, []), schools = null, asked = 0;
  function load() { if (asked) return; asked = 1; fetch('/Assets/data/school-list.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (l) { schools = l.map(function (s) { return ['/admission/schools/' + s[0] + '.html', s[1], 'School', plain(s[1] + ' ' + s[2] + ' ' + s[0]), plain(s[2])]; }); find(); }).catch(function () { asked = 0; }); }
  function find() {
    var v = plain(box.value.trim()), w = v.split(/\s+/); hits.textContent = ''; if (v.length < 2) return;
    var score = function (x) { return x[4] === v ? 0 : plain(x[1]).indexOf(v) === 0 ? 1 : 2; };
    var got = pages.concat(schools || []).filter(function (x) { return w.every(function (y) { return x[3].indexOf(y) > -1; }); }).sort(function (a, b) { return score(a) - score(b); }).slice(0, 7);
    got.forEach(function (x) { var li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('small'); a.href = x[0]; a.textContent = x[1]; s.textContent = x[2]; a.appendChild(s); li.appendChild(a); hits.appendChild(li); });
    if (!got.length) { var li = document.createElement('li'), t = document.createElement('span'); t.textContent = schools || !asked ? 'Nothing by that name. Try another word.' : 'Searching...'; li.appendChild(t); hits.appendChild(li); }
  }
  box.addEventListener('focus', load); box.addEventListener('input', function () { load(); find(); });
  box.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var a = hits.querySelector('a'); if (a) a.click(); } });
})();
