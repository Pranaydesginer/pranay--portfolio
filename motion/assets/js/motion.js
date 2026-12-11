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
  function startLenis() { if (!lenis && !calm() && window.Lenis) lenis = new window.Lenis({ autoRaf: true, lerp: 0.05, wheelMultiplier: 0.65, touchMultiplier: 0.8 }); }
  function stopLenis() { if (lenis) { lenis.destroy(); lenis = null; } }
  startLenis();
  // Hold smooth scroll while the greeting loader plays
  if (lenis && root.classList.contains('has-loader') && !root.classList.contains('is-ready')) {
    lenis.stop();
    document.addEventListener('pp:ready', function () { if (lenis) lenis.start(); }, { once: true });
  }
  // Sections pin (paper stack), so measure their natural position from the flow, not the screen
  function flowTop(el) {
    var sec = el.closest && el.closest('main > section');
    if (!sec) return null;
    var y = sec.parentElement.offsetTop, n = sec.parentElement.firstElementChild;
    function mt(x) { return parseFloat(x.style.marginTop) || 0; }
    while (n && n !== sec) { if (n.tagName === 'SECTION') y += mt(n) + n.offsetHeight; n = n.nextElementSibling; }
    y += mt(sec);
    return sec === el ? y : y + (el.offsetTop || 0);
  }
  window.ppFlowTop = flowTop;
  window.ppScrollTo = function (el) { scrollToEl(el); };
  // Jump without animation (deep links, coming back from a case study)
  window.ppJump = function (y) { if (lenis) lenis.scrollTo(y, { immediate: true, force: true }); window.scrollTo(0, y); };
  function scrollToEl(el, opts) {
    var ft = (typeof el === 'number') ? null : flowTop(el);
    if (ft !== null && root.classList.contains('stack')) { el = ft; opts = Object.assign({ offset: 0 }, opts || {}); }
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
  var hero = document.querySelector('.hero, .hero2');
  var polA = document.querySelector('.polaroid--a'), polB = document.querySelector('.polaroid--b');
  var story = document.querySelector('.story');
  function frame() {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var y = window.scrollY;
    if (bar) bar.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
    if (dock && hero) { var on = y > hero.offsetHeight * 0.55; dock.classList.toggle('is-on', on); root.classList.toggle('dock-on', on); }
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
  if (!root.classList.contains('stack') && 'IntersectionObserver' in window) {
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
        var grid = document.querySelector('.work .grid'); if (grid) grid.setAttribute('data-f', f);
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
    var dt = lastT ? Math.min(120, t - lastT) : 16; lastT = t;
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

/* =====================================================================
   v3 — chat hero, intro lines, history timeline
   ===================================================================== */
(function () {
  'use strict';
  var root = document.documentElement;
  function calm() { return window.matchMedia('(prefers-reduced-motion: reduce)').matches || root.classList.contains('calm'); }
  var RESUME = 'https://drive.google.com/uc?export=download&id=1-sXQrkiLeYeNuJlTmqNlxeFol_ezvRS1';
  var RESUME_VIEW = 'https://drive.google.com/file/d/1-sXQrkiLeYeNuJlTmqNlxeFol_ezvRS1/view?usp=sharing';
  var EMAIL = 'pranaydesigner03@gmail.com';

  /* ---------- Intro card: lines light up one by one ---------- */
  var lines = document.querySelectorAll('.intro-card .line');
  function whenReady(fn) {
    if (!root.classList.contains('has-loader') || root.classList.contains('is-ready')) fn();
    else document.addEventListener('pp:ready', fn, { once: true });
  }
  whenReady(function () {
    lines.forEach(function (l, i) {
      if (calm()) l.classList.add('is-lit');
      else setTimeout(function () { l.classList.add('is-lit'); }, 900 + i * 650);
    });
  });

  /* ---------- Chat ---------- */
  var log = document.querySelector('.chat__log');
  var chips = document.querySelector('.chat__chips');
  var form = document.querySelector('.chat__input');
  if (!log) return;
  function now() { var d = new Date(); return ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
  function scrollLog() { log.scrollTop = log.scrollHeight; }
  function bubble(who, html) {
    var m = document.createElement('div');
    m.className = 'msg msg--' + who;
    m.innerHTML = html + '<time>' + now() + '</time>';
    log.appendChild(m); scrollLog();
    m.querySelectorAll('[data-copy]').forEach(function (b) {
      b.addEventListener('click', function () {
        var done = function () { b.textContent = 'Copied ✓'; setTimeout(function () { b.textContent = 'Copy email'; }, 1800); };
        try { navigator.clipboard.writeText(EMAIL).then(done, done); } catch (e) { done(); }
      });
    });
    return m;
  }
  var FILE = '<a class="file" href="' + RESUME_VIEW + '" target="_blank" rel="noopener" aria-label="Open Pranay\'s resume in a new tab">' +
    '<span class="file__preview"><b>Pranay Puthumbaka</b><i></i><i></i><i></i><i></i></span>' +
    '<span class="file__row"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/></svg>' +
    '<span class="file__name">Pranay Resume.pdf<small>PDF · opens in Google Drive</small></span>' +
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>';
  var EMAIL_MSG = 'or email me at <a href="mailto:' + EMAIL + '">' + EMAIL + '</a><br>or call <a href="tel:+918688952435">+91 86889 52435</a><br><button class="msg__copy" type="button" data-copy>Copy email</button>';
  var SCRIPT = [
    ['me', 'hi Pranay, are you open to new roles?'],
    ['them', 'Hi! Yes, I\'m looking for Product Designer and UX roles, full-time or freelance.'],
    ['me', 'what are you working on right now?'],
    ['them', 'B2B SaaS for jewellery retail at Cixcent: the ERP24K platform, two mobile apps and Loans 24K, a fintech web app.'],
    ['me', 'can I see your resume?'],
    ['them', FILE + 'sure, here it is'],
    ['them', EMAIL_MSG]
  ];
  var ANSWERS = {
    'what can you do?': 'Requirements → user flows → wireframes → high-fidelity UI → dev handoff. Mostly <b>B2B SaaS, ERP and mobile apps</b>.',
    'where are you based?': 'Hyderabad, India 📍',
    'show me your work': 'Here you go, my projects are right below 👇',
    'see your resume': FILE + 'here it is, it opens in Google Drive.'
  };
  function typingThen(fn, ms) {
    if (calm()) { fn(); return; }
    var t = document.createElement('div'); t.className = 'typing'; t.innerHTML = '<span></span><span></span><span></span>';
    log.appendChild(t); scrollLog();
    setTimeout(function () { t.remove(); fn(); }, ms || 900);
  }
  function showChips(list) {
    chips.innerHTML = '';
    list.forEach(function (q, i) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'chip-q'; b.textContent = q;
      b.style.animationDelay = (i * 0.06) + 's';
      b.addEventListener('click', function () { ask(q); });
      chips.appendChild(b);
    });
    scrollLog();
  }
  function ask(q) {
    chips.innerHTML = '';
    if (q === 'know more about me') {
      bubble('me', q);
      typingThen(function () { bubble('them', 'Sure, what would you like to know?'); showChips(Object.keys(ANSWERS)); }, 700);
      return;
    }
    bubble('me', q);
    typingThen(function () {
      bubble('them', ANSWERS[q] || 'Ask me anything by email 🙂');
      if (q === 'show me your work') {
        setTimeout(function () { var w = document.getElementById('work'); if (w && window.ppScrollTo) window.ppScrollTo(w); }, 600);
      }
      showChips(Object.keys(ANSWERS).filter(function (k) { return k !== q; }).slice(0, 4));
    }, 800);
  }
  function play(i) {
    if (i >= SCRIPT.length) { showChips(['know more about me']); return; }
    var item = SCRIPT[i];
    var next = function () { setTimeout(function () { play(i + 1); }, calm() ? 0 : 450); };
    if (item[0] === 'them') typingThen(function () { bubble('them', item[1]); next(); }, i === 3 ? 1200 : 900);
    else { bubble('me', item[1]); next(); }
  }
  whenReady(function () { setTimeout(function () { play(0); }, calm() ? 0 : 1100); });

  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var input = form.querySelector('input'); var text = input.value.trim();
      if (text) bubble('me', text.replace(/[<>&]/g, function (c) { return { '<': '&lt;', '>': '&gt;', '&': '&amp;' }[c]; }));
      var url = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Hi Pranay') + '&body=' + encodeURIComponent(text || 'Hi Pranay,');
      input.value = '';
      typingThen(function () { bubble('them', 'Opening your email app ✉️'); }, 600);
      setTimeout(function () { window.location.href = url; }, 900);
    });
  }

})();

