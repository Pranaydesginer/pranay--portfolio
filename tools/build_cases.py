"""Build the motion-site case studies from the classic case-study pages.

The content (text, images, layouts) is taken as-is from the classic pages,
so the two sites never drift apart. Only the shell changes: the motion
top bar, palette and type (via cs-motion.css) and a motion-style footer.

Run from the repo root:  python3 tools/build_cases.py
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'motion'
CASES = ['digital-savings', 'share-catalogue', 'banner-configuration',
         'pocketly', 'gamyam', 'kfc', 'freshfarm']

EMAIL = 'pranaydesigner03@gmail.com'
PHONE = '+91 86889 52435'
TEL = 'tel:+918688952435'
LINKEDIN = 'https://www.linkedin.com/in/pranay-chowdary-puthumbaka-728284301/'
BEHANCE = 'https://www.behance.net/pranayputhumb'
RESUME = 'https://drive.google.com/file/d/1-sXQrkiLeYeNuJlTmqNlxeFol_ezvRS1/view?usp=sharing'

ARROW = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>')
BACK = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>')
DOWN = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v13M6 11l6 6 6-6"/><path d="M5 20h14"/></svg>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' "
           "height='64' rx='16' fill='%234C54DE'/%3E%3Ctext x='32' y='44' font-family='Arial,sans-serif' font-size='34' "
           "font-weight='700' text-anchor='middle' fill='%23E4F98C'%3EP%3C/text%3E%3C/svg%3E")


def grab(pattern, text, flags=re.S):
    m = re.search(pattern, text, flags)
    if not m:
        raise SystemExit(f'pattern not found: {pattern}')
    return m.group(1)


def relink(html):
    # Classic page links -> motion site
    html = re.sub(r'href="projects\.html(#[^"]*)?"', 'href="index.html#work"', html)
    html = re.sub(r'href="about\.html(#[^"]*)?"', 'href="index.html#top"', html)
    html = html.replace('href="index.html"', 'href="index.html#top"')
    html = html.replace('</span> All projects</a>', '</span> All work</a>')
    html = html.replace('>All projects</a>', '>All work</a>')
    return html


def page(slug):
    src = (ROOT / f'{slug}.html').read_text(encoding='utf-8')
    title = grab(r'<title>(.*?)</title>', src)
    desc = grab(r'<meta name="description" content="(.*?)">', src)
    main_cls = grab(r'<main class="(frame cs[^"]*)">', src)
    main = grab(r'<main class="frame cs[^"]*">(.*?)</main>', src)
    main = relink(main)
    # the top bar and footer already link back to all work; the middle pill only crowded the prev/next cards
    main = re.sub(r'\s*<a class="pn__all"[^>]*>.*?</a>', '', main)
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#4C54DE">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <link rel="icon" href="{FAVICON}">
  <script>document.documentElement.classList.add('js','nav-in','welcomed');try{{if(sessionStorage.getItem('pp2-curtain')){{sessionStorage.removeItem('pp2-curtain');if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('from-home')}}}}catch(e){{}}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;600;700&amp;family=Inter:wght@300;400;500;600;700&amp;family=Manrope:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/cs-base.css">
  <link rel="stylesheet" href="assets/css/cs-motion.css">
</head>
<body class="csm">
  <a class="csm-skip" href="#cs-title">Skip to content</a>
  <header class="csm-top">
    <a class="csm-top__back" href="index.html#work">{BACK}<span>All work</span></a>
    <a class="csm-top__me" href="index.html#top"><img src="assets/img/portrait.webp" alt=""><span>Pranay Chowdary</span></a>
    <nav class="csm-top__nav" aria-label="Site">
      <a href="index.html#process">Process</a><a href="index.html#contact">Contact</a>
      <a class="csm-top__cta" href="{RESUME}" target="_blank" rel="noopener">Resume {ARROW}</a>
    </nav>
    <span class="csm-top__progress" aria-hidden="true"><i></i></span>
  </header>

  <main class="{main_cls}">{main}</main>

  <footer class="csm-foot">
    <div class="csm-foot__inner">
      <p class="csm-foot__kicker">liked this one?</p>
      <h2 class="csm-foot__title">Let's make complex things <span class="scrib">simple<svg class="scrib__line" viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path d="M4 15C46 7 104 5 196 10"/><path d="M22 20C74 14 128 14 178 17"/></svg></span>.</h2>
      <div class="csm-foot__actions">
        <a class="csm-btn csm-btn--lime" href="mailto:{EMAIL}">Say hi at {EMAIL}</a>
        <a class="csm-btn" href="{TEL}" aria-label="Call Pranay on {PHONE}">Call {PHONE}</a>
        <a class="csm-btn" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn {ARROW}</a>
        <a class="csm-btn" href="{BEHANCE}" target="_blank" rel="noopener">Behance {ARROW}</a>
      </div>
      <div class="csm-foot__row">
        <a href="index.html#work">{BACK} Back to all work</a>
        <span>© 2026 Pranay Chowdary · Hyderabad</span>
      </div>
    </div>
  </footer>

  <script src="assets/js/cs-base.js"></script>
  <script src="assets/js/cs-motion.js"></script>
</body>
</html>
'''


def main():
    # Shared base styles/behaviour from the classic site (layouts of every case-study block)
    (OUT / 'assets/css').mkdir(parents=True, exist_ok=True)
    (OUT / 'assets/js').mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / 'assets/css/styles.css', OUT / 'assets/css/cs-base.css')
    shutil.copyfile(ROOT / 'assets/js/main.js', OUT / 'assets/js/cs-base.js')
    used = set()
    for slug in CASES:
        html = page(slug)
        (OUT / f'{slug}.html').write_text(html, encoding='utf-8')
        used.update(re.findall(r'(?:src|href|poster)="(assets/images/[^"]+)"', html))
        print('built', f'motion/{slug}.html')
    for rel in sorted(used):
        dst = OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dst)
    print(len(used), 'images copied')


if __name__ == '__main__':
    main()
