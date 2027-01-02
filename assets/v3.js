/* v3 — dossier without roles: nav/rail active, sheen/leak, parallax, reveal, counters; three dogs walk while you scroll and rest when you stop. External file: prod CSP script-src 'self'. */
(function () {
  var ORDER = ['w1', 'w2', 'w3', 'w4', 'w5'];
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var root = document.documentElement;
  var sheets = ORDER.map(function (id) { return document.getElementById(id); });
  var railLinks = $$('.rail a'), navLinks = $$('.navlinks a');
  var pack = $('#pack'), ticking = false, lastY = window.scrollY, walkT = null;

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-city]');
    if (!t) return;
    $$('.city').forEach(function (c) { c.classList.remove('picked'); });
    t.classList.add('picked');
    var p = $('#pickTxt'); if (p) p.textContent = '下一站：' + t.dataset.city + ' ✓ Picked';
  });

  function update() {
    ticking = false;
    var y = window.scrollY, vh = window.innerHeight;
    var max = root.scrollHeight - vh;
    var p = max > 0 ? Math.min(1, Math.max(0, y / max)) : 0;
    if (!reduce) {
      root.style.setProperty('--sheen-x', (12 + p * 70) + '%');
      root.style.setProperty('--leak-x', (4 + p * 55) + '%');
    }
    var cur = null;
    sheets.forEach(function (s, i) {
      var r = s.getBoundingClientRect();
      if (r.top <= vh * 0.45 && r.bottom > vh * 0.45) cur = i;
      if (!reduce) s.style.setProperty('--par', Math.max(-1, Math.min(1, (r.top + r.height / 2 - vh / 2) / vh)).toFixed(3));
    });
    railLinks.forEach(function (a, i) { a.classList.toggle('on', cur === i); });
    navLinks.forEach(function (a, i) { a.classList.toggle('on', cur === i); });
    if (pack && !reduce) {
      var moving = Math.abs(y - lastY) > 0.5; lastY = y;
      if (moving) {
        pack.classList.add('is-walking'); pack.classList.remove('is-resting');
        clearTimeout(walkT);
        walkT = setTimeout(function () { pack.classList.remove('is-walking'); pack.classList.add('is-resting'); }, 300);
      }
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  window.addEventListener('load', onScroll);

  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('in');
      Array.prototype.forEach.call(e.target.querySelectorAll('.num'), function (n) {
        var end = +n.dataset.n; if (reduce) { n.textContent = end; return; }
        var t0 = performance.now();
        (function tick(t) { var k = Math.min(1, (t - t0) / 900); n.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); })(t0);
      });
      io.unobserve(e.target);
    });
  }, { threshold: 0.15 });
  $$('.rv').forEach(function (el) { io.observe(el); });
  if (reduce) $$('.rv').forEach(function (el) { el.classList.add('in'); });

  if (pack) pack.classList.add('is-resting');
  update();
})();