/* =====================================================================
   v4 — greeting loader, curtain to case studies, cursor label,
   magnetic buttons, heading word reveals, scroll-velocity skew
   ===================================================================== */
(function () {
  'use strict';
  var root = document.documentElement;
  function calm() { return window.matchMedia('(prefers-reduced-motion: reduce)').matches || root.classList.contains('calm'); }
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Welcome screen + intro: same as the classic site ---------- */
  var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Always land on the homepage after the intro, also inside an embedded preview
  // where the frame is page-height and the viewer itself had scrolled down to the Enter button
  function toTop() {
    window.scrollTo(0, 0);
    document.documentElement.scrollTop = 0; document.body.scrollTop = 0;
    if (window.self !== window.top) { try { document.documentElement.scrollIntoView({ block: 'start' }); } catch (e) {} }
  }
  // Coming back from a case study: skip the welcome and return to the same spot
  var retY = null;
  try { retY = sessionStorage.getItem('pp2-ret'); sessionStorage.removeItem('pp2-ret'); } catch (e) {}
  // Returning visitors (seen the intro before, or back from a case study) skip it
  var returning = root.classList.contains('returning');
  function landing() {
    if (retY !== null) return parseFloat(retY) || 0;
    var id = location.hash.slice(1), el = id && document.getElementById(id);
    if (el && el.closest('main') && window.ppFlowTop) return window.ppFlowTop(el) || 0;
    return 0;
  }
  function ready() {
    if (root.classList.contains('is-ready')) return;
    toTop();
    root.classList.add('is-ready');
    try { localStorage.setItem('pp2-seen', '1'); } catch (e) {}
    document.dispatchEvent(new Event('pp:ready'));
    var y = landing();
    // wait for the paper-stack layout (runway margins) before jumping
    if (y) requestAnimationFrame(function () { requestAnimationFrame(function () { y = landing(); if (window.ppJump) window.ppJump(y); else window.scrollTo(0, y); }); });
  }
  var revealPage = ready;
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  window.scrollTo(0, 0);

  var intro = document.getElementById('intro');
  var greetEl = document.getElementById('introGreet');
  var greetings = ['Hello', '\u0928\u092e\u0938\u094d\u0924\u0947', '\u0c28\u0c2e\u0c38\u0c4d\u0c15\u0c3e\u0c30\u0c02'];
  var timers = [];
  var introRunning = false;
  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function endIntro() {
    if (!introRunning) return;
    introRunning = false;
    timers.forEach(clearTimeout); timers = [];
    document.removeEventListener('keydown', introKeys);
    intro.classList.add('is-leaving');
    setTimeout(function () { intro.className = 'intro'; intro.setAttribute('aria-hidden', 'true'); }, 950);
    revealPage();
  }
  function introKeys(e) { if (e.key === 'Escape' || e.key === 'Enter') { e.preventDefault(); endIntro(); } }
  function playIntro() {
    if (reducedMotion || !intro || !greetEl) { revealPage(); return; }
    introRunning = true;
    intro.classList.add('is-active');
    document.addEventListener('keydown', introKeys);
    if (skipBtn && window.self === window.top) skipBtn.focus({ preventScroll: true });
    later(function () { intro.classList.add('lines-in'); }, 60);
    greetings.forEach(function (word, i) {
      later(function () {
        if (i === 0) { greetEl.textContent = word; return; }
        greetEl.classList.add('is-swapping');
        later(function () { greetEl.textContent = word; greetEl.classList.remove('is-swapping'); }, 170);
      }, 150 + i * 620);
    });
    later(function () { intro.classList.add('block-in'); }, 2500);
    later(function () { intro.classList.add('block-out'); greetEl.textContent = ''; }, 3200);
    later(endIntro, 3500);
  }
  var skipBtn = document.getElementById('introSkip');
  if (skipBtn) skipBtn.addEventListener('click', endIntro);

  var welcome = document.getElementById('welcome');
  if (returning && welcome) { welcome.style.display = 'none'; if (intro) intro.setAttribute('aria-hidden', 'true'); }
  if (!welcome || returning) { revealPage(); }
  else {
    var textEl = document.getElementById('welcomeText');
    var word = "hey, I'm Pranay \ud83d\udc4b", done = false;
    if (reducedMotion) textEl.textContent = word;
    else {
      var wi = 0;
      var typer = setInterval(function () { textEl.textContent = Array.from(word).slice(0, ++wi).join(''); if (wi >= Array.from(word).length) clearInterval(typer); }, 95);
    }
    var continueOn = function () {
      if (done) return; done = true;
      document.removeEventListener('keydown', welcomeKeys);
      welcome.classList.add('is-leaving');
      playIntro(); // intro sits under the welcome (z 49 vs 50), so they crossfade with no blank frame
      setTimeout(function () { welcome.style.display = 'none'; }, 500);
    };
    var welcomeKeys = function (e) {
      if (e.key === 'Enter' || e.key === ' ' || e.key === 'Spacebar') { e.preventDefault(); continueOn(); }
    };
    var skipAll = function (e) {
      if (e) { e.preventDefault(); e.stopPropagation(); }
      if (done) return; done = true;
      document.removeEventListener('keydown', welcomeKeys);
      welcome.classList.add('is-leaving');
      setTimeout(function () { welcome.style.display = 'none'; revealPage(); }, reducedMotion ? 0 : 300);
    };
    var welcomeSkip = document.getElementById('welcomeSkip');
    if (welcomeSkip) welcomeSkip.addEventListener('click', skipAll);
    document.addEventListener('keydown', function (e) { if (!done && e.key === 'Escape') skipAll(e); });
    document.addEventListener('keydown', welcomeKeys);
    welcome.addEventListener('click', continueOn);
    // Continue on its own: no click needed (Enter / click still go faster)
    var AUTO = reducedMotion ? 900 : (Array.from(word).length * 95 + 1300);
    var autoGo = function () {
      if (done) return;
      welcome.style.setProperty('--auto', AUTO + 'ms');
      welcome.classList.add('is-auto');
      setTimeout(continueOn, AUTO);
    };
    if (document.hidden) document.addEventListener('visibilitychange', function once() {
      if (!document.hidden) { document.removeEventListener('visibilitychange', once); autoGo(); }
    });
    else autoGo();
  }

  /* ---------- Replay intro (design panel) ---------- */
  var replay = document.querySelector('[data-replay]');
  if (replay) replay.addEventListener('click', function () {
    try { localStorage.removeItem('pp2-seen'); sessionStorage.removeItem('pp2-ret'); } catch (e) {}
    window.location.href = window.location.pathname;
  });

  /* ---------- Curtain into case studies ---------- */
  var curtain = document.querySelector('.curtain');
  var curtainTitle = curtain && curtain.querySelector('.curtain__title');
  document.querySelectorAll('.work .card a').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (calm() || !curtain || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0 || a.target === '_blank') return;
      e.preventDefault();
      var t = a.querySelector('.card__title');
      curtainTitle.textContent = t ? t.textContent : '';
      curtain.classList.add('is-in');
      try { sessionStorage.setItem('pp2-ret', String(Math.round(window.scrollY))); sessionStorage.setItem('pp2-curtain', '1'); } catch (err) {}
      setTimeout(function () { window.location.href = a.href; }, 850);
    });
  });
  window.addEventListener('pageshow', function () { if (curtain) curtain.classList.remove('is-in'); try { sessionStorage.removeItem('pp2-ret'); } catch (e) {} });

  /* ---------- "View case" cursor over project cards ---------- */
  var cur = document.querySelector('.cursor-view');
  if (cur && fine) {
    document.querySelectorAll('.work .card').forEach(function (c) {
      c.addEventListener('pointerenter', function () { if (!calm()) cur.classList.add('is-on'); });
      c.addEventListener('pointerleave', function () { cur.classList.remove('is-on'); });
    });
    var px = -1, py = -1, chk = 0;
    window.addEventListener('pointermove', function (e) {
      px = e.clientX; py = e.clientY;
      cur.style.setProperty('--x', px + 'px'); cur.style.setProperty('--y', py + 'px');
    }, { passive: true });
    /* Scrolling moves cards out from under a still pointer without a pointerleave,
       so re-check what is under the pointer while the page moves. */
    var recheck = function () {
      if (chk || !cur.classList.contains('is-on')) return;
      chk = requestAnimationFrame(function () {
        chk = 0;
        var el = px < 0 ? null : document.elementFromPoint(px, py);
        if (!el || !el.closest('.work .card')) cur.classList.remove('is-on');
      });
    };
    window.addEventListener('scroll', recheck, { passive: true });
    window.addEventListener('wheel', recheck, { passive: true });
    var hideCur = function () { cur.classList.remove('is-on'); };
    document.addEventListener('pointerleave', hideCur);
    window.addEventListener('blur', hideCur);
    window.addEventListener('pagehide', hideCur);
    window.addEventListener('pageshow', hideCur);
    document.querySelectorAll('.work .card a').forEach(function (a) { a.addEventListener('click', hideCur); });
  }

  /* ---------- Magnetic buttons ---------- */
  if (fine) {
    document.querySelectorAll('.btn, .dock > a, .dock > button, .panel-btn, .topbar__socials a').forEach(function (el) {
      el.addEventListener('pointermove', function (e) {
        if (calm()) return;
        var r = el.getBoundingClientRect();
        var dx = (e.clientX - r.left - r.width / 2) * 0.3, dy = (e.clientY - r.top - r.height / 2) * 0.35;
        el.style.transform = 'translate(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px)';
      });
      el.addEventListener('pointerleave', function () { el.style.transform = ''; });
    });
  }

  /* ---------- Section headings: words rise in ---------- */
  var heads = document.querySelectorAll('#work-title, #band-title');
  heads.forEach(function (el) {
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
    el.classList.add('split');
  });
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { threshold: 0.3 });
    heads.forEach(function (h) { io.observe(h); });
  } else heads.forEach(function (h) { h.classList.add('is-in'); });

  /* ---------- Scroll-velocity skew on the marquees ---------- */
  // Written only on the marquee rows (not the whole page), and only when it changes
  var skewEls = Array.prototype.slice.call(document.querySelectorAll('.marquee, .worked__track'));
  var lastY = window.scrollY, skew = 0, lastSkew = '';
  (function loop() {
    var y = window.scrollY, v = y - lastY; lastY = y;
    var target = (calm() || root.classList.contains('lite')) ? 0 : Math.max(-10, Math.min(10, -v * 0.25));
    skew += (target - skew) * 0.12;
    if (Math.abs(skew) < 0.05) skew = 0;
    var sv = skew.toFixed(1) + 'deg';
    if (sv !== lastSkew) { lastSkew = sv; skewEls.forEach(function (el) { el.style.setProperty('--skew', sv); }); }
    requestAnimationFrame(loop);
  })();
})();

