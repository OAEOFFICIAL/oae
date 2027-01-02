/* Schools directory page: live search, filters, saved schools and the movement of the cards.
   The top section, titles and numbers move with motion.js. */
(function () {
  'use strict';
  var FIRST = 12;                       // schools shown in a section before "Show all"
  var SAVE_KEY = 'oae-saved-schools';
  var $ = function (id) { return document.getElementById(id); };
  var search = $('schoolSearch'), stateBox = $('stateFilter'), savedBtn = $('savedBtn');
  var list = $('schoolsList'), toolbar = $('schoolsToolbar'), count = $('resultCount');
  var clearBtn = $('clearFilters'), none = $('noResults');
  var chips = [].slice.call(document.querySelectorAll('.category-filter-btn'));
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  var moves = function () { return !calm.matches && 'animate' in Element.prototype; };
  var plain = function (t) { return t.toLowerCase().replace(/[’']/g, "'"); };

  /* Saved schools stay on this phone or computer only. */
  var saved = {};
  try { (JSON.parse(localStorage.getItem(SAVE_KEY)) || []).forEach(function (k) { saved[k] = 1; }); } catch (e) { saved = {}; }
  function keepSaved() { try { localStorage.setItem(SAVE_KEY, JSON.stringify(Object.keys(saved))); } catch (e) { /* storage is off */ } }

  /* Read the cards already in the page. */
  var cards = [];
  var sections = [].slice.call(document.querySelectorAll('.school-category-section')).map(function (el) {
    var sec = { el: el, type: el.dataset.category, open: false, cards: [] };
    [].slice.call(el.querySelectorAll('.school-card')).forEach(function (a) {
      var abbr = a.querySelector('.school-abbr'), name = a.querySelector('.school-name');
      var box = document.createElement('div');
      box.className = 'school-item';
      a.parentNode.insertBefore(box, a);
      box.appendChild(a);
      var c = { box: box, abbr: abbr, name: name, abbrText: abbr.textContent, nameText: name.textContent, id: a.dataset.id, state: a.dataset.state || '', group: !!a.dataset.group, sec: sec, marked: false };
      c.hay = plain(c.abbrText + ' ' + c.nameText + ' ' + c.state);
      if (!c.group) {
        var b = c.btn = document.createElement('button');
        b.type = 'button';
        b.className = 'save-school';
        b.innerHTML = '<i class="far fa-bookmark" aria-hidden="true"></i>';
        b.addEventListener('click', function () { toggleSave(c); });
        box.appendChild(b);
      }
      sec.cards.push(c);
      cards.push(c);
    });
    var more = sec.more = document.createElement('button');
    more.type = 'button';
    more.className = 'show-all';
    more.addEventListener('click', function () {
      sec.open = !sec.open;
      update();
      if (!sec.open) scrollTo(sec.el);
    });
    el.appendChild(more);
    return sec;
  });

  var view = { q: '', type: 'all', state: '', saved: false };

  function paintSaved() {
    cards.forEach(function (c) {
      if (!c.btn) return;
      var on = !!saved[c.id];
      c.btn.setAttribute('aria-pressed', on);
      c.btn.setAttribute('aria-label', (on ? 'Remove ' : 'Save ') + c.nameText);
      c.btn.title = on ? 'Remove from My schools' : 'Save to My schools';
      c.btn.firstChild.className = (on ? 'fas' : 'far') + ' fa-bookmark';
    });
    $('savedCount').textContent = Object.keys(saved).length;
  }
  function pop(el, cls) { el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls); }
  function toggleSave(c) {
    if (saved[c.id]) delete saved[c.id]; else { saved[c.id] = 1; pop(c.btn, 'pop'); }
    keepSaved();
    paintSaved();
    pop(savedBtn, 'bump');
    if (view.saved) { update(); savedBtn.focus({ preventScroll: true }); }
  }

  /* Highlight the letters that match the search. */
  function mark(el, text, words) {
    el.textContent = '';
    var low = plain(text), i = 0;
    while (i < text.length) {
      var at = -1, len = 0;
      words.forEach(function (w) {
        var p = low.indexOf(w, i);
        if (p > -1 && (at < 0 || p < at || (p === at && w.length > len))) { at = p; len = w.length; }
      });
      if (at < 0) break;
      el.appendChild(document.createTextNode(text.slice(i, at)));
      var m = document.createElement('mark');
      m.textContent = text.slice(at, at + len);
      el.appendChild(m);
      i = at + len;
    }
    el.appendChild(document.createTextNode(text.slice(i)));
  }

  var onScreen = function (r) { return r.width && r.bottom > 0 && r.top < window.innerHeight; };

  function draw() {
    var words = plain(view.q).split(/\s+/).filter(Boolean);
    var filtering = !!(words.length || view.state || view.saved);
    var found = {}, pages = 0;
    sections.forEach(function (sec) {
      var hits = 0, typeOk = view.type === 'all' || view.type === sec.type;
      sec.cards.forEach(function (c) {
        var ok = typeOk && (!view.state || c.state === view.state) && (!view.saved || (c.id && saved[c.id])) &&
          words.every(function (w) { return c.hay.indexOf(w) > -1; });
        if (ok) { hits++; if (c.group) pages++; else found[c.id] = 1; }
        c.box.hidden = !ok || (!filtering && !sec.open && hits > FIRST);
        if (ok && words.length) { mark(c.abbr, c.abbrText, words); mark(c.name, c.nameText, words); c.marked = true; }
        else if (c.marked) { c.abbr.textContent = c.abbrText; c.name.textContent = c.nameText; c.marked = false; }
      });
      sec.el.hidden = !hits;
      sec.more.hidden = filtering || hits <= FIRST;
      sec.more.setAttribute('aria-expanded', sec.open);
      sec.more.innerHTML = (sec.open ? 'Show fewer' : 'Show all ' + hits) + ' <i class="fas fa-chevron-down" aria-hidden="true"></i>';
    });

    var n = Object.keys(found).length, any = n + pages > 0;
    var changed = filtering || view.type !== 'all';
    count.textContent = n ? n + (n === 1 ? ' school' : ' schools') + (changed ? ' found' : ' listed') : pages ? pages + (pages === 1 ? ' guide page' : ' guide pages') + ' found' : 'No school found';
    clearBtn.hidden = !changed || !any;
    none.hidden = any;
    if (!any) {
      var emptySaved = view.saved && !Object.keys(saved).length;
      none.querySelector('h2').textContent = emptySaved ? 'You have not saved any school yet' : view.q.trim() ? 'No school matches "' + view.q.trim() + '"' : 'No school matches these filters';
      none.querySelector('p').textContent = emptySaved ? 'Tap the bookmark on any school and it will be kept here for you, on this device.' : 'Check the spelling, try the short name, or choose another state or school type.';
      $('noResultsClear').textContent = emptySaved ? 'See all schools' : 'Clear search';
    }
    chips.forEach(function (b) {
      var on = b.dataset.type === view.type;
      b.classList.toggle('active', on);
      b.setAttribute('aria-pressed', on);
    });
    savedBtn.setAttribute('aria-pressed', view.saved);
  }

  /* Cards on the screen slide to their new place; new ones fade in. */
  function update() {
    if (!moves()) { draw(); remember(); return; }
    var before = cards.map(function (c) { return c.box.hidden ? null : c.box.getBoundingClientRect(); });
    draw();
    var after = cards.map(function (c) { return c.box.hidden ? null : c.box.getBoundingClientRect(); });
    cards.forEach(function (c, i) {
      var b = after[i], a = before[i];
      if (!b || !onScreen(b)) return;
      if (a && onScreen(a)) {
        var x = a.left - b.left, y = a.top - b.top;
        if (x || y) c.box.animate([{ transform: 'translate(' + x + 'px,' + y + 'px)' }, { transform: 'none' }], { duration: 320, easing: 'cubic-bezier(.2,.7,.2,1)' });
      } else if (!a || !onScreen(a)) {
        c.box.animate([{ opacity: 0, transform: 'scale(.94)' }, { opacity: 1, transform: 'none' }], { duration: 260, easing: 'ease-out' });
      }
      c.seen = true;
    });
    remember();
  }

  /* Keep the filters in the address, so Back returns to the same list. */
  function remember() {
    var p = new URLSearchParams();
    if (view.q.trim()) p.set('q', view.q.trim());
    if (view.type !== 'all') p.set('type', view.type);
    if (view.state) p.set('state', view.state);
    if (view.saved) p.set('saved', '1');
    var s = p.toString();
    try { history.replaceState(history.state, '', location.pathname + (s ? '?' + s : '')); } catch (e) { /* too many changes at once */ }
  }

  function scrollTo(el) {
    var top = el.getBoundingClientRect().top + window.pageYOffset - 70 - toolbar.offsetHeight + 1;
    if (top < window.pageYOffset) window.scrollTo({ top: top, behavior: 'auto' });
  }
  function change() { scrollTo(list); update(); }
  function clearAll() {
    view = { q: '', type: 'all', state: '', saved: false };
    search.value = ''; stateBox.value = '';
    change();
  }

  var wait;
  search.addEventListener('input', function () {
    clearTimeout(wait);
    wait = setTimeout(function () { view.q = search.value; change(); }, 90);
  });
  search.addEventListener('keydown', function (e) { if (e.key === 'Enter') search.blur(); });
  stateBox.addEventListener('change', function () { view.state = stateBox.value; change(); });
  savedBtn.addEventListener('click', function () { view.saved = !view.saved; change(); });
  chips.forEach(function (b) {
    b.addEventListener('click', function () {
      view.type = b.dataset.type;
      var nav = b.parentNode;
      nav.scrollTo({ left: b.offsetLeft - nav.offsetLeft - (nav.clientWidth - b.offsetWidth) / 2, behavior: moves() ? 'smooth' : 'auto' });
      change();
    });
  });
  clearBtn.addEventListener('click', function () { clearAll(); search.focus({ preventScroll: true }); });
  $('noResultsClear').addEventListener('click', function () { clearAll(); search.focus({ preventScroll: true }); });

  /* Start with whatever the address asks for. */
  var from = new URLSearchParams(location.search);
  view.q = search.value = from.get('q') || '';
  if (chips.some(function (b) { return b.dataset.type === from.get('type'); })) view.type = from.get('type');
  stateBox.value = from.get('state') || '';
  if (stateBox.selectedIndex < 0) stateBox.value = '';
  view.state = stateBox.value;
  view.saved = from.get('saved') === '1';
  paintSaved();
  draw();

  window.addEventListener('scroll', function () {
    toolbar.classList.toggle('stuck', toolbar.getBoundingClientRect().top <= 71);
  }, { passive: true });

  /* Cards fade in the first time they are reached. */
  if ('IntersectionObserver' in window && moves()) {
    var io = new IntersectionObserver(function (items) {
      var i = 0;
      items.forEach(function (it) {
        if (!it.isIntersecting) return;
        io.unobserve(it.target);
        var c = it.target._card;
        if (c.seen || !moves()) return;
        c.seen = true;
        it.target.animate([{ opacity: 0, transform: 'translateY(22px)' }, { opacity: 1, transform: 'none' }], { duration: 420, delay: Math.min(i++, 8) * 35, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' });
      });
    });
    cards.forEach(function (c) { c.box._card = c; io.observe(c.box); });
  }
})();
