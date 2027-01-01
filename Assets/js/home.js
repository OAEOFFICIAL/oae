/* Homepage and JAMB page */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); };

  /* The question in the hero */
  var data = $('qdata');
  if (data) {
    var Q = JSON.parse(data.textContent), at = 0, right = 0, box = document.querySelector('.try'), list = $('qo'), btns = [].slice.call(list.querySelectorAll('button'));
    var show = function () {
      var q = Q[at];
      $('qs').textContent = q[0]; $('qn').textContent = 'Question ' + (at + 1) + ' of ' + Q.length; $('qt').textContent = q[2]; $('qe').textContent = 'Pick an answer.';
      btns.forEach(function (b, i) { b.className = ''; b.disabled = false; b.querySelector('span').textContent = q[3][i]; });
      $('qnext').hidden = $('qmore').hidden = true;
      box.classList.remove('swap'); void box.offsetWidth; box.classList.add('swap');
    };
    btns.forEach(function (b, i) {
      b.addEventListener('click', function () {
        var q = Q[at], ok = i === q[4], last = at === Q.length - 1;
        btns.forEach(function (x) { x.disabled = true; }); btns[q[4]].className = 'ok'; if (ok) right++; else b.className = 'no';
        $('qe').textContent = (ok ? 'Correct. ' : 'Not this one. The answer is ' + 'ABCD'[q[4]] + '. ') + q[5] + (last ? ' You got ' + right + ' out of ' + Q.length + '.' : '');
        $('qnext').hidden = last; $('qmore').hidden = !last;
      });
    });
    $('qnext').addEventListener('click', function () { at++; show(); btns[0].focus({ preventScroll: true }); });
  }

  /* School search */
  var sq = $('sq');
  if (sq) {
    var schools, asked, plain = function (s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
    var load = function () { return asked || (asked = fetch('/Assets/data/school-list.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { schools = d; }).catch(function () { asked = null; $('sr').textContent = 'The school list could not load. Check your internet and try again.'; })); };
    var find = function () {
      var v = plain(sq.value.trim()), sl = $('sl'); sl.textContent = '';
      if (v.length < 2) { $('sr').textContent = ''; return; }
      if (!schools) return;
      var words = v.split(/\s+/), hits = schools.filter(function (s) { var t = plain(s[1] + ' ' + s[2] + ' ' + s[0]); return words.every(function (w) { return t.indexOf(w) > -1; }); });
      hits.sort(function (a, b) { var k = function (s) { return plain(s[2]) === v || s[0] === v ? 0 : plain(s[2]).indexOf(v) === 0 ? 1 : 2; }; return k(a) - k(b); });
      $('sr').textContent = hits.length ? hits.length > 6 ? 'Showing 6 of ' + hits.length + '. Keep typing to narrow it down.' : '' : 'No school by that name. Try another word or its short name.';
      hits.slice(0, 6).forEach(function (s) { var li = document.createElement('li'), a = document.createElement('a'); a.href = '/admission/schools/' + s[0] + '.html'; a.textContent = s[1]; li.appendChild(a); sl.appendChild(li); });
    };
    sq.addEventListener('focus', load); sq.addEventListener('input', function () { load().then(find); });
  }

  /* The steps draw themselves when they come into view */
  var c = $('climb');
  if (c) { if ('IntersectionObserver' in window) { var o = new IntersectionObserver(function (x) { if (x[0].isIntersecting) { c.classList.add('in'); o.disconnect(); } }, { threshold: .35 }); o.observe(c); } else c.classList.add('in'); }

  /* How many questions each subject has today */
  var banks = [].slice.call(document.querySelectorAll('[data-bank]'));
  if (banks.length) fetch('/quizzes/bank/index.json').then(function (r) { return r.json(); }).then(function (d) { banks.forEach(function (b) { var s = d.subjects[b.dataset.bank]; if (s) b.textContent = s.count + ' questions with corrections'; }); }).catch(function () {});

  if ('serviceWorker' in navigator && location.pathname === '/') addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
})();
