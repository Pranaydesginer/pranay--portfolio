/* =====================================================================
   Pranay — animated portfolio: motion engine (no build step)
   Smooth scroll (Lenis), greeting preloader, curtain page transitions,
   magnetic buttons, scroll-reactive marquee, cursor-following project
   previews, sliding image strips, footer curve, Work filters.
   ===================================================================== */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  function store(k, v) { try { if (v === undefined) return sessionStorage.getItem(k); if (v === null) sessionStorage.removeItem(k); else sessionStorage.setItem(k, v); } catch (e) { return null; } }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

  /* ---------- Smooth scroll ---------- */
  var lenis = null;
  if (!reduced && window.Lenis) {
    lenis = new window.Lenis({ autoRaf: true, lerp: 0.09 });
  }
  var scrollDir = 1, lastY = window.scrollY;
  function onScrollDir() {
    var y = window.scrollY;
    if (y > lastY + 0.5) scrollDir = 1; else if (y < lastY - 0.5) scrollDir = -1;
    lastY = y;
  }

  /* ---------- Curved edges for preloader and curtain ---------- */
  function curvePath(w, h, depth, up) {
    // a dome hanging below (up=false) or above (up=true) a full-width edge
    return up ? 'M0 ' + h + ' Q' + (w / 2) + ' ' + (h - depth) + ' ' + w + ' ' + h + ' Z'
              : 'M0 0 Q' + (w / 2) + ' ' + depth + ' ' + w + ' 0 Z';
  }
  function setCurves() {
    var w = window.innerWidth;
    document.querySelectorAll('[data-curve]').forEach(function (svg) {
      var up = svg.getAttribute('data-curve') === 'up';
      svg.setAttribute('viewBox', '0 0 ' + w + ' 300');
      svg.setAttribute('preserveAspectRatio', 'none');
      var p = svg.querySelector('path');
      if (p && !p.dataset.animating) p.setAttribute('d', curvePath(w, 300, up ? 300 : 300, up));
    });
  }
  setCurves(); window.addEventListener('resize', setCurves);
  function flattenCurve(svg, ms) {
    var p = svg && svg.querySelector('path'); if (!p) return;
    var w = window.innerWidth, up = svg.getAttribute('data-curve') === 'up', t0 = performance.now();
    p.dataset.animating = '1';
    (function step(t) {
      var k = clamp((t - t0) / ms, 0, 1), e = 1 - Math.pow(1 - k, 3);
      p.setAttribute('d', curvePath(w, 300, 300 * (1 - e), up));
      if (k < 1) requestAnimationFrame(step); else delete p.dataset.animating;
    })(t0);
  }

  /* ---------- Page transitions (curtain) ---------- */
  var curtain = document.querySelector('.curtain');
  var curtainLabel = curtain && curtain.querySelector('.curtain__label');
  var arriving = store('pm-curtain');
  if (curtain && arriving) {
    store('pm-curtain', null);
    curtainLabel.textContent = arriving;
    curtain.classList.add('is-covering');
    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        curtain.classList.remove('is-covering');
        curtain.classList.add('is-out');
        flattenCurve(curtain.querySelector('[data-curve="down"]'), 1100);
        setTimeout(function () { curtain.classList.remove('is-out'); }, 1300);
      });
    });
  }
  function labelFor(a) {
    return a.getAttribute('data-label') || (a.textContent || '').replace(/[→↗↓]/g, '').trim() || 'Pranay';
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var href = a.getAttribute('href');
    if (a.target === '_blank' || /^(mailto:|tel:|#)/.test(href)) return;
    var internal = /^[\w-]+\.html(#.*)?$/.test(href);
    var external = /^https?:/.test(href);
    if (!internal && !external) return;
    if (a.getAttribute('aria-current') === 'page') { e.preventDefault(); return; }
    if (!curtain || reduced) return;
    e.preventDefault();
    closeMenu();
    curtainLabel.textContent = labelFor(a);
    if (internal) store('pm-curtain', labelFor(a));
    curtain.classList.add('is-in');
    setTimeout(function () { window.location.href = href; }, 820);
  });
  window.addEventListener('pageshow', function (e) {
    if (e.persisted && curtain) { curtain.className = 'curtain'; }
  });

  /* ---------- Preloader (first visit in a session, home only) ---------- */
  var pre = document.querySelector('.preloader');
  function startPage() { root.classList.add('is-ready'); }
  if (pre && !arriving && !store('pm-seen') && !reduced) {
    if (lenis) lenis.stop();
    var words = (pre.getAttribute('data-words') || 'Hello').split('|');
    var wordEl = pre.querySelector('.preloader__word');
    var i = 0, timer = null, finished = false;
    pre.classList.add('is-ready');
    wordEl.textContent = words[0];
    function finish() {
      if (finished) return; finished = true;
      clearTimeout(timer);
      store('pm-seen', '1');
      pre.classList.add('is-leaving');
      flattenCurve(pre.querySelector('[data-curve]'), 1000);
      if (lenis) lenis.start();
      startPage();
      setTimeout(function () { pre.classList.add('is-gone'); }, 1050);
    }
    (function next() {
      timer = setTimeout(function () {
        i++;
        if (i >= words.length) { finish(); return; }
        wordEl.textContent = words[i];
        next();
      }, i === 0 ? 900 : 170);
    })();
    var skip = pre.querySelector('.preloader__skip');
    if (skip) skip.addEventListener('click', finish);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') finish(); });
  } else {
    if (pre) pre.classList.add('is-gone');
    startPage();
  }

  /* ---------- Menu (floating button) ---------- */
  var menuBtn = document.querySelector('.menu-btn');
  function closeMenu() {
    root.classList.remove('menu-open');
    if (menuBtn) menuBtn.setAttribute('aria-expanded', 'false');
  }
  if (menuBtn) {
    menuBtn.addEventListener('click', function () {
      var open = !root.classList.contains('menu-open');
      root.classList.toggle('menu-open', open);
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });
  }

  /* ---------- Magnetic buttons ---------- */
  if (finePointer && !reduced) {
    document.querySelectorAll('.magnet').forEach(function (m) {
      var inner = m.querySelector('.magnet__inner');
      var strength = parseFloat(m.getAttribute('data-strength') || '0.35');
      m.addEventListener('mousemove', function (e) {
        var r = m.getBoundingClientRect();
        var x = e.clientX - (r.left + r.width / 2), y = e.clientY - (r.top + r.height / 2);
        m.style.transition = 'transform .2s ease-out';
        m.style.transform = 'translate(' + x * strength + 'px,' + y * strength + 'px)';
        if (inner) { inner.style.transition = 'transform .2s ease-out'; inner.style.transform = 'translate(' + x * strength * 0.5 + 'px,' + y * strength * 0.5 + 'px)'; }
      });
      m.addEventListener('mouseleave', function () {
        m.style.transition = 'transform .9s cubic-bezier(.22,1.6,.36,1)';
        m.style.transform = '';
        if (inner) { inner.style.transition = 'transform .9s cubic-bezier(.22,1.6,.36,1)'; inner.style.transform = ''; }
      });
    });
  }

  /* ---------- Hero: scroll-reactive marquee, arrow and parallax ---------- */
  var track = document.querySelector('.marquee__track');
  var arrow = document.querySelector('.hero__arrow');
  var heroPhoto = document.querySelector('.hero__photo img');
  var xPercent = 0;

  /* ---------- Project list: floating preview ---------- */
  var plist = document.querySelectorAll('.plist');
  var preview = document.querySelector('.preview');
  var pSlider = preview && preview.querySelector('.preview__slider');
  var pCursor = document.querySelector('.preview-cursor');
  var pLabel = document.querySelector('.preview-label');
  var mouse = { x: innerWidth / 2, y: innerHeight / 2 }, pv = { x: mouse.x, y: mouse.y }, pc = { x: mouse.x, y: mouse.y }, pl = { x: mouse.x, y: mouse.y };
  var previewOn = false;
  if (preview && finePointer) {
    window.addEventListener('mousemove', function (e) { mouse.x = e.clientX; mouse.y = e.clientY; });
    plist.forEach(function (list) {
      list.querySelectorAll('.prow').forEach(function (row) {
        var a = row.querySelector('a');
        a.addEventListener('mouseenter', function () {
          if (list.classList.contains('plist--grid')) return;
          var idx = parseInt(row.getAttribute('data-index'), 10) || 0;
          pSlider.style.top = (idx * -100) + '%';
          if (!previewOn) { pv.x = pc.x = pl.x = mouse.x; pv.y = pc.y = pl.y = mouse.y; }
          previewOn = true;
          [preview, pCursor, pLabel].forEach(function (el) { el && el.classList.add('is-on'); });
        });
        a.addEventListener('mouseleave', function () {
          previewOn = false;
          [preview, pCursor, pLabel].forEach(function (el) { el && el.classList.remove('is-on'); });
        });
      });
    });
  }

  /* ---------- Sliding strips and footer curve ---------- */
  var strips = document.querySelector('.strips');
  var stripA = document.querySelector('.strip--a');
  var stripB = document.querySelector('.strip--b');
  var footCurve = document.querySelector('.footer-curve');
  var footWrap = document.querySelector('.footer-wrap');

  function frame() {
    onScrollDir();
    var vh = window.innerHeight;
    if (track && !reduced) {
      xPercent += 0.035 * scrollDir;
      if (xPercent <= -50) xPercent = 0;
      if (xPercent > 0) xPercent = -50;
      track.style.transform = 'translate3d(' + xPercent + '%,0,0)';
    }
    if (arrow && !reduced) arrow.style.transform = 'rotate(' + (scrollDir > 0 ? 0 : 180) + 'deg)';
    if (heroPhoto && !reduced) {
      var hy = Math.min(window.scrollY, vh);
      heroPhoto.style.transform = 'translate3d(0,' + hy * 0.25 + 'px,0) scale(1.06)';
    }
    if (preview && finePointer) {
      pv.x = lerp(pv.x, mouse.x, 0.12); pv.y = lerp(pv.y, mouse.y, 0.12);
      pc.x = lerp(pc.x, mouse.x, 0.22); pc.y = lerp(pc.y, mouse.y, 0.22);
      pl.x = lerp(pl.x, mouse.x, 0.3); pl.y = lerp(pl.y, mouse.y, 0.3);
      preview.style.left = pv.x + 'px'; preview.style.top = pv.y + 'px';
      if (pCursor) { pCursor.style.left = pc.x + 'px'; pCursor.style.top = pc.y + 'px'; }
      if (pLabel) { pLabel.style.left = pl.x + 'px'; pLabel.style.top = pl.y + 'px'; }
    }
    if (strips && !reduced) {
      var r = strips.getBoundingClientRect();
      var prog = clamp((vh - r.top) / (vh + r.height), 0, 1);
      if (stripA) stripA.style.transform = 'translate3d(' + (prog * 18) + 'vw,0,0)';
      if (stripB) stripB.style.transform = 'translate3d(' + (-prog * 18) + 'vw,0,0)';
    }
    if (footCurve && footWrap) {
      var fr = footWrap.getBoundingClientRect();
      var fp = clamp((vh - fr.top) / vh, 0, 1);
      footCurve.style.transform = 'scaleY(' + (reduced ? 0 : 1 - fp) + ')';
    }
    if (menuBtn && window.innerWidth > 900) {
      menuBtn.classList.toggle('is-visible', window.scrollY > 260 || root.classList.contains('menu-open'));
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  /* ---------- Intro: split the statement into words ---------- */
  document.querySelectorAll('[data-split]').forEach(function (el) {
    var i = 0;
    function walk(node) {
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
    }
    walk(el);
  });

  /* ---------- Reveal on scroll ---------- */
  var revealTargets = document.querySelectorAll('.reveal, .intro');
  if ('IntersectionObserver' in window && !reduced) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { threshold: 0.15, rootMargin: '0px 0px -5% 0px' });
    revealTargets.forEach(function (t) { io.observe(t); });
  } else {
    revealTargets.forEach(function (t) { t.classList.add('is-in'); });
  }

  /* ---------- Work page: filters and list / grid view ---------- */
  var filterBtns = document.querySelectorAll('[data-filter]');
  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = btn.getAttribute('data-filter');
      filterBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      document.querySelectorAll('.plist .prow').forEach(function (row) {
        row.classList.toggle('is-hidden', f !== 'all' && row.getAttribute('data-kind') !== f);
      });
      if (lenis) lenis.resize();
    });
  });
  var viewBtns = document.querySelectorAll('[data-view]');
  viewBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var v = btn.getAttribute('data-view');
      viewBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      document.querySelectorAll('.plist').forEach(function (l) { l.classList.toggle('plist--grid', v === 'grid'); });
      if (lenis) lenis.resize();
    });
  });

  /* ---------- Anchor links scroll smoothly ---------- */
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var id = a.getAttribute('href'); if (id.length < 2) return;
      var t = document.querySelector(id); if (!t) return;
      e.preventDefault(); closeMenu();
      if (lenis) lenis.scrollTo(t, { offset: -20 }); else t.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth' });
    });
  });
})();