/* =====================================================================
   v5 — paper-stack transitions, active nav for pinned sections,
   intro stats count-up
   ===================================================================== */
(function () {
  'use strict';
  var root = document.documentElement;
  function calm() { return window.matchMedia('(prefers-reduced-motion: reduce)').matches || root.classList.contains('calm'); }
  var secs = Array.prototype.slice.call(document.querySelectorAll('main > section'));

  /* ---------- Paper stack ---------- */
  // seeded jitter so the torn edge looks hand-cut but stays the same on every visit
  function rand(seed) { var x = Math.sin(seed * 9301 + 49297) * 233280; return x - Math.floor(x); }
  function tornPolygon(i, thick) {
    var top = [], bottom = [], steps = 44;
    for (var k = 0; k <= steps; k++) {
      var x = (k / steps * 100).toFixed(2) + '%';
      var y = 2 + rand(i * 100 + k) * 14;
      top.push(x + ' ' + y.toFixed(1) + 'px');
      bottom.unshift(x + ' ' + (y + thick + rand(i * 50 + k) * 4).toFixed(1) + 'px');
    }
    return { top: top, bottom: bottom };
  }
  var SMALL = window.matchMedia('(max-width: 760px)').matches;
  secs.forEach(function (s, i) {
    s.style.zIndex = String(i + 1);
    var shade = document.createElement('div'); shade.className = 'sheet-shade'; shade.setAttribute('aria-hidden', 'true');
    s.appendChild(shade);
    if (i === 0) return;
    var p = tornPolygon(i, 5);
    s.style.setProperty('--torn', 'polygon(' + p.top.join(',') + ',100% 100%,0% 100%)');
    var edge = document.createElement('div'); edge.className = 'paper-edge'; edge.setAttribute('aria-hidden', 'true');
    edge.style.clipPath = 'polygon(' + p.top.concat(p.bottom).join(',') + ')';
    s.appendChild(edge);
  });
  function applyClip() {
    secs.forEach(function (s, i) { if (i) s.style.clipPath = root.classList.contains('stack') && !calm() ? s.style.getPropertyValue('--torn') : 'none'; });
  }
  applyClip();
  // Extra scroll runway before each sheet: it rises at a reduced speed, so the
  // paper slide is slow enough to feel (about 2.1x the scroll per sheet)
  var RUN = 1.1;
  function runway() { return root.classList.contains('stack') && !calm() ? Math.round(window.innerHeight * RUN) : 0; }
  function layout() {
    var vh = window.innerHeight, X = runway();
    secs.forEach(function (s, i) {
      s.style.setProperty('--stick', Math.min(0, vh - s.offsetHeight) + 'px');
      if (i) s.style.marginTop = X + 'px';
    });
    tops = secs.map(function (s) { return window.ppFlowTop(s); });
  }
  var tops = [];
  layout();
  window.addEventListener('resize', layout);
  window.addEventListener('load', layout);
  if (window.ResizeObserver) { var ro = new ResizeObserver(layout); secs.forEach(function (s) { ro.observe(s); }); }

  var navLinks = document.querySelectorAll('.topbar__nav a[href^="#"]');
  var lastActive = null;
  (function frame() {
    var vh = window.innerHeight, stacking = root.classList.contains('stack') && !calm();
    // slow rise: within its runway, each sheet travels the screen height over (screen + runway) of scroll
    var X = runway(), sy = window.scrollY;
    for (var j = 1; j < secs.length; j++) {
      var sec = secs[j];
      if (!X) { sec._off = 0; continue; }
      var T = tops[j];
      var q = Math.max(0, Math.min(1, (sy - (T - X - vh)) / (vh + X)));
      var off = vh * (1 - q) - (T - sy);
      if (sy >= T) off = 0; else if (q <= 0) off = -X;
      sec._off = off;
    }
    for (var i = 0; i < secs.length; i++) {
      var s = secs[i], next = secs[i + 1], cover = 0;
      if (stacking && next) {
        var t = next.getBoundingClientRect().top;
        cover = Math.max(0, Math.min(1, 1 - t / vh));
      }
      var cv = cover.toFixed(3);
      var off2 = s._off || 0;
      var tf = (off2 ? 'translateY(' + off2.toFixed(1) + 'px)' : '') + (cover > 0.001 ? ' scale(' + (1 - cover * (SMALL ? 0.03 : 0.06)).toFixed(4) + ')' : '');
      if (s._tf !== tf) { s._tf = tf; s.style.transform = tf; }
      if (s._cv !== cv) {
        s._cv = cv;
        var sh = s._shade || (s._shade = s.querySelector(':scope > .sheet-shade'));
        if (sh) sh.style.opacity = (cover * (SMALL ? 0.28 : 0.55)).toFixed(3);
        // fully covered or far below: pause its looping background animations
        s.classList.toggle('is-covering', cover > 0.001);
      }
      var asleep = stacking && (cover >= 0.999 || (tops[i] - sy) > X + vh + 60);
      if (s._sl !== asleep) { s._sl = asleep; s.classList.toggle('is-asleep', asleep); }
    }
    // active nav: the last section whose natural top has passed the middle of the screen
    if (root.classList.contains('stack') && window.ppFlowTop) {
      var mid = window.scrollY + vh * 0.5, active = null;
      secs.forEach(function (s, k) { if (s.id && tops[k] <= mid) active = s.id; });
      if (active !== lastActive) {
        lastActive = active;
        navLinks.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + active); });
      }
    }
    requestAnimationFrame(frame);
  })();
  // the panel's calm toggle turns the stack off and on
  new MutationObserver(function () { applyClip(); layout(); }).observe(root, { attributes: true, attributeFilter: ['class'] });

  /* ---------- Intro stats count up ---------- */
  function countUp() {
    document.querySelectorAll('.istat b[data-to]').forEach(function (b) {
      var to = +b.getAttribute('data-to'); if (calm()) { b.textContent = to; return; }
      var t0 = performance.now();
      (function step(t) {
        var p = Math.min(1, (t - t0) / 1600); p = 1 - Math.pow(1 - p, 3);
        b.textContent = Math.round(to * p);
        if (p < 1) requestAnimationFrame(step);
      })(t0);
    });
  }
  if (root.classList.contains('is-ready')) setTimeout(countUp, 2600);
  else document.addEventListener('pp:ready', function () { setTimeout(countUp, 2600); }, { once: true });
})();

