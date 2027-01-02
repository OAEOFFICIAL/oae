// Legal pages: closes the list after a tap on phones, and shows where you are in the list on computers.
(function () {
  'use strict';
  var box = document.getElementById('toc'), wide = matchMedia('(min-width: 900px)');
  wide.addEventListener('change', function () { box.open = wide.matches; });
  box.addEventListener('click', function (e) { if (!wide.matches && e.target.closest('a')) box.open = false; });
  if (!('IntersectionObserver' in window)) return;
  var links = {}; [].forEach.call(box.querySelectorAll('a'), function (a) { links[a.hash.slice(1)] = a; });
  var seen = new IntersectionObserver(function (list) {
    list.forEach(function (x) {
      if (!x.isIntersecting) return;
      Object.keys(links).forEach(function (k) { links[k].removeAttribute('aria-current'); });
      links[x.target.id].setAttribute('aria-current', 'true');
      var nav = box.parentNode, a = links[x.target.id]; if (wide.matches) nav.scrollTop = a.offsetTop - nav.clientHeight / 2; // Keeps the current section in view
    });
  }, { rootMargin: '-90px 0px -75% 0px' });
  [].forEach.call(document.querySelectorAll('article section'), function (s) { seen.observe(s); });
})();
