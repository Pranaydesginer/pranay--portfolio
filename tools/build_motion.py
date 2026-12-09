#!/usr/bin/env python3
"""Builds the animated draft of the portfolio into motion/index.html.

Run from the repository root:  python3 tools/build_motion.py
The classic site (the HTML files at the repository root) is never touched.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motion', 'index.html')
CLASSIC = 'https://pranay-portfolio-five-alpha.vercel.app/'
RESUME = 'https://drive.google.com/file/d/15YdlNEJKuUJEdSD5GdNVbuTQy5E2yW6C/view?usp=sharing'
RESUME_DL = 'https://drive.google.com/uc?export=download&amp;id=15YdlNEJKuUJEdSD5GdNVbuTQy5E2yW6C'
EMAIL = 'pranaydesigner03@gmail.com'
LINKEDIN = 'https://www.linkedin.com/in/pranay-chowdary-puthumbaka-728284301/'
BEHANCE = 'https://www.behance.net/pranayputhumb'

I = {  # small inline icons
 'in': '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM10 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V21H10z"/></svg>',
 'be': '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.2 11.4c.9-.4 1.4-1.1 1.4-2.1C9.6 7.3 8.1 6.5 6 6.5H1v11h5.2c2.2 0 4.1-1 4.1-3.3 0-1.4-.7-2.5-2.1-2.8zM3.3 8.4h2.4c.9 0 1.7.2 1.7 1.2s-.6 1.3-1.5 1.3H3.3zm2.6 7.2H3.3v-3h2.7c1.1 0 1.8.4 1.8 1.5s-.8 1.5-1.9 1.5zM15 7.5h5.4v1.3H15zm2.8 2.1c-2.6 0-4.4 1.9-4.4 4.4 0 2.6 1.6 4.4 4.4 4.4 2.1 0 3.4-.9 4.1-2.8h-2.1c-.3.7-1.1 1-1.9 1-1.4 0-2.1-.8-2.1-2.1H22c.2-2.8-1.3-4.9-4.2-4.9zm-2 3.4c.1-1.1.8-1.8 1.9-1.8 1.2 0 1.8.7 1.9 1.8z"/></svg>',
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
    ('pocketly', 'Pocketly', 'Money app concept · Mobile', 'personal', '#E6F7EC', True, False, 'cov-pocketly'),
    ('share-catalogue', 'Share Catalogue', 'Shareable catalogue · Web & mobile', 'pro', '#F4EEE6', False, False, 'cov-share-catalogue'),
    ('banner-configuration', 'Banner Configuration', 'Banner publishing · ERP → app', 'pro', '#EEF1F7', False, False, 'cov-banner-configuration'),
    ('gamyam', 'TSRTC Gamyam', 'Bus app redesign · Mobile', 'personal', '#E7EEFC', True, False, 'cov-gamyam'),
    ('kfc', 'KFC Redesign', 'Website redesign concept', 'personal', '#FBE9E7', False, False, 'cov-kfc'),
    ('freshfarm', 'Fresh Farm', 'Organic store website', 'personal', '#EBF5E6', False, True, 'cov-freshfarm'),
]


def aurora():
    return ('<div class="aurora" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>'
            '<div class="grain" aria-hidden="true"></div>')


WORKED = ['ERP24K', 'My Jeweller 24K', 'Store 24K', 'Loans 24K', 'Digital Savings', 'Share Catalogue', 'Banner Configuration']
# photo tiles above the timeline: left %, top px, rotation, delay
TILES = [(4, 40, '-8deg', 0), (13, 110, '6deg', 1), (22, 20, '-4deg', 2), (31, 120, '7deg', 3), (40, 50, '-6deg', 4), (49, 130, '4deg', 5)]
# timeline points: x % along the line, y px from the top of the 430px box, label, sub, year, delay
POINTS = [(6, 350, 'B.Tech, ECE', 'Bharat Institute', '2021', 0), (40, 350, 'Graduated', 'B.Tech complete', '2025', 1),
          (60, 350, 'UI/UX Design Intern', 'Beetsl Soft Solutions', 'Aug 2025', 2), (88, 200, 'Product Designer', 'Cixcent Technologies', 'Feb 2026', 3)]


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
        cls = 'card reveal' + (' card--phone' if phone else '') + (' card--wide' if wide else '')
        cards += f'''
        <article class="{cls}" data-kind="{kind}">
          <a href="{CLASSIC}{key}.html" aria-label="{title} case study">
            {tag}
            <div class="card__media" style="background:{bg}"><img src="assets/img/{cover}.webp" alt="" loading="lazy" decoding="async"></div>
            <div class="card__body"><div><h3 class="card__title">{title}</h3><p class="card__sub">{sub}</p></div><span class="card__go">{I['arrow']}</span></div>
          </a>
        </article>'''

    worked = ''.join(f'<span>{w}</span>' for w in WORKED)
    tiles = ''.join(f'<span class="ptile" style="left:{x}%;top:{y}px;--r:{r};--d:{d}"><img src="assets/img/place-{d+1}.webp" alt="" loading="lazy"></span>' for x, y, r, d in TILES)
    points = ''
    for x, y, label, sub, year, d in POINTS:
        points += f'<span class="tdot" style="left:{x}%;top:{y}px;--d:{d}"></span>'
        points += f'<span class="tlabel" style="left:{x}%;top:{y - 58}px;--d:{d}">{label}<small>{sub}</small></span>'
        points += f'<span class="tyear" style="left:{x}%">{year}</span>' if y > 300 else f'<span class="tyear" style="left:{x}%;bottom:auto;top:{y + 16}px">{year}</span>'
    places = ''.join(f'<figure><img src="assets/img/place-{i}.webp" alt="" loading="lazy" decoding="async"></figure>' for i in range(1, 7))

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pranay · Product Designer</title>
  <meta name="description" content="Pranay Chowdary Puthumbaka, Product Designer for B2B SaaS, enterprise ERP and mobile apps.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Manrope:wght@500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/lenis.css">
  <link rel="stylesheet" href="assets/css/motion.css">
  <script>(function(){{var r=document.documentElement,c=null;try{{c=localStorage.getItem('pp2-calm')}}catch(e){{}}if(c!=='1'&&!matchMedia('(prefers-reduced-motion: reduce)').matches)r.classList.add('has-loader')}})();</script>
</head>
<body>
  <!-- Greeting loader: plays first, then the curtain lifts onto the site -->
  <div class="loader" id="loader" aria-hidden="true">
    <div class="loader__blobs"><i></i><i></i><i></i></div>
    <span class="loader__corner loader__corner--tl">Pranay Chowdary</span>
    <span class="loader__corner loader__corner--tr">Product Designer</span>
    <span class="loader__corner loader__corner--bl">Designing with AI</span>
    <span class="loader__corner loader__corner--br"><b data-count>000</b></span>
    <p class="loader__greet"><i class="loader__dot"></i><span data-greet>Hello</span></p>
    <div class="loader__welcome"><span>Welcome.</span></div>
    <button class="loader__skip" type="button" tabindex="-1">Skip intro &rarr;</button>
    <svg class="loader__curve" viewBox="0 0 100 10" preserveAspectRatio="none"><path d="M0 0 Q50 20 100 0 Z"/></svg>
  </div>
  <!-- Page-change curtain for project links -->
  <div class="curtain" aria-hidden="true"><svg class="curtain__curve" viewBox="0 0 100 10" preserveAspectRatio="none"><path d="M0 10 Q50 -10 100 10 Z"/></svg><span class="curtain__title"></span></div>
  <!-- Cursor label over project cards -->
  <div class="cursor-view" aria-hidden="true"><span>View case</span></div>
  <a class="sr-only" href="#about">Skip to content</a>

  <!-- Sticky glass top bar with scroll progress -->
  <header class="topbar glass">
    <div class="topbar__socials">
      <a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{I['in']}</a>
      <a href="{BEHANCE}" target="_blank" rel="noopener" aria-label="Behance">{I['be']}</a>
      <a href="mailto:{EMAIL}" aria-label="Email">{I['mail']}</a>
    </div>
    <a class="topbar__me" href="#top"><img src="assets/img/portrait.webp" alt=""><span>I'm Pranay Chowdary</span></a>
    <nav class="topbar__nav" aria-label="Sections">
      <a href="#about">About</a><a href="#process">Process</a><a href="#work">Work</a><a href="#contact">Contact</a>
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
          <div class="chat__log" aria-live="polite"></div>
          <div class="chat__chips"></div>
          <form class="chat__input" data-email="{EMAIL}">
            <input type="text" name="msg" placeholder="Say hi, it opens as an email" aria-label="Your message">
            <button type="submit" aria-label="Send"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M12 5l7 7-7 7"/></svg></button>
          </form>
        </aside>

        <div class="intro-card">
          <p class="intro-card__note">Complex in.<br>Simple out.</p>
          <img class="intro-card__sticker" src="assets/img/portrait.webp" alt="Pranay">
          <h1 class="sr-only" id="hero-title">Pranay Chowdary Puthumbaka, Product Designer</h1>
          <p class="line">I'm <mark>pranay</mark>, a <b>product designer</b> in <b>hyderabad</b> 💼</p>
          <p class="line">I went from <s>electronics engineering</s> → <b>product design</b> 🎓, because I kept asking why some products feel effortless.</p>
          <p class="line">These days I design an <b>enterprise ERP</b> <span class="sticker"><img src="assets/img/cover-digital-savings.webp" alt=""></span> for jewellery retail, its <b>customer and store apps</b> <span class="sticker sticker--phone"><img src="assets/img/cover-ds-app.webp" alt=""></span> and <b>fintech tools</b> at <b>Cixcent</b>.</p>
          <p class="line">Give me a messy workflow and a deadline, and <span class="pink">I'll make it simple.</span></p>
          <div class="worked" aria-label="Products I have worked on">
            <span class="worked__label">Worked on</span>
            <div class="worked__track">{worked}{worked}</div>
          </div>
          <span class="ball" aria-hidden="true"></span>
        </div>
      </div>
    </section>

    <!-- History timeline -->
    <section class="history" id="about" aria-labelledby="about-title">
      <p class="label reveal">About</p>
      <h2 class="history__title reveal" id="about-title" style="margin-top:10px"><span>a quick history</span> of how I got here.</h2>
      <div class="history__wrap">
        <div class="history__inner">
          {tiles}
          <svg class="history__svg" viewBox="0 0 1200 230" preserveAspectRatio="none" aria-hidden="true"><path d="M0 190 H760 C 900 190, 920 40, 1060 40 S 1140 40, 1200 40" pathLength="1"/></svg>
          {points}
        </div>
      </div>
      <div class="history__stats reveal">
        <div class="stat glass-card"><b>15+</b><span>ERP modules designed</span></div>
        <div class="stat glass-card"><b>200+</b><span>Loans 24K screens</span></div>
      </div>
    </section>

    <!-- How I work: halftone stamps on liquid blue -->
    <section class="ways" id="process" aria-labelledby="ways-title">
      {liquid()}
      <div class="ways__head"><p class="label">In 5 ways</p><h2 class="h-lg glass" id="ways-title" style="color:#fff;background:linear-gradient(135deg,rgba(255,255,255,.22),rgba(255,255,255,.06));border-color:rgba(255,255,255,.4)">How I work</h2></div>
      <div class="stamps">{stamps}
      </div>
    </section>

    <!-- Work: tabs + grid -->
    <section class="work bloom" id="work" aria-labelledby="work-title">
      <div class="work__top">
        <div><p class="label reveal">Selected projects</p><h2 class="h-lg reveal" id="work-title" style="margin-top:10px">All work, <span class="hl">some play.</span></h2></div>
        <div class="tabs glass" role="tablist" aria-label="Filter projects">
          <span class="tabs__pill" aria-hidden="true"></span>
          <button type="button" role="tab" aria-selected="true" data-filter="all">All</button>
          <button type="button" role="tab" aria-selected="false" data-filter="pro">Professional</button>
          <button type="button" role="tab" aria-selected="false" data-filter="personal">Personal</button>
        </div>
      </div>
      <div class="grid" style="grid-auto-flow: dense">{cards}
      </div>
    </section>

    <!-- Auto-scrolling photo band -->
    <section class="band" aria-labelledby="band-title">
      <div class="band__head"><div><p class="label">Off the clock</p><h2 class="h-md" id="band-title" style="margin-top:8px">Cricket on weekends, travel when I can.</h2></div></div>
      <div class="marquee" aria-hidden="true">{places}{places}</div>
    </section>

    <!-- Contact -->
    <section class="contact" id="contact" aria-labelledby="contact-title">
      <p class="label" style="color:var(--ink)">Contact</p>
      <h2 class="h-xl reveal" id="contact-title" style="margin-top:14px">Let's make complex <span class="hl">simple.</span></h2>
      <div class="contact__row reveal">
        <a class="btn btn--lime" href="mailto:{EMAIL}" style="background:#fff">{I['mail']} {EMAIL}</a>
        <a class="btn btn--lime" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn {I['arrow']}</a>
      </div>
      <div class="contact__base">
        <span>© 2026 Pranay Chowdary Puthumbaka</span>
        <span>Hyderabad · <span data-clock>IST</span></span>
        <a href="{CLASSIC}" target="_blank" rel="noopener">Classic version ↗</a>
      </div>
    </section>
  </main>

  <!-- Sticky bottom dock -->
  <nav class="dock glass" aria-label="Quick actions">
    <a class="dock__primary" href="{RESUME_DL}" target="_blank" rel="noopener">Resume {I['down']}</a>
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
