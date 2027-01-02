/* Motion for the whole site. The look is in Assets/css/motion.css
   To make a new kind of card come in as you scroll, add its class to ITEMS. */
(function () {
  'use strict';
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var all = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  /* Titles are wiped in from the left */
  var TITLES = 'main h2, section h2, .section-block h2, .library-container h2, .school-category-section>h2, .mock-main-container h2, .oae-footer .footer-connect h3';
  /* Cards, rows and pictures rise into place */
  var ITEMS = [
    '.subs>li', '.lr-ready>li', '.lr-soon>li', '.steps ol>li', '.pick>li', '.hub>li', '.next li', '.dates>li', '.sec .t', '.facts>div', '.news',                                  /* JAMB, syllabus, admission */
    '.ex-subs>li', '.ex-rows>li', '.ex-why>li', '.topics-grid>*', '.topic-card', '.difficulty-card', '.spec-card', '.subject-card', '.instruction-item', /* exam pages */
    '.exam-card', '.dept-card', '.features-section [class*="card"]', '.testimonials-section [class*="card"]', '.faq-section [class*="item"]',
    '.fact-card', '.section-block', '.requirements-list>li', '.cutoff-row', '.details-grid>.detail-item', '.stats-bar>.stat', '.school-card',         /* schools */
    '.step-card', '.score-card', '.decision-card', '.change-block', '.mistake-card', '.oae-next-card',
    '.level-card', '.department-card', '.benefit-card', '.book-card', '.overview-box',                                                            /* notes lists */
    '.rule', '.wk', '.try', '.toc', '.w section>table', '.w section>svg', '.w section>figure', '.w .ex', '.tp>li', '.level ul>li',                     /* notes */
    '.note-hook', '.note-definition', '.note-example', '.note-trap', '.note-summary',
    '.feature-highlight', '.offering-card', '.audience-card', '.mission-statement', '.decorative-quote', '#contact-form', '.community-section',       /* about, contact */
    '.socials-bar>a', '.mission-container', '.footer-grid>.footer-col'
  ].join(',');
  /* Parts that must never be hidden: menus, exams in progress and pages that do this themselves */
  var SKIP = 'nav, header.bar, .oae-bar, [role="dialog"], .modal-overlay, .mobile-menu, .xm, .reveal, #quizForm, .prep-card, .road, #readerView, #read, .school-item';

  var ease = 'cubic-bezier(.2,.8,.3,1)';
  function play(x, n) {
    x.classList.remove('mo-wait'); x.classList.add('mo-go');
    if (still || !x.animate) return;
    var t = { duration: 620, delay: Math.min(n, 7) * 70, easing: ease, fill: 'backwards' };
    if (/^H[1-6]$/.test(x.tagName)) { t.duration = 800; x.animate([{ clipPath: 'inset(-10% 100% -20% 0)' }, { clipPath: 'inset(-10% -5% -20% 0)' }], t); }
    else x.animate([{ opacity: 0, translate: '0 30px' }, { opacity: 1, translate: '0 0' }], t);
  }

  var list = all(TITLES + ',' + ITEMS).filter(function (x) { return !x.closest(SKIP); });
  /* A card inside a card moves with it, so only the outer one plays. The school guide blocks are long, so there the inside plays. */
  list = list.filter(function (x) { if (x.matches('.section-block')) return false; var p = x.parentElement && x.parentElement.closest(ITEMS); return !p || p.matches('.section-block') || p.matches('.steps ol>li'); });

  if (!('IntersectionObserver' in window) || still) list.forEach(function (x) { x.classList.add('mo-go'); });
  else {
    var H = innerHeight, painted = performance.getEntriesByName && performance.getEntriesByName('first-paint').length;
    var wait = new Map();
    var eye = new IntersectionObserver(function (got) {
      var n = 0;
      got.forEach(function (g) { if (!g.isIntersecting || !wait.has(g.target)) return; wait.delete(g.target); eye.unobserve(g.target); play(g.target, n++); });
    }, { rootMargin: '0px 0px -5% 0px' });
    var k = 0, boxes = list.map(function (x) { return x.getBoundingClientRect(); });
    list.forEach(function (x, i) {
      var b = boxes[i];
      if (b.height && b.top > H * .95) { x.classList.add('mo-wait'); wait.set(x, 1); eye.observe(x); }
      else if (b.height && b.bottom > 0 && !painted) play(x, k++);
      else x.classList.add('mo-go');
    });
    var rest = function () { wait.forEach(function (_, x) { play(x, 0); }); wait.clear(); };
    addEventListener('scroll', function () { if (wait.size && innerHeight + scrollY >= document.documentElement.scrollHeight - 6) rest(); }, { passive: true });
    addEventListener('beforeprint', rest);
  }

  /* Numbers count up to what is written on the page, and always finish on exactly that */
  if (!still && 'IntersectionObserver' in window) {
    var num = new IntersectionObserver(function (got) { got.forEach(function (g) {
      if (!g.isIntersecting) return; var x = g.target, full = x.textContent, m = full.trim().match(/^(\d[\d,]*)(\D*)$/); num.unobserve(x); if (!m) return;
      var end = +m[1].replace(/,/g, ''), comma = m[1].indexOf(',') > -1, t0 = 0; if (end < 10) return;
      x.style.fontVariantNumeric = 'tabular-nums';
      requestAnimationFrame(function f(t) { t0 = t0 || t; var p = Math.min(1, (t - t0) / 1300), v = Math.round(end * (1 - Math.pow(1 - p, 4))); x.textContent = p < 1 ? (comma ? v.toLocaleString('en') : v) + m[2] : full; if (p < 1) requestAnimationFrame(f); });
    }); }, { threshold: .4 });
    all('.facts b, .stats-bar .stat-number, .hero-stats .stat-number').forEach(function (x) { if (!x.children.length) num.observe(x); });
  }

  /* A gold line at the top shows how far you have read on long pages */
  if (document.querySelector('details.toc, .school-content, .legal-content, .study-note-container') && document.documentElement.scrollHeight > innerHeight * 3) {
    var line = document.createElement('div'), busy = 0; line.className = 'mo-read'; line.setAttribute('aria-hidden', 'true'); document.body.appendChild(line);
    var draw = function () { busy = 0; var d = document.documentElement; line.style.scale = Math.min(1, scrollY / (d.scrollHeight - innerHeight)) + ' 1'; };
    addEventListener('scroll', function () { if (!busy) busy = requestAnimationFrame(draw); }, { passive: true }); draw();
  }

  /* A link to another part of the page takes you to the start of that part, and marks its title so you know where you landed */
  function mark(id) {
    var x = id && document.getElementById(id); if (!x || !x.offsetHeight || x.closest(SKIP)) return;
    var h = /^H[1-6]$/.test(x.tagName) ? x : x.querySelector('h2, h3, h4'); if (!h) return;
    var bar = document.querySelector('.oae-bar, nav, header.bar'), pos = bar && getComputedStyle(bar).position;
    if ((pos === 'fixed' || pos === 'sticky') && !parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)) x.style.scrollMarginTop = bar.offsetHeight + 16 + 'px';
    var go = function () { h.classList.remove('mo-here'); void h.offsetWidth; h.classList.add('mo-here'); setTimeout(function () { h.classList.remove('mo-here'); }, 2000); };
    if (!still) setTimeout(go, 450);
  }
  document.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[href^="#"]'); if (a && a.hash.length > 1 && !a.classList.contains('skip')) mark(decodeURIComponent(a.hash.slice(1))); }, true);
  if (location.hash.length > 1) mark(decodeURIComponent(location.hash.slice(1)));
})();
