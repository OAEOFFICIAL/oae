(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); }, still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  if ($('lines')) {
  /* The four stage buttons change what is beside them. They stop moving when someone touches them. */
  var tabs = all('#lines button'), panes = all('.pane'), now = 0, timer;
  var CODE = 'names = ["Ada", "Bola", "Musa"]\nfor name in names:\n    print("Welcome,", name)', typing;
  function type() {
    clearInterval(typing); var n = still ? CODE.length : 0; $('res').textContent = '';
    var step = function () { n = Math.min(CODE.length, n + 2); $('src').textContent = CODE.slice(0, n); if (n >= CODE.length) { clearInterval(typing); ['Ada', 'Bola', 'Musa'].forEach(function (x, i) { setTimeout(function () { if (now === 3) $('res').textContent += 'Welcome, ' + x + '\n'; }, still ? 0 : 350 + i * 260); }); } };
    if (still) step(); else typing = setInterval(step, 45);
  }
  function go(i) { if (i === now) return; now = i; tabs.forEach(function (t, k) { t.classList.toggle('on', k === i); t.setAttribute('aria-pressed', k === i); }); panes.forEach(function (p, k) { p.classList.toggle('on', k === i); }); if (i === 3) type(); }
  function stop() { clearInterval(timer); timer = 0; }
  tabs.forEach(function (t, i) { t.setAttribute('aria-pressed', i === 0); t.addEventListener('click', function () { stop(); go(i); var b = $('stage').getBoundingClientRect(); if (b.top > innerHeight * .45) scrollBy({ top: $('lines').getBoundingClientRect().top - 82, behavior: still ? 'auto' : 'smooth' }); }); });
  ['pointerdown', 'focusin', 'pointerenter'].forEach(function (n) { $('stage').addEventListener(n, stop); });
  if (!still) timer = setInterval(function () { go((now + 1) % 4); }, 5000);

  /* Questions */
  var Q = JSON.parse($('qdata').textContent), at = 0, right = 0, btns = all('#qo button');
  btns.forEach(function (b, i) { b.addEventListener('click', function () {
    var q = Q[at], ok = i === q[4], last = at === Q.length - 1;
    btns.forEach(function (x) { x.disabled = true; }); btns[q[4]].className = 'ok'; if (ok) right++; else b.className = 'no';
    $('qe').textContent = (ok ? 'Correct. ' : 'Not this one. The answer is ' + 'ABCD'[q[4]] + '. ') + q[5] + (last ? ' You got ' + right + ' out of ' + Q.length + '.' : '');
    $('qnext').hidden = last; $('qmore').hidden = !last;
  }); });
  $('qnext').addEventListener('click', function () {
    var q = Q[++at]; $('qs').textContent = q[0]; $('qn').textContent = 'Question ' + (at + 1) + ' of ' + Q.length; $('qt').textContent = q[2]; $('qe').textContent = 'Pick an answer.';
    btns.forEach(function (b, i) { b.className = ''; b.disabled = false; b.querySelector('span').textContent = q[3][i]; }); $('qnext').hidden = true; btns[0].focus({ preventScroll: true });
  });

  /* Aggregate */
  var r = all('.agg input'); r.forEach(function (x) { x.addEventListener('input', function () { r.forEach(function (y, i) { $('v' + i).textContent = y.value; }); $('ag').textContent = (r[0].value / 8 + +r[1].value + +r[2].value).toFixed(2); }); });

  /* GPA: grade point times units, added up, over the units */
  var rows = all('.gpa .gr'), UNITS = [2, 3, 3, 2];
  function gpa() {
    var sum = 0, n = 0; rows.forEach(function (x, i) { sum += UNITS[i] * x.querySelector('[aria-pressed=true]').dataset.p; n += UNITS[i]; }); var g = Math.round(sum / n * 100) / 100;
    $('gp').textContent = g.toFixed(2); $('gc').textContent = g >= 4.5 ? 'First class' : g >= 3.5 ? 'Second class upper' : g >= 2.4 ? 'Second class lower' : g >= 1.5 ? 'Third class' : g >= 1 ? 'Pass' : 'Below a pass';
  }
  rows.forEach(function (x) { x.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; [].forEach.call(x.querySelectorAll('button'), function (y) { y.setAttribute('aria-pressed', y === b); }); gpa(); }); }); gpa();

  /* School search */
  var S = null, plain = function (s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
  var load = function () { return S ? Promise.resolve() : fetch('/Assets/data/school-list.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { S = d; }); };
  $('sq').addEventListener('focus', function () { load().catch(function () {}); });
  $('sq').addEventListener('input', function () { load().then(find, function () { $('sr').textContent = 'The school list could not load. Check your internet and try again.'; }); });
  function find() {
    var v = plain($('sq').value.trim()), sl = $('sl'); sl.textContent = ''; if (v.length < 2) { $('sr').textContent = ''; return; }
    var w = v.split(/\s+/), hits = S.filter(function (s) { var t = plain(s[1] + ' ' + s[2] + ' ' + s[0]); return w.every(function (x) { return t.indexOf(x) > -1; }); }), k = function (s) { return plain(s[2]) === v || s[0] === v ? 0 : plain(s[2]).indexOf(v) === 0 ? 1 : 2; };
    hits.sort(function (a, b) { return k(a) - k(b); });
    $('sr').textContent = hits.length > 5 ? 'Showing 5 of ' + hits.length + '. Keep typing to narrow it down.' : hits.length ? '' : 'No school by that name. Try another word or its short name.';
    hits.slice(0, 5).forEach(function (s) { var li = document.createElement('li'), a = document.createElement('a'); a.href = '/admission/schools/' + s[0] + '.html'; a.textContent = s[1]; li.appendChild(a); sl.appendChild(li); });
  }

  /* "Where are you now?" It greets by the time of day, and remembers on this phone the choice and the steps already opened */
  var hour = new Date().getHours(), who = all('.who button'), ways = all('.way'), K = 'oaeStage', mem = { on: 0, seen: {} };
  try { var old = JSON.parse(localStorage.getItem(K)); if (old && old.seen && ways[old.on]) mem = old; } catch (x) {}
  var keep = function () { try { localStorage.setItem(K, JSON.stringify(mem)); } catch (x) {} };
  $('hi').textContent = hour < 4 || hour > 16 ? 'Good evening.' : hour < 12 ? 'Good morning.' : 'Good afternoon.';
  function steps() {
    var seen = mem.seen[mem.on] || [], li = [].slice.call(ways[mem.on].children), next = li.findIndex(function (_, k) { return seen.indexOf(k) < 0; });
    who.forEach(function (b, k) { b.setAttribute('aria-pressed', k === mem.on); }); ways.forEach(function (w, k) { w.classList.toggle('on', k === mem.on); });
    li.forEach(function (x, k) { var ok = seen.indexOf(k) > -1; x.classList.toggle('ok', ok); x.classList.toggle('next', k === next); x.querySelector('em').textContent = ok ? 'Opened' : k !== next ? '' : seen.length ? 'Next for you' : 'Start here'; });
    $('again').textContent = next < 0 ? 'You have opened every step. Well done. You can go back to any of them.' : '';
  }
  who.forEach(function (b, k) { b.addEventListener('click', function () { mem.on = k; keep(); steps(); }); });
  ways.forEach(function (w, i) { [].forEach.call(w.children, function (x, k) { x.firstChild.addEventListener('click', function () { var s = mem.seen[i] = mem.seen[i] || []; if (s.indexOf(k) < 0) s.push(k); keep(); }); }); });
  addEventListener('pageshow', function (x) { if (x.persisted) steps(); }); steps();

  /* Things that play when they come into view */
  [].slice.call(document.querySelectorAll('.sec h2,.about h2,.turn h2')).forEach(function (x) { var s = document.createElement('span'); while (x.firstChild) s.appendChild(x.firstChild); x.appendChild(s); x.classList.add('wipe'); });
  all('.exams,.tech,.why,.rows,#plans tbody').forEach(function (g) { [].forEach.call(g.children, function (x, i) { x.classList.add('rise'); x.style.setProperty('--d', i); }); });
  all('.big,.about .say,.links').forEach(function (x) { x.classList.add('rise'); });
  all('.wall li').forEach(function (x, i) { if (x.parentNode.className !== 'wall') return; x.classList.add('wait'); x.style.setProperty('--d', i % 4); });
  var watch = all('.wipe,.rise,.wall>li,[data-n],.start .w');
  function count(x) {
    var end = +x.dataset.n, tail = 'plain' in x.dataset ? '' : '+', t0;
    if (still) return;
    x.style.minWidth = x.offsetWidth + 'px'; x.style.display = 'inline-block';
    (function f(t) { t0 = t0 || t; var p = Math.min(1, (t - t0) / 1900), v = Math.round(end * (1 - Math.pow(1 - p, 4))); x.textContent = v.toLocaleString('en') + tail; if (p < 1) requestAnimationFrame(f); })(performance.now());
  }
  if ('IntersectionObserver' in window) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (!x.isIntersecting) return; o.unobserve(x.target); x.target.classList.add('in'); if (x.target.dataset.n) count(x.target); }); }, { threshold: .15 });
    watch.forEach(function (x) { o.observe(x); });
  } else watch.forEach(function (x) { x.classList.add('in'); });

  /* The mock clock ticks and the school box types, only while they can be seen */
  if (!still) {
    var left = 7200, names = ['UNILAG', 'UI', 'OAU', 'LASU', 'UNIBEN', 'ABU'], ni = 0, ch = 6, back = false, rest = 12, seen = function (x) { var b = x.getBoundingClientRect(); return b.bottom > 0 && b.top < innerHeight && !document.hidden; };
    setInterval(function () { if (!seen($('clock'))) return; left = left > 1 ? left - 1 : 7200; var two = function (n) { return (n < 10 ? '0' : '') + n; }; $('clock').textContent = Math.floor(left / 3600) + ':' + two(Math.floor(left % 3600 / 60)) + ':' + two(left % 60); }, 1000);
    setInterval(function () { if (!seen($('typed'))) return; if (rest) { rest--; return; } if (back) { if (--ch <= 0) { ch = 0; back = false; ni = (ni + 1) % names.length; } } else if (++ch >= names[ni].length) { ch = names[ni].length; back = true; rest = 12; } $('typed').textContent = names[ni].slice(0, ch); }, 130);
  }
  }

  /* How many questions each subject has today */
  var banks = [].slice.call(document.querySelectorAll('[data-bank]'));
  if (banks.length) fetch('/quizzes/bank/index.json').then(function (r) { return r.json(); }).then(function (d) { banks.forEach(function (b) { var s = d.subjects[b.dataset.bank]; if (s) b.textContent = s.count + ' questions with corrections'; }); }).catch(function () {});

  if ('serviceWorker' in navigator && location.pathname === '/') addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
})();
