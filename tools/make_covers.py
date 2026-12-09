"""Builds the sharper project covers for the motion site from the original screens."""
from PIL import Image, ImageDraw, ImageFilter
P = 'assets/images/projects/'
OUT = 'motion/assets/img/'

def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), r, fill=255)
    o = Image.new('RGBA', im.size); o.paste(im.convert('RGB'), (0, 0), m); return o

def shadow(canvas, box, r, blur=40, alpha=70, dy=24):
    sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + dy, box[2], box[3] + dy), r, fill=(20, 24, 90, alpha))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))

def browser(shot, w):
    h = int(shot.height * w / shot.width)
    bar = 44; win = Image.new('RGB', (w, h + bar), '#fff'); d = ImageDraw.Draw(win)
    d.rectangle((0, 0, w, bar), fill='#F1F2F7')
    for i, c in enumerate(['#FF6159', '#FFBD2E', '#28C941']): d.ellipse((20 + i * 24, 16, 32 + i * 24, 28), fill=c)
    d.rounded_rectangle((120, 11, w - 120, 33), 11, fill='#fff')
    win.paste(shot.convert('RGB').resize((w, h), Image.LANCZOS), (0, bar)); return rounded(win, 18)

def phone(shot, w):
    h = int(w * 2.05); s = shot.convert('RGB'); s = s.resize((w - 20, int(s.height * (w - 20) / s.width)), Image.LANCZOS).crop((0, 0, w - 20, h - 20))
    body = Image.new('RGB', (w, h), '#14162B'); body.paste(rounded(s, 34), (10, 10), rounded(s, 34)); return rounded(body, 44)

def desktop_cover(name, src, crop, size, bg, mini=None):
    W, H = size; c = Image.new('RGBA', size, bg)
    shot = Image.open(P + src); shot = shot.crop(crop) if crop else shot
    win = browser(shot, int(W * .84)); x = int(W * .08); y = int(H * .1)
    shadow(c, (x, y, x + win.width, y + win.height), 18); c.alpha_composite(win, (x, y))
    if mini:
        ph = phone(Image.open(P + mini), int(W * .17)); px = W - ph.width - int(W * .04); py = H - ph.height + int(H * .12)
        shadow(c, (px, py, px + ph.width, py + ph.height), 44, alpha=90); c.alpha_composite(ph, (px, py))
    c.convert('RGB').save(OUT + name + '.webp', quality=88)

def phones_cover(name, srcs, size, bg):
    W, H = size; c = Image.new('RGBA', size, bg); pw = int(W * .34); gap = int(W * .06); x0 = (W - 2 * pw - gap) // 2
    for i, s in enumerate(srcs):
        ph = phone(Image.open(P + s), pw); x = x0 + i * (pw + gap); y = int(H * .1) + (int(H * .08) if i else 0)
        shadow(c, (x, y, x + ph.width, y + ph.height), 44, alpha=90); c.alpha_composite(ph, (x, y))
    c.convert('RGB').save(OUT + name + '.webp', quality=88)

N, WD = (1250, 1000), (1900, 900)
desktop_cover('cov-digital-savings', 'digital-savings/request-completed.webp', (0, 0, 1800, 1000), WD, '#E3E6FF', 'digital-savings/app-redeem-step1.webp')
desktop_cover('cov-share-catalogue', 'share-catalogue/product-detail-1.webp', (170, 0, 1650, 1013), N, '#F4EEE6')
desktop_cover('cov-banner-configuration', 'banner-config/add-banner-scheduled.webp', (600, 0, 1800, 997), N, '#E9EDF7')
desktop_cover('cov-kfc', 'kfc/cur-top.webp', (130, 0, 1614, 1184), N, '#FBE4E1')
desktop_cover('cov-freshfarm', 'freshfarm/web-shop.webp', (150, 520, 1810, 1720), WD, '#E6F3E0')
phones_cover('cov-pocketly', ['pocketly/dashboard.webp', 'pocketly/category-food.webp'], N, '#DDF3E4')
phones_cover('cov-gamyam', ['gamyam/home.webp', 'gamyam/ticket-qr.webp'], N, '#E2EAFC')
print('covers ok')
