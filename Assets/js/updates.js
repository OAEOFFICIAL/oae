/* Shows the posts in updates-database.js. Posts older than 8 months move to "Older news" by themselves. */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, line = new Date(Date.now() - 245 * 864e5).toISOString().slice(0, 10);
  var posts = oaeNewsDatabase.slice().sort(function (a, b) { return a.date < b.date ? 1 : a.date > b.date ? -1 : b.id - a.id; });
  function add(ol, p, i) {
    var li = document.createElement('li'), t = document.createElement('time'), d = document.createElement('div'), h = document.createElement('h3'), x = document.createElement('p');
    li.style.setProperty('--i', Math.min(i, 8)); t.dateTime = p.date; t.textContent = new Date(p.date + 'T12:00:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
    h.textContent = p.title; x.innerHTML = p.content; d.appendChild(h); d.appendChild(x);
    if (p.link) { var a = document.createElement('a'); a.href = p.link; a.textContent = p.linkText || 'Read more'; d.appendChild(a); }
    li.appendChild(t); li.appendChild(d); ol.appendChild(li);
  }
  function show(f) {
    var l = posts.filter(function (p) { return !f || p.category === f; }), o = l.filter(function (p) { return p.date < line; }), n = l.filter(function (p) { return p.date >= line; });
    $('now').textContent = $('old').textContent = ''; n.forEach(function (p, i) { add($('now'), p, i); }); o.forEach(function (p, i) { add($('old'), p, n.length + i); });
    $('oldbox').hidden = !o.length; $('none').textContent = n.length ? '' : 'No new post here yet.';
  }
  var bs = [].slice.call(document.querySelectorAll('#filters button'));
  bs.forEach(function (b) { b.addEventListener('click', function () { bs.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); show(b.dataset.f); }); });
  show('');
})();
