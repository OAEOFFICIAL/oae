/* JAMB registration guide: countdown, the phone, the line, the checklist and the dates. Times are Lagos time. */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); }, still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Countdown: to the e-PIN day, then the closing day, then the exam */
  var goals = [['2027-01-15T18:00:00+01:00', 'Get your e-PIN by 15 January'], ['2027-01-17T18:00:00+01:00', 'Finish your registration by 17 January'], ['2027-03-15T08:00:00+01:00', 'Registration has closed. The UTME starts in'], ['2027-03-26T00:00:00+01:00', '']], ids = ['cd', 'ch', 'cm', 'cs'];
  function put(el, s) {
    if (el.dataset.v === s) return; var was = el.dataset.v || ''; el.dataset.v = s; el.textContent = '';
    s.split('').forEach(function (c, k) { var i = document.createElement('i'); i.textContent = c; if (was && was[k] !== c) i.className = 'new'; el.appendChild(i); });
  }
  function tick() {
    var now = Date.now(), g = goals.filter(function (x) { return new Date(x[0]) > now; })[0], box = $('count');
    if (!g || !g[1]) { box.classList.add('over'); $('what').textContent = g ? 'The 2027 UTME is going on now.' : 'Registration for 2027 has closed.'; return; }
    if ($('what').textContent !== g[1]) $('what').textContent = g[1];
    var s = Math.floor((new Date(g[0]) - now) / 1000);
    [Math.floor(s / 86400), Math.floor(s % 86400 / 3600), Math.floor(s % 3600 / 60), s % 60].forEach(function (v, k) { put($(ids[k]), (v < 10 ? '0' : '') + v); });
  }
  tick(); setInterval(function () { if (!document.hidden) tick(); }, 1000);

  /* The phone types the text, sends it and gets the code. It rests when nobody can see it. */
  if (!still) {
    var TEXT = 'NIN 12345678901', t = 0, sent = $('sent'), reply = $('reply'), typing = $('typing');
    sent.classList.remove('show'); reply.classList.remove('show');
    setInterval(function () {
      var b = $('phone').getBoundingClientRect(); if (document.hidden || b.bottom < 0 || b.top > innerHeight) return;
      t++;
      if (t === 1) { sent.classList.remove('show'); reply.classList.remove('show'); }
      if (t > 8 && t <= 8 + TEXT.length) typing.textContent = TEXT.slice(0, t - 8);
      if (t === 30) { typing.textContent = ''; sent.classList.add('show'); }
      if (t === 42) reply.classList.add('show');
      if (t === 105) t = 0;
    }, 110);
  }

  /* The green line follows the reader down the steps */
  var road = $('road'), ink = $('ink'), st = all('.st'), wait;
  function draw() {
    wait = 0; var mid = innerHeight * .62, line = ink.parentNode.getBoundingClientRect(), p = Math.max(0, Math.min(1, (mid - line.top) / line.height)), at = -1;
    ink.style.transform = 'scaleY(' + p + ')';
    st.forEach(function (x, i) { var on = x.getBoundingClientRect().top + 30 < mid; x.classList.toggle('on', on); if (on) at = i; });
    st.forEach(function (x, i) { x.classList.toggle('at', i === at); });
  }
  if (road) { var ask = function () { if (!wait) wait = requestAnimationFrame(draw); }; addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); draw(); }

  /* Checklist */
  var key = 'oae-jamb-ready-2027', ck = all('#ready input'), have = [];
  try { have = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) {}
  function show() { var n = ck.filter(function (c) { return c.checked; }).length; $('got').textContent = n; $('fill').style.transform = 'scaleX(' + n / ck.length + ')'; $('done').hidden = n < ck.length; }
  ck.forEach(function (c) { c.checked = have.indexOf(c.value) > -1; c.addEventListener('change', function () { try { localStorage.setItem(key, JSON.stringify(ck.filter(function (x) { return x.checked; }).map(function (x) { return x.value; }))); } catch (e) {} show(); }); });
  show();

  /* Dates: what has passed and what is next */
  var day = new Date(Date.now() + 36e5).toISOString().slice(0, 10), next = false;
  all('.dates li').forEach(function (li) {
    var em = li.querySelector('em'), a = li.dataset.from, z = li.dataset.to;
    if (z < day) { li.className = 'past'; em.textContent = 'Passed'; }
    else if (a <= day) { li.className = 'next'; em.textContent = a === z ? 'Today' : 'Now'; }
    else { var n = Math.round((new Date(a) - new Date(day)) / 864e5); em.textContent = n === 1 ? 'Tomorrow' : 'In ' + n + ' days'; if (!next) { li.className = 'next'; next = true; } }
  });
})();
