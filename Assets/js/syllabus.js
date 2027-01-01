(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); };

  /* Subject page: tick topics off. The ticks stay on this phone or computer. */
  var box = $('topics');
  if (box) {
    var key = 'oae-syllabus-' + box.dataset.slug, cks = all('.ck input'), dets = all('.t details'), done = [];
    try { done = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) {}
    var show = function () {
      var n = cks.filter(function (c) { return c.checked; }).length;
      $('count').textContent = n + ' of ' + cks.length + ' covered';
      $('fill').style.transform = 'scaleX(' + n / cks.length + ')';
    };
    cks.forEach(function (c) {
      c.checked = done.indexOf(c.value) > -1;
      c.addEventListener('change', function () {
        try { localStorage.setItem(key, JSON.stringify(cks.filter(function (x) { return x.checked; }).map(function (x) { return x.value; }))); } catch (e) {}
        show();
      });
    });
    show();
    var b = $('openall'), open = false;
    b.addEventListener('click', function () { open = !open; dets.forEach(function (d) { d.open = open; }); b.textContent = open ? 'Close all' : 'Open all'; });
    var go = function () { var t = location.hash.length > 1 && $(location.hash.slice(1)), d = t && t.querySelector(':scope>details'); if (d) { d.open = true; t.scrollIntoView(); } };
    addEventListener('hashchange', go); go();
  }

  /* Main page: search subjects and every topic inside them */
  var q = $('q');
  if (q) {
    var data = JSON.parse($('topic-data').textContent), list = $('list'), hits = $('hits'), plain = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    q.addEventListener('input', function () {
      var v = plain(q.value.trim()), ul = $('found'); list.hidden = !!v; hits.hidden = !v; ul.textContent = '';
      if (!v) return;
      var n = 0;
      var add = function (href, a, b) { if (n++ > 39) return; var li = document.createElement('li'), l = document.createElement('a'), s = document.createElement('small'); l.href = href; l.textContent = a; s.textContent = b; l.appendChild(s); li.appendChild(l); ul.appendChild(li); };
      data.forEach(function (d) { if (plain(d.n + ' ' + d.s).indexOf(v) > -1) add('/jamb/syllabus/' + d.s + '/', d.n, d.t.length + ' topics'); });
      var later = [];
      data.forEach(function (d) { d.t.forEach(function (t, i) {
        var href = '/jamb/syllabus/' + d.s + '/#t' + (i + 1), inside;
        if (plain(t[0]).indexOf(v) > -1) add(href, t[0], d.n);
        else if (v.length > 2 && (inside = t[1].filter(function (x) { return plain(x).indexOf(v) > -1; })[0])) later.push([href, t[0], d.n + ': ' + (inside.length > 90 ? inside.slice(0, 90) + '…' : inside)]);
      }); });
      later.forEach(function (x) { add(x[0], x[1], x[2]); });
      $('hits-title').textContent = n ? (n === 1 ? '1 result' : n + ' results') : 'Nothing found. Try a shorter word.';
    });
  }
})();