/* =====================================================================
   v7 — Contact closing screen: reveal, googly eyes, copy email
   ===================================================================== */
(function () {
  'use strict';
  var c = document.querySelector('.contact--photo'); if (!c) return;
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { c.classList.add('is-in'); io.disconnect(); } }); }, { threshold: 0.35 });
    io.observe(c);
  } else c.classList.add('is-in');

  // googly eyes follow the pointer
  var pupils = c.querySelectorAll('.eyes b');
  window.addEventListener('pointermove', function (e) {
    pupils.forEach(function (b) {
      var r = b.parentNode.getBoundingClientRect();
      var dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
      var d = Math.hypot(dx, dy) || 1, m = Math.min(4.5, d / 30);
      b.style.setProperty('--ex', (dx / d * m).toFixed(1) + 'px'); b.style.setProperty('--ey', (dy / d * m).toFixed(1) + 'px');
    });
  }, { passive: true });

  // copy phone
  var pbtn = c.querySelector('[data-copy-phone]');
  if (pbtn) pbtn.addEventListener('click', function () {
    var v = pbtn.getAttribute('data-copy-phone');
    function ok() { pbtn.textContent = 'copied ✓'; pbtn.classList.add('is-done'); setTimeout(function () { pbtn.textContent = 'copy'; pbtn.classList.remove('is-done'); }, 1800); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(v).then(ok, function () { window.location.href = 'tel:' + v.replace(/\s/g, ''); });
    else window.location.href = 'tel:' + v.replace(/\s/g, '');
  });

  // copy email
  var btn = c.querySelector('[data-copy-email]');
  if (btn) btn.addEventListener('click', function () {
    var v = btn.getAttribute('data-copy-email');
    function ok() { btn.textContent = 'copied ✓'; btn.classList.add('is-done'); setTimeout(function () { btn.textContent = 'copy'; btn.classList.remove('is-done'); }, 1800); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(v).then(ok, function () { window.location.href = 'mailto:' + v; });
    else window.location.href = 'mailto:' + v;
  });
})();
