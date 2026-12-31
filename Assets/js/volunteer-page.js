(function () {
  'use strict';
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches, $ = function (i) { return document.getElementById(i); }, NS = 'http://www.w3.org/2000/svg';
  var clamp = function (v) { return Math.max(0, Math.min(1, v)); }, ease = function (t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };

  /* Pencil line: a tangle that straightens into the underline below "Now it's your turn." */
  var hero = $('hero'), path = $('linePath'), N = 420, done = false;
  function points(p, drawn) {
    var h = hero.getBoundingClientRect(), t = $('turn'), r = t.getBoundingClientRect(), W = h.width, H = h.height;
    var x0 = t.offsetLeft + t.offsetParent.offsetLeft, x1 = x0 + t.offsetWidth, y = r.top - h.top + t.offsetHeight + 7;
    if (!done) y -= new DOMMatrix(getComputedStyle(t).transform).m42 || 0;
    var R = Math.min(W * .36, 430), V = Math.min(H * .33, 230), out = [];
    for (var i = 0; i <= N * drawn; i++) {
      var s = i / N, a = s * Math.PI * 2, e = ease(clamp(p * 1.55 - s * .55));
// Round loops that change size and drift, like a pencil going round and round
      var g = a * 8.5, big = .62 + .3 * Math.sin(a * 1.9 + .6) + .1 * Math.sin(a * 5.3);
      var kx = W / 2 + R * (Math.cos(g) * big * .78 + .34 * Math.sin(a * 1.35 + 4.4));
      var ky = H / 2 + V * (Math.sin(g + .5 * Math.sin(a * 2.2)) * big + .26 * Math.cos(a * 2.6));
      var lx = x0 + (x1 - x0) * s, ly = y + Math.sin(s * 9) * 2.4 - s * 5; // A slight hand wobble
      out.push((kx + (lx - kx) * e).toFixed(1) + ' ' + (ky + (ly - ky) * e).toFixed(1));
    }
    return out.length > 1 ? 'M' + out.join('L') : '';
  }
  function finish() { done = true; path.setAttribute('d', points(1, 1)); }
  function play() {
    var t0 = performance.now(), D = 1000, U = 1350;
    (function f(now) {
      var t = now - t0, p = clamp((t - D - 80) / U);
      path.setAttribute('d', points(p, ease(clamp(t / D))));
      if (t > D + 380) hero.classList.add('ready');
      if (p < 1) requestAnimationFrame(f); else setTimeout(finish, 350);
    })(t0);
  }
  var fonts = document.fonts && document.fonts.ready ? Promise.race([document.fonts.ready, new Promise(function (k) { setTimeout(k, 900); })]) : Promise.resolve();
  fonts.then(function () { if (still) { hero.classList.add('ready'); finish(); } else play(); });
  addEventListener('resize', function () { if (done) finish(); steps(); });

  /* Pencil ticks beside the reasons */
  [].forEach.call(document.querySelectorAll('.reasons>div:not(.first)'), function (d) {
    var s = document.createElementNS(NS, 'svg'), p = document.createElementNS(NS, 'path');
    s.setAttribute('class', 'tick'); s.setAttribute('viewBox', '0 0 26 22'); s.setAttribute('aria-hidden', 'true');
    p.setAttribute('d', 'M3 12c3 2 5 4 7 7C13 12 18 6 23 3'); p.setAttribute('pathLength', '1'); p.style.strokeDasharray = 1; s.appendChild(p); d.appendChild(s);
    if (still || !window.IntersectionObserver) return;
    p.style.strokeDashoffset = 1.05; p.style.transition = 'stroke-dashoffset .5s ease .1s';
    new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { p.style.strokeDashoffset = 0; o.disconnect(); } }, { rootMargin: '0px 0px -14% 0px' }).observe(d);
  });

  /* Teams. In each drawing, the paths after the bar are drawn in gold. */
  var T = [
    ['academic', 'Academic', 'Teach, set questions, or learn how to explain things with confidence.', 'M75 32C60 22 38 20 18 24V92C38 88 60 90 75 100M75 32C90 22 112 20 132 24V92C112 88 90 90 75 100M75 32V100M32 42C42 41 52 43 61 47M32 58C42 57 52 59 61 63|M90 62L98 71L117 46'],
    ['community', 'Community and Engagement', 'Talk to students, share opportunities and reach out to schools, tutorial centres and sponsors, or learn how to do it.', 'M22 22H92Q100 22 100 30V62Q100 70 92 70H50L32 86V70H22Q14 70 14 62V30Q14 22 22 22ZM112 46H128Q136 46 136 54V84Q136 92 128 92H120V106L104 92H74Q66 92 66 84|M32 40H82M32 54H64'],
    ['press', 'Press', 'Share school, JAMB, WAEC and NECO news, or learn how to find, check and write it.', 'M18 20H112V100H28Q18 100 18 90ZM112 42H132V90Q132 100 122 100Q112 100 112 90M32 62H60V86H32ZM72 62H98M72 74H98M72 86H90|M32 36H98M32 48H76'],
    ['media', 'Digital Media', 'Run our social media pages, or learn how to create content people enjoy.', 'M50 10H100Q108 10 108 18V102Q108 110 100 110H50Q42 110 42 102V18Q42 10 50 10ZM68 20H82M54 84H84M54 94H72|M66 40L90 54L66 68Z'],
    ['creative', 'Creative', 'Design flyers and edit videos, or learn from the beginning.', 'M16 26H98V98H16ZM16 84L42 58L62 78L74 68L98 90M74 46A7 7 0 1 1 73.9 46|M134 16L108 64L104 80L116 69L142 21Z'],
    ['technology', 'Technology', 'Help run our website, or learn how websites are built.', 'M32 22H118Q124 22 124 28V80H26V28Q26 22 32 22ZM12 80H138L132 94Q130 98 126 98H24Q20 98 18 94Z|M58 40L46 51L58 62M92 40L104 51L92 62M81 36L69 66']
  ];
  function paths(d, c) { return d.split(/(?=M)/).map(function (x) { return '<path' + c + ' pathLength="1" d="' + x + '"/>'; }).join(''); }
  $('teamList').innerHTML = T.map(function (t, i) {
    var a = t[3].split('|');
    return '<div class="team' + (i ? '' : ' open') + '"><h3><button type="button" aria-expanded="' + !i + '" aria-controls="t' + i + '">' + t[1] + '<i aria-hidden="true"></i></button></h3><div class="fold" id="t' + i + '"><div><div class="inner"><svg class="art" viewBox="0 0 150 120" aria-hidden="true">' + paths(a[0], '') + paths(a[1], ' class="au"') + '</svg><p>' + t[2] + '</p><a href="/volunteer/apply/?team=' + t[0] + '">Choose this team</a></div></div></div></div>';
  }).join('');
  $('teamList').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; var me = b.closest('.team'), was = me.classList.contains('open');
    [].forEach.call(this.children, function (x) { x.classList.remove('open'); x.querySelector('button').setAttribute('aria-expanded', 'false'); });
    if (!was) { me.classList.add('open'); b.setAttribute('aria-expanded', 'true'); }
  });

  /* Pencil line that follows the steps as you scroll */
  var box = $('steps'), ps = box.querySelectorAll('path'), li = box.querySelectorAll('li'), len = 0;
  function steps() {
    var a = li[0].offsetTop + 20, b = li[li.length - 1].offsetTop + 20, d = 'M30 ' + a;
    for (var y = a; y <= b; y += 6) d += 'L' + (30 + Math.sin((y - a) / 23) * 5).toFixed(1) + ' ' + y;
    ps[0].setAttribute('d', d); ps[1].setAttribute('d', d); len = ps[1].getTotalLength(); ps[1].style.strokeDasharray = len; scroll();
  }
  function scroll() {
    var r = box.getBoundingClientRect(), p = still ? 1 : clamp((innerHeight * .68 - r.top) / li[li.length - 1].offsetTop);
    ps[1].style.strokeDashoffset = len * (1 - p);
    [].forEach.call(li, function (x, i) { x.classList.toggle('on', p >= i / (li.length - 1) - .02 && (p > 0 || still)); });
  }
  steps(); addEventListener('scroll', scroll, { passive: true }); addEventListener('load', steps);
})();
