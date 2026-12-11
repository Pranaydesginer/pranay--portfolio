#!/usr/bin/env python3
"""Builds the animated draft of the portfolio into motion/index.html.

Run from the repository root:  python3 tools/build_motion.py
The classic site (the HTML files at the repository root) is never touched.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motion', 'index.html')
CLASSIC = 'https://pranay-portfolio-five-alpha.vercel.app/'
RESUME = 'https://drive.google.com/file/d/1-sXQrkiLeYeNuJlTmqNlxeFol_ezvRS1/view?usp=sharing'
RESUME_DL = 'https://drive.google.com/file/d/1-sXQrkiLeYeNuJlTmqNlxeFol_ezvRS1/view?usp=sharing'
EMAIL = 'pranaydesigner03@gmail.com'
PHONE = '+91 86889 52435'
TEL = 'tel:+918688952435'
LINKEDIN = 'https://www.linkedin.com/in/pranay-chowdary-puthumbaka-728284301/'
BEHANCE = 'https://www.behance.net/pranayputhumb'

I = {  # small inline icons
 'in': '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM10 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V21H10z"/></svg>',
 'be': '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.2 11.4c.9-.4 1.4-1.1 1.4-2.1C9.6 7.3 8.1 6.5 6 6.5H1v11h5.2c2.2 0 4.1-1 4.1-3.3 0-1.4-.7-2.5-2.1-2.8zM3.3 8.4h2.4c.9 0 1.7.2 1.7 1.2s-.6 1.3-1.5 1.3H3.3zm2.6 7.2H3.3v-3h2.7c1.1 0 1.8.4 1.8 1.5s-.8 1.5-1.9 1.5zM15 7.5h5.4v1.3H15zm2.8 2.1c-2.6 0-4.4 1.9-4.4 4.4 0 2.6 1.6 4.4 4.4 4.4 2.1 0 3.4-.9 4.1-2.8h-2.1c-.3.7-1.1 1-1.9 1-1.4 0-2.1-.8-2.1-2.1H22c.2-2.8-1.3-4.9-4.2-4.9zm-2 3.4c.1-1.1.8-1.8 1.9-1.8 1.2 0 1.8.7 1.9 1.8z"/></svg>',
 'phone': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'mail': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'arrow': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
 'down': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v13M6 11l6 6 6-6"/><path d="M5 20h14"/></svg>',
 'up': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20V6M6 12l6-6 6 6"/></svg>',
 'play': '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12-7.5z"/></svg>',
 'sliders': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg>',
}

WAYS = [
    ('01', 'Research', 'Understand the business before the screen', 'ht-research'),
    ('02', 'User flows', 'Map every path, status and edge case', 'ht-flows'),
    ('03', 'Design', 'Clear UI with reusable Figma components', 'ht-design'),
    ('04', 'Validate', 'Review with PMs, test in UAT with QA', 'ht-validate'),
    ('05', 'Iterate', 'Refine, hand off and improve every sprint', 'ht-iterate'),
]

# key, title, subtitle, kind, background, phone, wide, cover
WORK = [
    ('digital-savings', 'Digital Savings', 'Redeem flow · ERP + mobile app', 'pro', '#E8EAFF', False, True, 'cov-digital-savings'),
    ('share-catalogue', 'Share Catalogue', 'Shareable catalogue · Web & mobile', 'pro', '#F4EEE6', False, False, 'cov-share-catalogue'),
    ('banner-configuration', 'Banner Configuration', 'Banner publishing · ERP → app', 'pro', '#EEF1F7', False, False, 'cov-banner-configuration'),
    ('pocketly', 'Pocketly', 'Money app concept · Mobile', 'personal', '#E6F7EC', True, False, 'cov-pocketly'),
    ('gamyam', 'TSRTC Gamyam', 'Bus app redesign · Mobile', 'personal', '#E7EEFC', True, False, 'cov-gamyam'),
    ('kfc', 'KFC Redesign', 'Website redesign concept', 'personal', '#FBE9E7', False, False, 'cov-kfc'),
    ('freshfarm', 'Fresh Farm', 'Organic store website', 'personal', '#EBF5E6', False, True, 'cov-freshfarm'),
]


def aurora():
    return ('<div class="aurora" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>'
            '<div class="grain" aria-hidden="true"></div>')


WORKED = ['ERP24K', 'My Jeweller 24K', 'Store 24K', 'Loans 24K', 'Digital Savings', 'Share Catalogue', 'Banner Configuration']


def liquid():
    return ('<div class="liquid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>'
            '<div class="clouds" aria-hidden="true"><i></i><i></i><i></i></div>'
            '<div class="grain" aria-hidden="true"></div>')


def build():
    stamps = ''.join(f'''
        <article class="stamp-wrap"><div class="stamp"><div class="stamp__inner">
          <div class="stamp__img"><img src="assets/img/{img}.webp" alt="" loading="lazy" decoding="async"></div>
          <p class="stamp__num">{n}</p><h3>{t}</h3><p>{d}</p>
        </div></div></article>''' for n, t, d, img in WAYS)

    cards = ''
    for key, title, sub, kind, bg, phone, wide, cover in WORK:
        tag = '<span class="card__tag card__tag--pro">Professional</span>' if kind == 'pro' else '<span class="card__tag card__tag--per">Personal</span>'
        cls = 'card reveal' + (' card--phone' if phone else '') + (' card--wide' if wide else '') + ('' if kind == 'pro' else ' is-hidden')
        cards += f'''
        <article class="{cls}" data-kind="{kind}">
          <a href="{key}.html" aria-label="{title} case study">
            {tag}
            <div class="card__media" style="background:{bg}"><img src="assets/img/{cover}.webp" alt="" loading="lazy" decoding="async"></div>
            <div class="card__body"><div><h3 class="card__title">{title}</h3><p class="card__sub">{sub}</p></div><span class="card__cta">View case study {I['arrow']}</span></div>
          </a>
        </article>'''

    worked = ''.join(f'<span>{w}</span>' for w in WORKED)
    places = ''.join(f'<figure><img src="assets/img/place-{i}.webp" alt="" loading="lazy" decoding="async"></figure>' for i in range(1, 7))

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pranay · Product Designer</title>
  <meta name="description" content="Pranay Chowdary Puthumbaka, Product Designer for B2B SaaS, enterprise ERP and mobile apps.">
  <meta name="theme-color" content="#4C54DE">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Pranay · Product Designer">
  <meta property="og:description" content="Product Designer for B2B SaaS, enterprise ERP and mobile apps. I make complex things simple.">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%234C54DE'/%3E%3Ctext x='32' y='44' font-family='Arial,sans-serif' font-size='34' font-weight='700' text-anchor='middle' fill='%23E4F98C'%3EP%3C/text%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&amp;family=Inter:wght@300;400;500;600;700&amp;family=Manrope:wght@500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/lenis.css">
  <link rel="stylesheet" href="assets/css/motion.css">
  <script>(function(){{var r=document.documentElement,c=null;try{{c=localStorage.getItem('pp2-calm')}}catch(e){{}}r.classList.add('js','has-loader');try{{var nv=navigator,cn=nv.connection||{{}};if(/[?&]lite\b/.test(location.search)||cn.saveData||(nv.deviceMemory&&nv.deviceMemory<=3)||((nv.hardwareConcurrency||8)<=4&&matchMedia('(pointer: coarse)').matches))r.classList.add('lite')}}catch(e){{}}try{{var n=performance.getEntriesByType('navigation')[0];if((n&&n.type==='back_forward'&&sessionStorage.getItem('pp2-ret')!==null)||localStorage.getItem('pp2-seen')==='1')r.classList.add('returning')}}catch(e){{}}r.setAttribute('data-cl-theme',matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');if(c!=='1'&&!matchMedia('(prefers-reduced-motion: reduce)').matches)r.classList.add('stack')}})();</script>
</head>
<body>
  <!-- Welcome screen + intro transition: copied from the classic site (same markup, colours, timing) -->
  <div class="welcome" id="welcome" role="dialog" aria-modal="true" aria-label="Welcome">
    <div class="welcome__inner">
      <figure class="wpol" aria-hidden="true">
        <img src="assets/img/portrait.webp" alt="" width="200" height="200">
        <figcaption><span id="welcomeText"></span><span class="caret"></span></figcaption>
        <span class="wpol__tape"></span>
      </figure>
      <button class="enter-btn" id="welcomeEnter" type="button">
        Enter
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 4v7a4 4 0 0 1-4 4H4"/><path d="m9 10-5 5 5 5"/></svg>
      </button>
      <p class="welcome__hint">Starting on its own · or press Enter</p>
    </div>
    <button class="welcome__skip" id="welcomeSkip" type="button">Skip intro <span aria-hidden="true">&rarr;</span></button>
  </div>
  <div class="intro" id="intro" aria-hidden="true">
    <div class="intro__cell">
      <span class="intro__line intro__line--top"></span>
      <span class="intro__line intro__line--bottom"></span>
      <span class="intro__line intro__line--left"></span>
      <span class="intro__line intro__line--right"></span>
      <span class="intro__label intro__label--tl">Pranay Chowdary</span>
      <span class="intro__label intro__label--tr">Product Designer</span>
      <span class="intro__label intro__label--bl">Hyderabad, India</span>
      <span class="intro__label intro__label--br">Portfolio · 2026</span>
      <span class="intro__greet" id="introGreet"></span>
      <span class="intro__block"><span>glad you're here.</span></span>
    </div>
    <button class="intro__skip" id="introSkip" type="button">Skip intro <span aria-hidden="true">&rarr;</span></button>
  </div>
  <!-- Page-change curtain for project links -->
  <div class="curtain" aria-hidden="true"><svg class="curtain__curve" viewBox="0 0 100 10" preserveAspectRatio="none"><path d="M0 10 Q50 -10 100 10 Z"/></svg><span class="curtain__title"></span></div>
  <!-- Cursor label over project cards -->
  <div class="cursor-view" aria-hidden="true"><span>View case<br>study</span></div>
  <a class="sr-only" href="#process">Skip to content</a>

  <!-- Sticky glass top bar with scroll progress -->
  <header class="topbar glass">
    <div class="topbar__socials">
      <a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{I['in']}</a>
      <a href="{BEHANCE}" target="_blank" rel="noopener" aria-label="Behance">{I['be']}</a>
      <a href="mailto:{EMAIL}" aria-label="Email">{I['mail']}</a>
    </div>
    <a class="topbar__me" href="#top"><img src="assets/img/portrait.webp" alt=""><span>I'm Pranay Chowdary</span></a>
    <nav class="topbar__nav" aria-label="Sections">
      <a href="#top">About</a><a href="#process">Process</a><a href="#work">Work</a><a href="#contact">Contact</a>
    </nav>
    <div class="topbar__progress" aria-hidden="true"><span></span></div>
  </header>

  <main>
    <!-- Hero: chat on the left, intro card on the right -->
    <section class="hero2" id="top" aria-labelledby="hero-title">
      {aurora()}
      <div class="hero2__grid">
        <aside class="chat glass" aria-label="Chat with Pranay">
          <div class="chat__head"><img src="assets/img/portrait.webp" alt=""><div><b>Pranay</b><small>online · usually replies fast</small></div></div>
          <div class="chat__log" aria-live="polite" data-lenis-prevent></div>
          <div class="chat__chips"></div>
          <form class="chat__input" data-email="{EMAIL}">
            <input type="text" name="msg" placeholder="Say hi, it opens as an email" aria-label="Your message">
            <button type="submit" aria-label="Send"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M12 5l7 7-7 7"/></svg></button>
          </form>
        </aside>

        <div class="intro-card">
          <p class="intro-card__note">complex in,<br>simple out.</p>
          <div class="me-tag"><img class="intro-card__sticker" src="assets/img/portrait.webp" alt="Pranay"><span class="hand hand--me" aria-hidden="true"><svg viewBox="0 0 60 34" width="46" height="26"><path d="M58 6C42 2 20 6 8 26" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M4 18l4 9 9-3" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>that's me!</span></div>
          <h1 class="sr-only" id="hero-title">Pranay Chowdary Puthumbaka, Product Designer</h1>
          <p class="line">I'm <mark>pranay</mark>, a <b>product designer</b> in <b>hyderabad</b> 💼</p>
          <p class="line">I went from <s>electronics engineering</s> → <b>product design</b> 🎓, because I kept asking why some products feel effortless.</p>
          <p class="line">These days I design an <b>enterprise ERP</b> <span class="sticker"><img src="assets/img/cover-digital-savings.webp" alt=""></span> for jewellery retail, its <b>customer and store apps</b> <span class="sticker sticker--phone"><img src="assets/img/cover-ds-app.webp" alt=""></span> and <b>fintech tools</b> at <b>Cixcent</b>.</p>
          <p class="line">Give me a messy workflow and a deadline, and <span class="pink">I'll make it simple.</span></p>
          <div class="intro-stats">
            <div class="istat"><b data-to="15">15</b><b>+</b><span>ERP modules<br>designed</span></div>
            <div class="istat"><b data-to="200">200</b><b>+</b><span>Loans 24K<br>screens</span></div>
          </div>
          <div class="worked" aria-label="Products I have worked on">
            <span class="worked__label">Worked on</span>
            <div class="worked__track">{worked}{worked}</div>
          </div>
          <div class="cricket" aria-hidden="true">
            <svg class="bat" viewBox="0 0 46 168"><rect x="18" y="0" width="10" height="52" rx="5" fill="#4148D6"/><path d="M18 10h10M18 18h10M18 26h10M18 34h10M18 42h10" stroke="#2A2F9E" stroke-width="2"/><path d="M15 50h16l2 6H13z" fill="#C9A267"/><path d="M8 56h30v100a10 10 0 0 1-10 10H18a10 10 0 0 1-10-10z" fill="#EBCB8F"/><path d="M23 60v100" stroke="#D2AF71" stroke-width="2.5"/><path d="M8 136h30" stroke="#C1272D" stroke-width="6"/></svg>
            <span class="ball"></span>
            <span class="hand hand--cricket">weekends = cricket</span>
          </div>
        </div>
      </div>
    </section>

    <!-- How I work: halftone stamps on liquid blue -->
    <section class="ways" id="process" aria-labelledby="ways-title">
      {liquid()}
      <div class="ways__head"><h2 class="h-lg" id="ways-title">How I <span class="scrib">work<svg class="scrib__line" viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path d="M4 15C46 7 104 5 196 10"/><path d="M22 20C74 14 128 14 178 17"/></svg></span></h2></div>
      <p class="swipe-hint" aria-hidden="true">swipe for all 5 <svg viewBox="0 0 40 14" width="34" height="12"><path d="M2 8c10-5 22-6 34-1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M30 2l6 5-7 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></p>
      <div class="stamps">{stamps}
      </div>
    </section>

    <!-- Work: tabs + grid -->
    <section class="work bloom" id="work" aria-labelledby="work-title">
      <div class="work__top">
        <div><h2 class="h-lg reveal" id="work-title">Things I've <span class="hl">designed</span></h2><p class="work__hint reveal">Real products from Cixcent, plus concepts I made for fun. Tap any card for the full case study.</p></div>
        <div class="tabs glass" role="tablist" aria-label="Filter projects">
          <span class="tabs__pill" aria-hidden="true"></span>
          <button type="button" role="tab" aria-selected="false" data-filter="all">All</button>
          <button type="button" role="tab" aria-selected="true" data-filter="pro">Professional</button>
          <button type="button" role="tab" aria-selected="false" data-filter="personal">Personal</button>
        </div>
      </div>
      <div class="grid" data-f="pro" style="grid-auto-flow: dense">{cards}
      </div>
    </section>

    <!-- Auto-scrolling photo band -->
    <section class="band" aria-labelledby="band-title">
      <div class="band__head"><div><p class="label label--hand">off the clock</p><h2 class="h-md" id="band-title" style="margin-top:4px">Cricket on weekends, travel when I can.</h2></div></div>
      <div class="marquee" aria-hidden="true">{places}{places}</div>
    </section>

    <!-- Contact: full-bleed photo, big playful line, stickers (closing screen) -->
    <section class="contact contact--photo" id="contact" aria-labelledby="contact-title">
      <div class="contact__stage">
        <a class="tag-resume" href="{RESUME}" target="_blank" rel="noopener">View resume <span class="eyes" aria-hidden="true"><i><b></b></i><i><b></b></i></span></a>
        <h2 class="contact__title" id="contact-title">Let's make complex<br>things <span class="scrib">simple<svg class="scrib__line" viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path d="M4 15C46 7 104 5 196 10"/><path d="M22 20C74 14 128 14 178 17"/></svg></span>.</h2>
        <div class="contact__chips">
          <span class="cchip"><span>Say hi at <b>{EMAIL}</b></span><button type="button" data-copy-email="{EMAIL}">copy</button></span>
          <span class="cchip cchip--phone"><a href="{TEL}" aria-label="Call Pranay on {PHONE}">{I['phone']} Call <b>{PHONE}</b></a><button type="button" data-copy-phone="{PHONE}">copy</button></span>
          <a class="cchip cchip--link" href="{LINKEDIN}" target="_blank" rel="noopener">Connect on LinkedIn {I['arrow']}</a>
        </div>
      </div>
      <div class="contact__foot">
        <a class="contact__classic" href="{CLASSIC}" target="_blank" rel="noopener">Classic version ↗</a>
        <span class="contact__copy">© 2026 Pranay Chowdary <span aria-hidden="true">·</span> Hyderabad <span data-clock>IST</span></span>
        <span class="contact__social">
          <a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{I['in']}</a>
          <a href="{BEHANCE}" target="_blank" rel="noopener" aria-label="Behance">{I['be']}</a>
          <a href="mailto:{EMAIL}" aria-label="Email">{I['mail']}</a>
          <a href="{TEL}" aria-label="Call {PHONE}">{I['phone']}</a>
        </span>
      </div>
    </section>
  </main>

  <!-- Sticky bottom dock -->
  <nav class="dock glass" aria-label="Quick actions">
    <a class="dock__primary" href="{RESUME}" target="_blank" rel="noopener">Resume {I['arrow']}</a>
    <a href="mailto:{EMAIL}" aria-label="Say hi by email">{I['mail']} <span class="dock__label">Say hi</span></a>
    <button type="button" data-auto aria-pressed="false" aria-label="Auto-scroll the page">{I['play']} <span class="dock__label">Auto-scroll</span></button>
    <a href="#top" aria-label="Back to top">{I['up']}</a>
  </nav>

  <!-- Glass design panel: theme + accessibility -->
  <button class="panel-btn glass" type="button" aria-label="Design settings" aria-expanded="false" aria-controls="design-panel">{I['sliders']}</button>
  <div class="panel glass" id="design-panel" role="dialog" aria-label="Design settings">
    <h2>Design</h2>
    <h3>Theme</h3>
    <div class="swatches">
      <button class="swatch" type="button" data-pair="lime" aria-label="Lime and blue"><span style="background:#E4F98C"></span><span style="background:#4C54DE"></span></button>
      <button class="swatch" type="button" data-pair="mint" aria-label="Yellow and green"><span style="background:#FFE58A"></span><span style="background:#22806A"></span></button>
      <button class="swatch" type="button" data-pair="coral" aria-label="Mint and rose"><span style="background:#CFF5E7"></span><span style="background:#C2416B"></span></button>
    </div>
    <h3>Accessibility</h3>
    <button class="toggle" type="button" data-class="calm">Reduce motion <i></i></button>
    <button class="toggle" type="button" data-class="hc">High contrast <i></i></button>
    <button class="toggle" type="button" data-class="big">Larger text <i></i></button>
    <button class="replay" type="button" data-replay>Replay intro ↺</button>
  </div>

  <script src="assets/js/lenis.min.js"></script>
  <script src="assets/js/motion.js"></script>
</body>
</html>
'''
    open(OUT, 'w').write(html)
    print('built motion/index.html')


if __name__ == '__main__':
    build()
