"""Tokyo Night — Tokio de noche en azul/lila. Uso: python3 gen_tokyo.py salida.png"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

random.seed(2077)
W, H, S = 1920, 1080, 2
w, h = W * S, H * S
FONT = "/usr/share/fonts/TTF/JetBrainsMonoNerdFontMono-Bold.ttf"
CJK = "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc"
P = lambda x, y: (x * S, y * S)
font = lambda sz: ImageFont.truetype(FONT, int(sz * S))
def cjk(sz):
    try:
        return ImageFont.truetype(CJK, int(sz * S))
    except OSError:
        return font(sz)

BLUE, LILA, CYAN, PINK = (122, 162, 247), (187, 154, 247), (125, 207, 255), (247, 118, 142)
NAVY, DEEP = (26, 27, 38), (22, 22, 30)

# cielo: degradado azul noche → lila en el horizonte
HZ = 760
bg = Image.new("RGB", (w, h))
bd = ImageDraw.Draw(bg)
for y in range(h):
    yy = y / S
    t = min(1, yy / HZ)
    top, bot = (13, 14, 24), (58, 44, 92)
    c = tuple(int(top[i] * (1 - t ** 1.8) + bot[i] * t ** 1.8) for i in range(3))
    if yy > HZ:
        c = (16, 16, 26)
    bd.line([(0, y), (w, y)], fill=c)

# estrellas
for _ in range(220):
    x, y = random.uniform(0, W), random.uniform(0, 420)
    r = random.choice([0.5, 0.7, 1.0])
    k = random.uniform(0.3, 0.9)
    bd.ellipse([*P(x - r, y - r), *P(x + r, y + r)], fill=tuple(int(v * k) for v in (200, 210, 255)))

# luna
mx, my, mr = 1480, 210, 70
glow = Image.new("RGB", (w, h), 0)
ImageDraw.Draw(glow).ellipse([*P(mx - mr * 3, my - mr * 3), *P(mx + mr * 3, my + mr * 3)], fill=(50, 50, 90))
glow = glow.filter(ImageFilter.GaussianBlur(80 * S))
bg = ImageChops.add(bg, glow)
bd = ImageDraw.Draw(bg)
moon = Image.new("L", (w, h), 0)
md = ImageDraw.Draw(moon)
md.ellipse([*P(mx - mr, my - mr), *P(mx + mr, my + mr)], fill=255)
md.ellipse([*P(mx - mr + 30, my - mr - 12), *P(mx + mr + 30, my + mr - 12)], fill=0)  # creciente
moon = moon.filter(ImageFilter.GaussianBlur(1.2 * S))
bg = Image.composite(Image.new("RGB", (w, h), (220, 226, 255)), bg, moon)
bd = ImageDraw.Draw(bg)

# resplandor de la ciudad en el horizonte
cg = Image.new("RGB", (w, h), 0)
ImageDraw.Draw(cg).rectangle([*P(0, HZ - 120), *P(W, HZ + 30)], fill=(70, 50, 120))
cg = cg.filter(ImageFilter.GaussianBlur(70 * S))
bg = ImageChops.add(bg, cg)

layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)

def windows(x0, y0, x1, y1, dens=0.35):
    for wy in range(int(y0) + 10, int(y1) - 6, 14):
        for wx in range(int(x0) + 6, int(x1) - 6, 10):
            if random.random() < dens:
                col = random.choice([BLUE, LILA, CYAN, (224, 175, 104), (192, 202, 245)])
                a = random.randint(90, 220)
                d.rectangle([*P(wx, wy), *P(wx + 4, wy + 6)], fill=(*col, a))

# capa lejana de edificios
x = -20
while x < W:
    bw = random.uniform(40, 90); bh = random.uniform(80, 220)
    d.rectangle([*P(x, HZ - bh), *P(x + bw, HZ)], fill=(30, 28, 52, 255))
    windows(x, HZ - bh, x + bw, HZ, 0.12)
    x += bw + random.uniform(2, 8)

# torre de Tokio estilizada (celosía)
tx, tb, tt = 560, HZ, 230
def tower_x(y, side):
    t = (tb - y) / (tb - tt)
    half = 120 * (1 - t) ** 1.6 + 6
    return tx + side * half
pts_l = [(tower_x(y, -1), y) for y in range(int(tb), int(tt), -10)]
pts_r = [(tower_x(y, 1), y) for y in range(int(tb), int(tt), -10)]
d.polygon([P(*p) for p in pts_l + pts_r[::-1]], fill=(20, 18, 34, 255))
for i in range(len(pts_l) - 1):
    a, b = pts_l[i], pts_r[i + 1]
    c, e = pts_r[i], pts_l[i + 1]
    d.line([P(*a), P(*b)], fill=(*PINK, 110), width=S)
    d.line([P(*c), P(*e)], fill=(*PINK, 110), width=S)
d.line([P(*p) for p in pts_l], fill=(*PINK, 200), width=2 * S)
d.line([P(*p) for p in pts_r], fill=(*PINK, 200), width=2 * S)
for yy in (HZ - 150, HZ - 330):  # observatorios
    x0, x1 = tower_x(yy, -1) - 14, tower_x(yy, 1) + 14
    d.rectangle([*P(x0, yy - 18), *P(x1, yy)], fill=(30, 26, 50, 255), outline=(*PINK, 220), width=2 * S)
    for wx in range(int(x0) + 6, int(x1) - 4, 9):
        d.rectangle([*P(wx, yy - 12), *P(wx + 4, yy - 6)], fill=(*CYAN, 200))
d.line([*P(tx, tt), *P(tx, tt - 70)], fill=(*PINK, 230), width=2 * S)
d.ellipse([*P(tx - 4, tt - 76), *P(tx + 4, tt - 68)], fill=(255, 90, 110, 255))

# capa cercana de rascacielos con carteles
signs = ["東京", "夜", "ラーメン", "電気", "未来", "銀座", "渋谷", "新宿"]
x = -10
while x < W:
    bw = random.uniform(70, 150); bh = random.uniform(150, 420)
    if 480 < x < 640:
        bh = random.uniform(60, 120)  # dejar ver la torre
    top = HZ + 40 - bh
    d.rectangle([*P(x, top), *P(x + bw, HZ + 40)], fill=(18, 18, 30, 255))
    d.line([*P(x, top), *P(x + bw, top)], fill=(*BLUE, 120), width=S)
    windows(x, top, x + bw, HZ + 40, 0.3)
    if random.random() < 0.45 and bh > 200:
        txt = random.choice(signs)
        col = random.choice([BLUE, LILA, CYAN, PINK])
        sx = x + bw - 26; sy = top + 30
        f = cjk(18)
        d.rectangle([*P(sx - 4, sy - 6), *P(sx + 26, sy + 24 * len(txt) + 4)], fill=(10, 10, 20, 255), outline=(*col, 230), width=2 * S)
        for k, ch in enumerate(txt):
            d.text(P(sx + 11, sy + 10 + k * 24), ch, font=f, fill=(*col, 255), anchor="mm")
    if random.random() < 0.3:
        d.rectangle([*P(x + bw / 2 - 1, top - 30), *P(x + bw / 2 + 1, top)], fill=(40, 40, 60, 255))
        d.ellipse([*P(x + bw / 2 - 3, top - 34), *P(x + bw / 2 + 3, top - 28)], fill=(255, 80, 100, 255))
    x += bw + random.uniform(4, 14)

# calle mojada: reflejos
street_top = HZ + 40
d.rectangle([*P(0, street_top), *P(W, H)], fill=(14, 14, 24, 255))
for _ in range(160):
    x = random.uniform(0, W)
    col = random.choice([BLUE, LILA, CYAN, PINK])
    L = random.uniform(20, 140)
    y = street_top + random.uniform(4, 90)
    d.line([*P(x, y), *P(x, y + L)], fill=(*col, random.randint(20, 70)), width=int(random.uniform(1, 4) * S))

glow2 = layer.filter(ImageFilter.GaussianBlur(6 * S))
bg.paste(glow2, (0, 0), glow2)
bg.paste(layer, (0, 0), layer)

# lluvia
rain = Image.new("RGBA", (w, h), (0, 0, 0, 0))
rd = ImageDraw.Draw(rain)
for _ in range(700):
    x, y = random.uniform(-100, W), random.uniform(-50, H)
    L = random.uniform(14, 34)
    rd.line([*P(x, y), *P(x + L * 0.25, y + L)], fill=(170, 190, 255, random.randint(25, 70)), width=S)
bg.paste(rain, (0, 0), rain)

# HUD / tipografía
hud = Image.new("RGBA", (w, h), (0, 0, 0, 0))
hd = ImageDraw.Draw(hud)
HC = (*BLUE, 170)
def bracket(x, y, sx, sy, L=50):
    hd.line([*P(x, y), *P(x + sx * L, y)], fill=HC, width=S)
    hd.line([*P(x, y), *P(x, y + sy * L)], fill=HC, width=S)
bracket(40, 70, 1, 1); bracket(W - 40, 70, -1, 1); bracket(40, H - 40, 1, -1); bracket(W - 40, H - 40, -1, -1)
hd.text(P(72, 100), "東京", font=cjk(64), fill=(*LILA, 230))
hd.text(P(76, 190), "TOKYO NIGHT", font=font(28), fill=(*BLUE, 240))
hd.text(P(78, 230), "35.6762° N  ·  139.6503° E", font=font(13), fill=(*CYAN, 190))
hd.line([*P(76, 255), *P(400, 255)], fill=(*BLUE, 150), width=S)
hd.text(P(78, 264), "LOCAL TIME 02:47   ·   RAIN 92%", font=font(13), fill=(192, 202, 245, 170))
hglow = hud.filter(ImageFilter.GaussianBlur(4 * S))
bg.paste(hglow, (0, 0), hglow)
bg.paste(hud, (0, 0), hud)

bg = bg.resize((W, H), Image.LANCZOS)
vig = Image.radial_gradient("L").resize((W, W)).crop((0, (W - H) // 2, W, (W - H) // 2 + H))
vig = vig.point(lambda v: 255 - min(255, int(max(0, v - 120) * 1.2)))
bg = ImageChops.multiply(bg, Image.merge("RGB", (vig, vig, vig)))
bg.save(sys.argv[1])
print("saved", sys.argv[1])
