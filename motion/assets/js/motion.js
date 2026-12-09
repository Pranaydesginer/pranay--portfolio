/* =====================================================================
   Pranay — animated portfolio draft (v2): interactions
   Smooth scroll, progress line, active section, reveals, project tabs,
   glass design panel (theme + accessibility), sticky dock, auto-scroll.
   ===================================================================== */
(function () {
  'use strict';
  var root = document.documentElement;
  var sysReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function calm() { return sysReduced || root.classList.contains('calm'); }

  /* ---------- Saved panel choices ---------- */
  var pair = get('pp2-pair'); if (pair) root.setAttribute('data-pair', pair);
  ['calm', 'hc', 'big'].forEach(function (c) { if (get('pp2-' + c) === '1') root.classList.add(c); });

  /* ---------- Smooth scroll ---------- */
  var lenis = null;
  function startLenis() { if (!lenis && !calm() && window.Lenis) lenis = new window.Lenis({ autoRaf: true, lerp: 0.085 }); }
  function stopLenis() { if (lenis) { lenis.destroy(); lenis = null; } }
  startLenis();
  function scrollToEl(el, opts) {
    if (lenis) lenis.scrollTo(el, Object.assign({ offset: -84 }, opts || {}));
    else { var y = (typeof el === 'number') ? el : el.getBoundingClientRect().top + window.scrollY - 84; window.scrollTo({ top: y, behavior: calm() ? 'auto' : 'smooth' }); }
  }

  /* ---------- Hero title: words rise in ---------- */
  document.querySelectorAll('[data-split]').forEach(function (el) {
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            var w = document.createElement('span'); w.className = 'w';
            var s = document.createElement('span'); s.textContent = part; s.style.setProperty('--i', i++);
            w.appendChild(s); frag.appendChild(w);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1) { walk(n); }
      });
    })(el);
  });
  requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.add('is-loaded'); }); });

  /* ---------- Progress line, dock, parallax ---------- */
  var bar = document.querySelector('.topbar__progress span');
  var dock = document.querySelector('.dock');
  var hero = document.querySelector('.hero');
  var polA = document.querySelector('.polaroid--a'), polB = document.querySelector('.polaroid--b');
  var story = document.querySelector('.story');
  function frame() {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var y = window.scrollY;
    if (bar) bar.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
    if (dock && hero) dock.classList.toggle('is-on', y > hero.offsetHeight * 0.55);
    if (story && polA && !calm()) {
      var r = story.getBoundingClientRect(), p = (window.innerHeight - r.top) / (window.innerHeight + r.height);
      p = Math.max(0, Math.min(1, p)) - 0.5;
      polA.style.translate = '0 ' + (p * -50) + 'px';
      polB.style.translate = '0 ' + (p * 40) + 'px';
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  /* ---------- Reveals ---------- */
  var targets = document.querySelectorAll('.reveal, .story, .ways');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { threshold: 0.18 });
    targets.forEach(function (t) { io.observe(t); });
  } else { targets.forEach(function (t) { t.classList.add('is-in'); }); }

  /* ---------- Active section in the top bar ---------- */
  var navLinks = document.querySelectorAll('.topbar__nav a[href^="#"]');
  if ('IntersectionObserver' in window) {
    var secIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        navLinks.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + en.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    document.querySelectorAll('main section[id]').forEach(function (s) { secIO.observe(s); });
  }

  /* ---------- In-page links ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]'); if (!a) return;
    var id = a.getAttribute('href'); if (id.length < 2) return;
    var t = document.querySelector(id); if (!t) return;
    e.preventDefault(); stopAuto(); scrollToEl(t);
  });

  /* ---------- Project tabs ---------- */
  var tabs = document.querySelector('.tabs');
  if (tabs) {
    var pill = tabs.querySelector('.tabs__pill');
    var tabBtns = tabs.querySelectorAll('button');
    function movePill(btn) {
      pill.style.width = btn.offsetWidth + 'px';
      pill.style.transform = 'translateX(' + (btn.offsetLeft - 5) + 'px)';
    }
    tabBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var f = btn.getAttribute('data-filter');
        tabBtns.forEach(function (b) { b.setAttribute('aria-selected', b === btn ? 'true' : 'false'); });
        movePill(btn);
        document.querySelectorAll('.card').forEach(function (c) {
          c.classList.toggle('is-hidden', f !== 'all' && c.getAttribute('data-kind') !== f);
        });
        if (lenis) lenis.resize();
      });
    });
    var sel = tabs.querySelector('[aria-selected="true"]');
    movePill(sel); window.addEventListener('resize', function () { movePill(tabs.querySelector('[aria-selected="true"]')); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { movePill(tabs.querySelector('[aria-selected="true"]')); });
  }

  /* ---------- Auto-scroll tour ---------- */
  var autoBtn = document.querySelector('[data-auto]');
  var autoOn = false, autoRaf = null, lastT = 0;
  function stopAuto() {
    if (!autoOn) return;
    autoOn = false; cancelAnimationFrame(autoRaf);
    if (autoBtn) { autoBtn.setAttribute('aria-pressed', 'false'); autoBtn.querySelector('span').textContent = 'Auto-scroll'; }
    if (lenis) lenis.start();
  }
  function step(t) {
    if (!autoOn) return;
    var dt = lastT ? Math.min(50, t - lastT) : 16; lastT = t;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var y = window.scrollY + dt * 0.16; // ~160px per second
    if (y >= max) { window.scrollTo(0, max); stopAuto(); return; }
    window.scrollTo(0, y);
    autoRaf = requestAnimationFrame(step);
  }
  if (autoBtn) {
    autoBtn.addEventListener('click', function () {
      if (autoOn) { stopAuto(); return; }
      autoOn = true; lastT = 0;
      if (lenis) lenis.stop();
      autoBtn.setAttribute('aria-pressed', 'true'); autoBtn.querySelector('span').textContent = 'Pause';
      autoRaf = requestAnimationFrame(step);
    });
    ['wheel', 'touchstart', 'keydown'].forEach(function (ev) { window.addEventListener(ev, stopAuto, { passive: true }); });
  }

  /* ---------- Glass design panel ---------- */
  var panelBtn = document.querySelector('.panel-btn'), panel = document.querySelector('.panel');
  function closePanel() { if (panel) { panel.classList.remove('is-open'); panelBtn.setAttribute('aria-expanded', 'false'); } }
  if (panelBtn && panel) {
    panelBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = !panel.classList.contains('is-open');
      panel.classList.toggle('is-open', open); panelBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', function (e) { if (!panel.contains(e.target)) closePanel(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePanel(); });
    panel.querySelectorAll('.swatch').forEach(function (s) {
      var v = s.getAttribute('data-pair');
      s.setAttribute('aria-pressed', (root.getAttribute('data-pair') || 'lime') === v ? 'true' : 'false');
      s.addEventListener('click', function () {
        if (v === 'lime') root.removeAttribute('data-pair'); else root.setAttribute('data-pair', v);
        set('pp2-pair', v === 'lime' ? '' : v);
        panel.querySelectorAll('.swatch').forEach(function (o) { o.setAttribute('aria-pressed', o === s ? 'true' : 'false'); });
      });
    });
    panel.querySelectorAll('.toggle').forEach(function (tg) {
      var c = tg.getAttribute('data-class');
      tg.setAttribute('aria-pressed', root.classList.contains(c) ? 'true' : 'false');
      tg.addEventListener('click', function () {
        var on = !root.classList.contains(c);
        root.classList.toggle(c, on); tg.setAttribute('aria-pressed', on ? 'true' : 'false'); set('pp2-' + c, on ? '1' : '0');
        if (c === 'calm') { if (on) { stopAuto(); stopLenis(); } else startLenis(); }
        if (lenis) lenis.resize();
      });
    });
  }

  /* ---------- Footer clock ---------- */
  var clock = document.querySelector('[data-clock]');
  function tick() { if (!clock) return; try { clock.textContent = new Date().toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Kolkata' }) + ' IST'; } catch (e) {} }
  tick(); setInterval(tick, 30000);
})();
