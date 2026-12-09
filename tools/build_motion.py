#!/usr/bin/env python3
"""Builds the animated edition of the portfolio into motion/.

Run from the repository root:  python3 tools/build_motion.py
The classic site (the HTML files at the repository root) is never touched.
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motion')
CLASSIC = 'https://pranay-portfolio-five-alpha.vercel.app/'
RESUME = 'https://drive.google.com/file/d/15YdlNEJKuUJEdSD5GdNVbuTQy5E2yW6C/view?usp=sharing'
EMAIL = 'pranaydesigner03@gmail.com'
LINKEDIN = 'https://www.linkedin.com/in/pranay-chowdary-puthumbaka-728284301/'
BEHANCE = 'https://www.behance.net/pranayputhumb'
GREETINGS = 'Hello|नमस्ते|నమస్కారం|Hola|Bonjour|Ciao'

# Projects, in priority order. kind: pro | personal. phone: tall mobile screenshot.
PROJECTS = [
    dict(key='digital-savings', title='Digital Savings', what='Redeem flow · ERP + mobile app', kind='pro', bg='#E7ECF7', phone=False),
    dict(key='share-catalogue', title='Share Catalogue', what='Shareable catalogue · Web & mobile', kind='pro', bg='#F2EBE3', phone=False),
    dict(key='banner-configuration', title='Banner Configuration', what='Banner publishing · ERP → app', kind='pro', bg='#E6EBF2', phone=False),
    dict(key='pocketly', title='Pocketly', what='Money app concept · Mobile', kind='personal', bg='#E2F2E8', phone=True),
    dict(key='gamyam', title='TSRTC Gamyam', what='Bus app redesign · Mobile', kind='personal', bg='#E5EDFA', phone=True),
    dict(key='kfc', title='KFC Redesign', what='Website redesign concept', kind='personal', bg='#F7E4E2', phone=False),
    dict(key='freshfarm', title='Fresh Farm', what='Organic store website', kind='personal', bg='#E6F1E2', phone=False),
]
STRIP_A = [('s1', '#E9E6DF'), ('s2', '#F1E3E1'), ('s3', '#DDE7F3'), ('s4', '#EDE3D8'), ('s5', '#E3E2F0'), ('s6', '#E2EEDC')]
STRIP_B = [('s7', '#E8EFE3'), ('s8', '#F2E2E2'), ('s9', '#DFE8E6'), ('s10', '#E6E8F4'), ('s11', '#EFEAE2'), ('s12', '#E4EAF1')]

ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'


def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/lenis.css">
  <link rel="stylesheet" href="assets/css/motion.css">
</head>
<body>
'''


def chrome(active, light_nav=False):
    def link(href, label):
        cur = ' aria-current="page"' if href == active else ''
        return f'<li><a class="nav__link" href="{href}"{cur}>{label}</a></li>'
    def mlink(href, label):
        cur = ' aria-current="page"' if href == active else ''
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f'''  <a class="sr-only" href="#main">Skip to content</a>

  <!-- Page transition curtain -->
  <div class="curtain" aria-hidden="true">
    <svg class="curtain__curve curtain__curve--top" data-curve="up"><path/></svg>
    <p class="curtain__label">Pranay</p>
    <svg class="curtain__curve" data-curve="down"><path/></svg>
  </div>

  <header class="nav{' nav--light' if light_nav else ''}">
    <a class="logo" href="index.html" data-label="Home" aria-label="Pranay, home">
      <span class="logo__c">©</span>
      <span class="logo__roll"><span class="logo__first">Designed by</span><span class="logo__rest">Pranay<span class="dot">.</span></span></span>
    </a>
    <nav aria-label="Main">
      <ul class="nav__links">
        {link('work.html', 'Work')}
        {link('about.html', 'About')}
        <li><a class="nav__link" href="#contact">Contact</a></li>
        <li><a class="nav__link nav__link--resume" href="{RESUME}" target="_blank" rel="noopener">Resume {ARROW}</a></li>
      </ul>
    </nav>
  </header>

  <button class="menu-btn magnet" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span class="menu-btn__bars magnet__inner"></span></button>
  <aside class="menu" id="menu" aria-label="Menu">
    <div>
      <p class="menu__label">Navigation</p>
      <ul class="menu__links">
        {mlink('index.html', 'Home')}
        {mlink('work.html', 'Work')}
        {mlink('about.html', 'About')}
        <li><a href="#contact">Contact</a></li>
      </ul>
    </div>
    <div>
      <p class="menu__label">Socials</p>
      <div class="menu__socials">
        <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{BEHANCE}" target="_blank" rel="noopener">Behance</a>
        <a href="{RESUME}" target="_blank" rel="noopener">Resume</a>
        <a href="{CLASSIC}" target="_blank" rel="noopener">Classic site</a>
      </div>
    </div>
  </aside>
'''


def project_list(items, label_left='Project', label_right='Type'):
    rows = ''
    for i, p in enumerate(items):
        tag = '<span class="prow__tag prow__tag--pro">Professional</span>' if p['kind'] == 'pro' else '<span class="prow__tag">Personal</span>'
        rows += f'''        <li class="prow{' prow--phone' if p['phone'] else ''}" data-index="{i}" data-kind="{p['kind']}">
          <a href="{CLASSIC}{p['key']}.html" data-label="{p['title']}">
            <span class="prow__thumb" style="background:{p['bg']}"><img src="assets/img/cover-{p['key']}.webp" alt="" loading="lazy" decoding="async"></span>
            <h3 class="prow__title">{p['title']}</h3>
            <span class="prow__meta">{tag}<span>{p['what']}</span></span>
          </a>
        </li>
'''
    slides = ''.join(
        f'<div class="preview__slide{" preview__slide--phone" if p["phone"] else ""}" style="background:{p["bg"]}"><img src="assets/img/cover-{p["key"]}.webp" alt="" decoding="async"></div>'
        for p in items)
    return f'''      <p class="work__label"><span>{label_left}</span><span>{label_right}</span></p>
      <ul class="plist">
{rows}      </ul>
''', f'''  <!-- Floating project preview (desktop) -->
  <div class="preview" aria-hidden="true"><div class="preview__slider">{slides}</div></div>
  <div class="preview-cursor" aria-hidden="true"></div>
  <div class="preview-label" aria-hidden="true">View</div>
'''


def footer():
    return f'''  <div class="footer-wrap" id="contact">
    <div class="footer-curve" aria-hidden="true"></div>
    <section class="contact" aria-labelledby="contact-title">
      <h2 class="contact__title reveal" id="contact-title"><span class="contact__avatar"><img src="assets/img/portrait.webp" alt="" loading="lazy"></span><span>Let's work<br>together</span></h2>
      <div class="contact__rule">
        <div class="contact__cta">
          <a class="magnet" data-strength="0.4" href="mailto:{EMAIL}" aria-label="Get in touch by email">
            <span class="btn-round btn-round--blue"><span class="magnet__inner">Get in touch</span></span>
          </a>
        </div>
      </div>
      <div class="contact__pills">
        <a class="magnet" href="mailto:{EMAIL}"><span class="btn-pill btn-pill--dark"><span class="magnet__inner">{EMAIL}</span></span></a>
        <a class="magnet" href="{LINKEDIN}" target="_blank" rel="noopener"><span class="btn-pill btn-pill--dark"><span class="magnet__inner">LinkedIn {ARROW}</span></span></a>
      </div>
      <div class="contact__base">
        <div><small>Version</small>2026 © Edition</div>
        <div><small>Local time</small><span data-clock>Hyderabad</span></div>
        <div><small>Socials</small><span class="contact__socials"><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a href="{BEHANCE}" target="_blank" rel="noopener">Behance</a><a href="{RESUME}" target="_blank" rel="noopener">Resume</a></span></div>
      </div>
    </section>
  </div>
'''


def tail():
    return '''  <script src="assets/js/lenis.min.js"></script>
  <script src="assets/js/motion.js"></script>
  <script>
    // Local time in Hyderabad for the footer
    (function () {
      var el = document.querySelector('[data-clock]'); if (!el) return;
      function tick() {
        try { el.textContent = new Date().toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Kolkata' }) + ' IST'; } catch (e) {}
      }
      tick(); setInterval(tick, 30000);
    })();
  </script>
</body>
</html>
'''


def strip(items, cls):
    return f'<div class="strip {cls}">' + ''.join(
        f'<div class="strip__item" style="background:{bg}"><img src="assets/img/{k}.webp" alt="" loading="lazy" decoding="async"></div>' for k, bg in items) + '</div>'


def build_index():
    lst, pv = project_list(PROJECTS[:4], 'Recent work', 'Type')
    body = head('Pranay · Product Designer', 'Animated portfolio of Pranay Chowdary Puthumbaka, Product Designer for B2B SaaS, enterprise ERP and mobile apps.')
    body += f'''  <!-- Greeting preloader (first visit) -->
  <div class="preloader" data-words="{GREETINGS}" role="status" aria-live="polite">
    <p class="preloader__word">Hello</p>
    <svg class="preloader__curve" data-curve="down"><path/></svg>
    <button class="preloader__skip" type="button">Skip intro →</button>
  </div>
''' + chrome('index.html', light_nav=True) + f'''
  <main id="main">
    <section class="hero" aria-label="Introduction">
      <div class="hero__photo"><img src="assets/img/portrait.webp" alt="Portrait of Pranay Chowdary Puthumbaka." fetchpriority="high"></div>
      <div class="hero__badge">
        <span>Located<br>in Hyderabad,<br>India</span>
        <span class="hero__globe" aria-hidden="true"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 2.6 15.4 0 18M12 3c-2.6 2.6-2.6 15.4 0 18"/></svg></span>
      </div>
      <div class="hero__role">
        <span class="hero__arrow" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M7 7l10 10M17 8v9H8"/></svg></span>
        <p style="margin:0">Product Designer<br>B2B SaaS, ERP &amp; mobile apps</p>
      </div>
      <div class="marquee" aria-hidden="true">
        <div class="marquee__track"><p class="marquee__text">Pranay Chowdary Puthumbaka —</p><p class="marquee__text">Pranay Chowdary Puthumbaka —</p></div>
      </div>
      <h1 class="sr-only">Pranay Chowdary Puthumbaka, Product Designer</h1>
    </section>

    <section class="intro" aria-label="About">
      <p class="intro__lead" data-split>I turn complex workflows into simple, human experiences, taking B2B products from first requirement to release.</p>
      <p class="intro__side reveal">Product Designer at Cixcent Technologies, designing an enterprise ERP for jewellery retail, its customer and store mobile apps, and fintech tools, with PMs, developers and QA.</p>
      <div class="intro__btn reveal">
        <a class="magnet" data-strength="0.4" href="about.html" data-label="About"><span class="btn-round"><span class="magnet__inner">About me</span></span></a>
      </div>
    </section>

    <section class="work" aria-label="Recent work">
{lst}      <div class="work__more">
        <a class="magnet" href="work.html" data-label="Work"><span class="btn-pill"><span class="magnet__inner">More work <sup>7</sup></span></span></a>
      </div>
    </section>

    <section class="strips" aria-label="Gallery">
      {strip(STRIP_A, 'strip--a')}
      {strip(STRIP_B, 'strip--b')}
    </section>
  </main>
''' + pv + footer() + tail()
    open(os.path.join(ROOT, 'index.html'), 'w').write(body)


def build_work():
    lst, pv = project_list(PROJECTS, 'Project', 'Type')
    body = head('Work · Pranay', 'Professional and personal product design projects by Pranay Chowdary Puthumbaka.')
    body += chrome('work.html') + f'''
  <main id="main">
    <section class="page-head"><h1 class="reveal">Turning complex workflows into products people enjoy using</h1></section>
    <div class="filters">
      <div class="filters__group" role="group" aria-label="Filter projects">
        <button class="filter" type="button" data-filter="all" aria-pressed="true">All <sup>7</sup></button>
        <button class="filter" type="button" data-filter="pro" aria-pressed="false">Professional <sup>3</sup></button>
        <button class="filter" type="button" data-filter="personal" aria-pressed="false">Personal <sup>4</sup></button>
      </div>
      <div class="filters__group" role="group" aria-label="Layout">
        <button class="filter view-btn" type="button" data-view="list" aria-pressed="true" aria-label="List view"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
        <button class="filter view-btn" type="button" data-view="grid" aria-pressed="false" aria-label="Grid view"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/></svg></button>
      </div>
    </div>
    <section class="work" aria-label="All projects">
{lst}    </section>
  </main>
''' + pv + footer() + tail()
    open(os.path.join(ROOT, 'work.html'), 'w').write(body)


def build_about():
    body = head('About · Pranay', 'About Pranay Chowdary Puthumbaka, Product Designer in Hyderabad.')
    body += chrome('about.html') + f'''
  <main id="main">
    <section class="page-head"><h1 class="reveal">Helping product teams turn complex business workflows into clear, usable software</h1></section>
    <div class="about-grid">
      <div class="about-copy">
        <p class="reveal">I'm a Product Designer at <strong>Cixcent Technologies</strong> in Hyderabad, designing B2B SaaS products for jewellery retail: an <strong>enterprise ERP</strong>, its customer and store <strong>mobile apps</strong>, and fintech tools.</p>
        <p class="reveal">I own features from <strong>requirement gathering</strong> to <strong>developer handoff</strong>: user flows and information architecture, wireframes and prototypes reviewed with the PM, high-fidelity UI in Figma, then specs in Jira and validation with QA in UAT.</p>
        <h2>Experience</h2>
        <div class="xp-row reveal"><span>Feb 2026 – Present</span><div><h3>Product Designer · Cixcent Technologies</h3><p>ERP24K platform, My Jeweller 24K and Store 24K mobile apps, and Loans 24K.</p></div></div>
        <div class="xp-row reveal"><span>Aug 2025 – Jan 2026</span><div><h3>UI/UX Design Intern · Beetsl Soft Solutions</h3><p>Designed Aarogya Parampara, a healthcare and wellness website.</p></div></div>
        <div style="margin-top:44px" class="reveal">
          <a class="magnet" href="{RESUME}" target="_blank" rel="noopener"><span class="btn-pill"><span class="magnet__inner">View resume {ARROW}</span></span></a>
        </div>
      </div>
      <figure class="about-photo reveal" style="margin:0"><img src="assets/img/at-work.webp" alt="Pranay at his desk, designing a dashboard in Figma." loading="lazy"></figure>
    </div>
    <section class="about-sec" aria-labelledby="help-title">
      <h2 id="help-title">I can help you with</h2>
      <div class="services">
        <div class="service reveal"><span>01</span><h3>Product design</h3><p>From requirements and user flows to wireframes, prototypes and high-fidelity UI, ready for developers.</p></div>
        <div class="service reveal"><span>02</span><h3>Complex B2B workflows</h3><p>ERP and SaaS flows with every status, state and edge case thought through, for real teams and stores.</p></div>
        <div class="service reveal"><span>03</span><h3>Web &amp; mobile</h3><p>Consistent experiences across web apps and mobile apps, built with reusable Figma components.</p></div>
      </div>
    </section>
  </main>
''' + footer() + tail()
    open(os.path.join(ROOT, 'about.html'), 'w').write(body)


if __name__ == '__main__':
    build_index(); build_work(); build_about()
    print('built: motion/index.html, motion/work.html, motion/about.html')
