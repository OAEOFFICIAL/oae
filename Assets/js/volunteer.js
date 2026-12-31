(function () {
  'use strict';
  // Google Apps Script web app link. If the link changes, update it here.
  var ENDPOINT = window.OAE_VOLUNTEER_ENDPOINT || 'https://script.google.com/macros/s/AKfycbz277uV3pvbKlsj5Y0UQ7QusOqxQ2h7hF0e4qA-gFOZccyO9It56SP7Mq9aU6AsXqKG/exec';

  var TEAMS = {
    academic: ['Academic Team', 'For you if you enjoy teaching or solving questions, or you want to learn how to teach and explain things with confidence.', [
      { n: 'subjects', q: 'Which subjects can you help with?', many: true, o: ['English', 'Mathematics', 'Biology', 'Chemistry', 'Physics', 'Economics', 'Government', 'Literature', 'CRS', 'IRS', 'Commerce', 'Accounting', 'Geography'] },
      { n: 'focus', q: 'What would you like to do most?', o: ['Teach', 'Set questions', 'Check answers'] }]],
    community: ['Community and Engagement Team', 'For you if you like talking to people, sharing opportunities, or reaching out to schools, tutorial centres and sponsors, or you want to learn how to manage and grow a community.', [
      { n: 'focus', q: 'Who would you like to work with?', o: ['Students in my school', 'JAMB students', 'Freshers'] }]],
    press: ['Press Team', 'For you if you follow school, JAMB, WAEC and NECO news, or you want to learn how to find, check and write news.', [
      { n: 'subjects', q: 'Which news can you cover?', many: true, o: ['My school', 'JAMB', 'WAEC', 'NECO'] }]],
    media: ['Digital Media Team', 'For you if you enjoy TikTok, Instagram, Facebook or X, or you want to learn how to create content and grow a page.', [
      { n: 'subjects', q: 'Which apps do you want to work with?', many: true, o: ['TikTok', 'Instagram', 'Facebook', 'X', 'YouTube'] },
      { n: 'link', q: 'Link to a page you manage (optional)', text: true }]],
    creative: ['Creative Team', 'For you if you can design or edit videos, or you want to learn how to do it from the beginning.', [
      { n: 'focus', q: 'What interests you?', o: ['Graphics', 'Video', 'Both'] },
      { n: 'link', q: 'Link to your work (optional)', text: true }]],
    technology: ['Technology Team', 'For you if you can code or manage a website, or you want to learn how websites are built and managed.', [
      { n: 'focus', q: 'What interests you?', o: ['Coding', 'Uploading content', 'Testing the website'] },
      { n: 'link', q: 'GitHub or work link (optional)', text: true }]]
  };
  // Subjects shown first, based on the person's course.
  var SUGGEST = [
    [/statist|math|actuar|comput|engineer|physic/i, ['Mathematics', 'Physics']],
    [/medic|nurs|bio|pharm|physiol|anatom|agric|zoolog|botan/i, ['Biology', 'Chemistry']],
    [/chem/i, ['Chemistry']], [/english|linguist|mass comm|law|theatre/i, ['English', 'Literature', 'Government']],
    [/account|bank|financ|business|market|insur|econom/i, ['Economics', 'Accounting', 'Commerce', 'Mathematics']],
    [/politic|history|public admin|internat/i, ['Government']], [/christian/i, ['CRS']], [/islam/i, ['IRS']], [/geograph|urban/i, ['Geography']]
  ];

  var $ = function (id) { return document.getElementById(id); };
  var form = $('form'), step = 1, builtFor = '';
  var val = function (n) { var e = form.elements[n]; return e ? String(e.value || '').trim() : ''; };
  var many = function (n) { return [].slice.call(form.querySelectorAll('input[name="' + n + '"]:checked')).map(function (e) { return e.value; }); };
  function el(tag, attrs, text) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }

  Object.keys(TEAMS).forEach(function (id) {
    var l = el('label'), s = el('span');
    s.appendChild(el('b', {}, TEAMS[id][0])); s.appendChild(document.createTextNode(TEAMS[id][1]));
    l.appendChild(el('input', { type: 'radio', name: 'first', value: id })); l.appendChild(s); $('teams').appendChild(l);
  });
  function secondOptions() {
    var sel = form.elements.second, old = sel.value; sel.length = 1;
    Object.keys(TEAMS).forEach(function (id) { if (id !== val('first')) sel.appendChild(el('option', { value: id }, TEAMS[id][0])); });
    sel.value = old === val('first') ? '' : old;
  }
  // The team page can send people here with a team already chosen, like ?team=creative
  var asked = window.OAE_TEAM || new URLSearchParams(location.search).get('team');
  if (Object.prototype.hasOwnProperty.call(TEAMS, asked)) form.querySelector('[name=first][value=' + asked + ']').checked = true;
  secondOptions();

  // Suggestion lists for school and course. People can still type a name that is not listed.
  var ALIAS = { 'Lagos State University of Science and Technology': 'laspotech', 'Tai Solarin': 'tasued', 'Moshood Abiola': 'mapoly', 'Yaba College': 'yabatech', 'Computer Science': 'csc', 'Mass Communication': 'masscom' };
  var clean = function (s) { return s.toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, ' ').trim(); };
  function combo(name, file, preset) {
    var input = $(name), ul = $(name + 'List'), note = $(name + 'Note'), items = null, shown = [], at = -1;
    function load() {
      if (items) return Promise.resolve();
      return (preset ? Promise.resolve(preset) : fetch(file).then(function (r) { return r.json(); })).then(function (list) {
        items = list.map(function (n) { var x = ''; for (var k in ALIAS) if (n.indexOf(k) > -1) x += ' ' + ALIAS[k]; return { n: n, k: ' ' + clean(n) + x }; });
      });
    }
    function close() { ul.hidden = true; at = -1; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); }
    function pick(n) { input.value = n; note.hidden = true; input.classList.remove('bad'); $('error').hidden = true; close(); }
    function mark(i) {
      at = i; [].forEach.call(ul.children, function (li, x) { li.setAttribute('aria-selected', x === i); });
      if (i > -1) { input.setAttribute('aria-activedescendant', ul.children[i].id); ul.children[i].scrollIntoView({ block: 'nearest' }); }
    }
    function draw() {
      var q = clean(input.value), words = q.split(' ').filter(Boolean);
      shown = items.filter(function (i) { return words.every(function (w) { return i.k.indexOf(' ' + w) > -1; }); });
      // Short names in brackets first, then names that start with what was typed.
      var rank = function (i) {
        var short = i.n.match(/\(([A-Z-]{2,})\)/);
        return short && clean(short[1]) === q ? 0 : i.k.indexOf(' ' + q) === 0 ? 1 : /^University/.test(i.n) ? 2 : /University/.test(i.n) ? 3 : 4;
      };
      if (q) shown = shown.map(function (i, x) { return [rank(i), x, i]; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }).map(function (a) { return a[2]; });
      ul.textContent = '';
      shown.forEach(function (i, x) { ul.appendChild(el('li', { role: 'option', id: name + 'o' + x, 'aria-selected': 'false' }, i.n)); });
      ul.hidden = !shown.length; ul.scrollTop = 0; at = -1; input.setAttribute('aria-expanded', String(!!shown.length));
      note.hidden = !!shown.length || !q; note.textContent = 'Not in our list. That is fine, just type the full name.';
    }
    function open() { load().then(function () { if (document.activeElement === input) draw(); }).catch(function () {}); }
    input.addEventListener('focus', function () { open(); setTimeout(function () { input.parentNode.scrollIntoView({ block: 'start', behavior: 'smooth' }); }, 250); }); input.addEventListener('click', function () { if (ul.hidden) open(); }); input.addEventListener('input', open);
    input.addEventListener('blur', close);
    ul.addEventListener('mousedown', function (e) { e.preventDefault(); }); // Keeps the list open while tapping or scrolling
    ul.addEventListener('click', function (e) { var li = e.target.closest('li'); if (li) pick(li.textContent); });
    input.addEventListener('keydown', function (e) {
      if (ul.hidden) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark(Math.min(at + 1, shown.length - 1)); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); mark(Math.max(at - 1, 0)); }
      else if (e.key === 'Escape') close();
      else if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); pick(at > -1 ? shown[at].n : input.value); }
    });
    return load;
  }
  var loadSchools = combo('school', '/Assets/data/schools.json', window.OAE_SCHOOLS), loadCourses = combo('course', '/Assets/data/courses.json', window.OAE_COURSES);
  function buildTeam() {
    var id = val('first'), key = id + '|' + val('course') + '|' + val('status'); if (key === builtFor) return; builtFor = key;
    $('teamTitle').textContent = TEAMS[id][0]; var box = $('teamQs'); box.textContent = '';
    TEAMS[id][2].forEach(function (q) {
      if (q.text) { var f = el('label', { 'class': 'f' }, q.q); f.appendChild(el('input', { name: q.n, maxlength: 200, inputmode: 'url', placeholder: 'https://' })); box.appendChild(f); return; }
      var opts = q.o.slice(), noSchool = val('status') === 'olevel';
      if (noSchool) opts = opts.filter(function (o) { return !/my school/i.test(o); });
      if (id === 'academic' && q.many) {
        var top = []; SUGGEST.forEach(function (s) { if (s[0].test(val('course'))) top = top.concat(s[1]); });
        opts = top.concat(opts).filter(function (o, i, a) { return a.indexOf(o) === i; });
      }
      var fs = el('fieldset', { 'data-name': q.n }), p = el('div', { 'class': 'pills' });
      fs.appendChild(el('legend', {}, q.q + (q.many ? ' Choose all that fit.' : '')));
      opts.forEach(function (o) { var l = el('label'); l.appendChild(el('input', { type: q.many ? 'checkbox' : 'radio', name: q.n, value: o })); l.appendChild(el('span', {}, o)); p.appendChild(l); });
      fs.appendChild(p); box.appendChild(fs);
    });
  }

  form.addEventListener('change', function (e) {
    var n = e.target.name;
    if (n === 'adult') $('parentBox').hidden = val('adult') !== 'no';
    if (n === 'status') { var st = val('status'); $('schoolBox').hidden = st === 'olevel'; $('levelBox').hidden = st !== 'undergraduate'; if (st !== 'olevel') { loadSchools().catch(function () {}); loadCourses().catch(function () {}); } }
    if (n === 'first') secondOptions();
    e.target.classList.remove('bad'); $('error').hidden = true;
  });

  function check(s) {
    var bad = function (n, m) { return { n: n, m: m }; };
    if (s === 1) {
      if (val('name').length < 3) return bad('name', 'Please enter your full name.');
      if (!/^(\+?234|0)[789]\d{9}$/.test(val('whatsapp').replace(/[\s()-]/g, '')) && !/^\+\d{8,15}$/.test(val('whatsapp').replace(/[\s()-]/g, ''))) return bad('whatsapp', 'Please check your WhatsApp number. Example: 08012345678.');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val('email'))) return bad('email', 'Please check your email address.');
      if (!val('adult')) return bad('adult', 'Please tell us if you are 18 or above.');
      if (val('adult') === 'no' && !form.elements.parent.checked) return bad('parent', 'Please ask your parent or guardian first, then tick the box.');
    }
    if (s === 2) {
      if (!val('status')) return bad('status', 'Please choose where you are now.');
      if (val('status') !== 'olevel') {
        if (val('school').length < 2) return bad('school', 'Please enter your school.');
        if (val('course').length < 2) return bad('course', 'Please enter your course.');
        if (val('status') === 'undergraduate' && !val('level')) return bad('level', 'Please choose your level.');
      }
    }
    if (s === 3) {
      if (!val('first')) return bad('first', 'Please choose a team.');
      if (!val('second')) return bad('second', 'Please choose a second team.');
      if (!val('hours')) return bad('hours', 'Please choose your weekly hours.');
    }
    if (s === 4) {
      if (!val('skill')) return bad('skill', 'Please choose your level.');
      var qs = TEAMS[val('first')][2];
      for (var i = 0; i < qs.length; i++) if (!qs[i].text && !many(qs[i].n).length) return bad(qs[i].n, 'Please answer: ' + qs[i].q);
      if (!form.elements.agree.checked) return bad('agree', 'Please tick the box to agree before you submit.');
    }
    return null;
  }
  function fail(m, n) {
    $('error').textContent = m; $('error').hidden = false;
    var t = n && form.querySelector('[name="' + n + '"]'); if (t) { t.classList.add('bad'); t.focus(); }
  }
  function show(s) {
    step = s; if (s === 4) buildTeam();
    [].forEach.call(form.querySelectorAll('.step'), function (x) { x.hidden = +x.dataset.step !== s; });
    $('intro').hidden = s > 1; $('back').hidden = s === 1; $('error').hidden = true;
    $('stepText').textContent = 'Step ' + s + ' of 4'; $('bar').style.width = s * 25 + '%';
    $('next').textContent = s === 4 ? 'Submit application' : 'Continue';
    window.scrollTo(0, 0); form.querySelector('.step:not([hidden]) h2').focus({ preventScroll: true });
  }
  $('back').onclick = function () { show(step - 1); };

  // Shown after applying, because many people tick the box without reading the terms.
  function termsNote() {
    var b = el('div', { 'class': 'rules' });
    b.appendChild(el('strong', {}, 'Please read our volunteer terms'));
    b.appendChild(el('p', {}, 'You agreed to them when you applied. If you have not read them yet, please read them now so you know what we expect from you.'));
    b.appendChild(el('a', { 'class': 'btn', href: '/legal/terms-and-conditions/#volunteer', target: '_blank', rel: 'noopener' }, 'Read the volunteer terms'));
    return b;
  }
  function finish(r) {
    form.hidden = true; $('intro').hidden = true; var d = $('done'); d.textContent = ''; d.hidden = false;
    if (r.status === 'duplicate') {
      d.appendChild(el('h1', {}, 'You have already applied'));
      d.appendChild(el('p', {}, 'We already have an application with this email or WhatsApp number. We will contact you if you are selected.'));
      d.appendChild(termsNote());
    } else {
      d.appendChild(el('h1', {}, 'Thank you, ' + val('name').split(/\s+/)[0] + '!'));
      d.appendChild(el('p', { 'class': 'big' }, 'We have received your application to volunteer with OAE.'));
      d.appendChild(el('p', {}, 'We will read it carefully. If you are selected, we will send you a WhatsApp message or an email with your team and what to do next.'));
      d.appendChild(el('p', {}, 'Thank you for wanting to help other students.'));
      d.appendChild(termsNote());
      d.appendChild(el('a', { 'class': 'btn ghost', href: '/' }, 'Back to website'));
    }
    window.scrollTo(0, 0);
  }
  // Uses a normal button, not a form submit, because some in-app browsers block form submits.
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  form.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.tagName === 'INPUT') { e.preventDefault(); $('next').click(); } });
  $('next').addEventListener('click', function () {
    var p = check(step); if (p) return fail(p.m, p.n);
    if (step < 4) return show(step + 1);
    if (!ENDPOINT) return fail('Applications are not open yet. Please check back soon.');
    var ol = val('status') === 'olevel', data = {
      name: val('name'), whatsapp: val('whatsapp'), email: val('email'), adult: val('adult'), parent: form.elements.parent.checked ? 'yes' : '',
      status: val('status'), school: ol ? '' : val('school'), course: ol ? '' : val('course'), level: val('status') === 'undergraduate' ? val('level') : '',
      first: val('first'), second: val('second'), hours: val('hours'), skill: val('skill'), focus: many('focus')[0] || '', subjects: many('subjects').join(', '),
      link: val('link'), reason: val('reason'), agree: 'yes', website: val('website') };
    var b = $('next'); b.disabled = true; b.textContent = 'Sending...';
    fetch(ENDPOINT, { method: 'POST', body: JSON.stringify(data) }) // Plain text body, so Google accepts it from the browser.
      .then(function (r) { return r.json(); })
      .then(function (r) { if (!r.ok) throw new Error(r.error || ''); finish(r); })
      .catch(function () { fail('Your application was not sent. Check your network and try again. Your answers are still here.'); })
      .then(function () { b.disabled = false; if (!form.hidden) b.textContent = 'Submit application'; });
  });
})();
