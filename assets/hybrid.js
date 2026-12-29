/* Hybrid — Plan A role/HUD/stamp logic + Plan B sheen/floor/actor. External file: prod CSP is script-src 'self'. */
(function () {
  var ROLES = {
    engineer: { zh: '工程師', en: 'Engineer', route: ['w1', 'w5', 'w2', 'w3', 'w4'], greet: '工程師，由認證要塞開始：類型評定、R100 電池安全，再去霓虹都市睇工具點樣做出嚟。' },
    creator: { zh: '創作者', en: 'Creator', route: ['w4', 'w2', 'w3', 'w5', 'w1'], greet: '創作者，先入製作室睇兩個品牌四條頻道，再行牛奶盒同落更生活搵素材。' },
    explorer: { zh: '探險者', en: 'Explorer', route: ['w3', 'w5', 'w2', 'w4', 'w1'], greet: '探險者，由點心、牛奶妹同 MINI 行起，用旅行指南搵路，最後先返要塞。' },
    visitor: { zh: '訪客', en: 'Visitor', route: ['w1', 'w2', 'w3', 'w4', 'w5'], greet: '訪客，照頁序由頭行到尾，五個副本一次過；唔使急，每一頁都有嘢睇。' }
  };
  var NAMES = { w1: '01 要塞', w2: '02 牛奶盒', w3: '03 落更', w4: '04 製作室', w5: '05 霓虹' };
  var ORDER = ['w1', 'w2', 'w3', 'w4', 'w5'];
  var STORE = 'hybrid.role';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var root = document.documentElement;
  var sheets = ORDER.map(function (id) { return document.getElementById(id); });
  var railLinks = $$('.rail a'), hudBar = $('#hudBar'), hudPct = $('#hudPct'), hudNodes = $$('#hudNodes i');
  var navLinks = $$('.navlinks a'), actor = $('#actor'), actorImg = $('#actorImg');
  var role = null, active = null, ticking = false, pos = 0, lastY = window.scrollY;

  function setRole(key) {
    role = ROLES[key]; if (!role) return;
    document.body.classList.add('has-role');
    document.body.dataset.role = key;
    $$('.role').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.role === key)); });
    $('#hudName').innerHTML = role.zh + '<small>' + role.en + '</small>';
    $('#hudAv').src = 'assets/head-' + key + '.png';
    actorImg.src = 'assets/role-' + key + '.png';
    $('#greetTxt').textContent = role.greet;
    $('#greetRoute').innerHTML = '<span>推薦路線 Route</span>' + role.route.map(function (id, i) {
      return '<b' + (i === 0 ? ' class="first"' : '') + '>' + NAMES[id] + '</b>';
    }).join('');
    sheets.forEach(function (s, i) {
      s.querySelector('.route-note').classList.toggle('show', role.route.indexOf(s.id) > -1 && role.route.indexOf(s.id) < 2);
      var t = s.querySelector('.tag'); if (!t.dataset.label) t.dataset.label = t.textContent;
      var rec = role.route[0] === s.id; t.classList.toggle('rec', rec);
      t.textContent = rec ? '推薦起點 Start here · ' + t.dataset.label : t.dataset.label;
    });
    try { localStorage.setItem(STORE, key); } catch (e) {}
    update();
  }
  $$('.role').forEach(function (b) { b.addEventListener('click', function () { setRole(b.dataset.role); }); });
  $('#swap').addEventListener('click', function () {
    document.body.classList.remove('has-role'); delete document.body.dataset.role; role = null; active = null;
    try { localStorage.removeItem(STORE); } catch (e) {}
    document.getElementById('roles').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
  });

  function update() {
    ticking = false;
    var y = window.scrollY, vh = window.innerHeight;
    var max = root.scrollHeight - vh;
    var p = max > 0 ? Math.min(1, Math.max(0, y / max)) : 0;
    // HUD % (Plan B) on Plan A's bottom bar
    hudBar.style.transform = 'scaleX(' + p + ')';
    hudPct.textContent = Math.round(p * 100) + '%';
    if (!reduce) {
      // sheen + leak sweep with scroll; corridor floor lines slide (Plan B)
      root.style.setProperty('--sheen-x', (12 + p * 70) + '%');
      root.style.setProperty('--leak-x', (4 + p * 55) + '%');
      root.style.setProperty('--floor-y', Math.round(y * 0.35) + 'px');
    }
    // active sheet = the one crossing the 45% line; stamp when cleared
    var cur = null;
    sheets.forEach(function (s, i) {
      var r = s.getBoundingClientRect();
      var done = r.bottom < vh * 0.6;
      s.classList.toggle('done', done);
      railLinks[i].classList.toggle('done', done);
      hudNodes[i].className = done ? 'done' : (r.top <= vh * 0.45 && r.bottom > vh * 0.45 ? 'on' : '');
      if (r.top <= vh * 0.45 && r.bottom > vh * 0.45) cur = i;
      navLinks[i].classList.toggle('on', cur === i);
    });
    if (cur !== active) {
      active = cur;
      railLinks.forEach(function (a, i) { a.classList.toggle('on', i === cur); });
    }
    // actor walks the right slot along the active sheet's progress (Plan B)
    if (reduce || !actor || getComputedStyle(actor).display === 'none') return;
    var minY = 96, goal = minY;
    if (cur !== null) {
      var r = sheets[cur].getBoundingClientRect();
      var local = Math.min(1, Math.max(0, (vh * 0.45 - r.top) / Math.max(1, r.height)));
      goal = minY + local * Math.max(80, vh - minY - 150);
    }
    pos += (goal - pos) * 0.18;
    if (Math.abs(goal - pos) < 0.4) pos = goal;
    actor.style.transform = 'translate3d(0,' + pos.toFixed(1) + 'px,0)';
    var moving = Math.abs(y - lastY) > 0.5;
    lastY = y;
    actor.classList.toggle('is-walk', moving);
    if (moving || Math.abs(goal - pos) > 0.6) { ticking = true; requestAnimationFrame(update); }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  window.addEventListener('load', onScroll);

  var saved = null; try { saved = localStorage.getItem(STORE); } catch (e) {}
  if (saved && ROLES[saved]) setRole(saved); else update();

  window.__hybrid = function () {
    return {
      overflow: root.scrollWidth - root.clientWidth,
      role: document.body.dataset.role || '',
      pct: hudPct.textContent,
      actorDisplay: getComputedStyle(actor).display,
      actorTransform: actor.style.transform,
      sheenX: root.style.getPropertyValue('--sheen-x'),
      floorY: root.style.getPropertyValue('--floor-y'),
      hudImg: $('#hudAv').getAttribute('src'),
      actorImg: actorImg.getAttribute('src'),
      stamped: $$('.sheet.done').map(function (s) { return s.id; }),
      routeFirst: ($('#greetRoute b') || {}).textContent || '',
      recTags: $$('.tag.rec').map(function (t) { return t.closest('.sheet').id; }),
      routeNotesShown: $$('.route-note').filter(function (n) { return getComputedStyle(n).display !== 'none'; }).map(function (n) { return n.closest('.sheet').id; })
    };
  };
})();
