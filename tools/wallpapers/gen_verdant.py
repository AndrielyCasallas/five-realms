"""Verdant — fondo verde jade bio-circuito. Uso: python3 gen_verdant.py salida.png"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

random.seed(42)
W, H, S = 1920, 1080, 2
w, h = W * S, H * S
FONT = "/usr/share/fonts/TTF/JetBrainsMonoNerdFontMono-Bold.ttf"
P = lambda x, y: (x * S, y * S)
font = lambda sz: ImageFont.truetype(FONT, int(sz * S))
JADE, MINT, TEAL = (47, 191, 113), (143, 227, 176), (92, 200, 168)

# fondo: degradado de abajo (verde) hacia arriba (casi negro)
bg = Image.new("RGB", (w, h))
bd = ImageDraw.Draw(bg)
top, bot = (3, 10, 7), (10, 42, 28)
for y in range(h):
    t = (y / h) ** 1.6
    bd.line([(0, y), (w, y)], fill=tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3)))

layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)

# rejilla hexagonal tenue
R = 34
for row in range(-1, int(H / (R * 1.5)) + 2):
    for col in range(-1, int(W / (R * 1.732)) + 2):
        cx = col * R * 1.732 + (R * 0.866 if row % 2 else 0)
        cy = row * R * 1.5
        dist = math.hypot(cx - 960, cy - 1080) / 1300
        a = int(max(0, 40 * (1 - dist)))
        if a < 4:
            continue
        pts = [P(cx + R * math.cos(math.radians(60 * k + 30)), cy + R * math.sin(math.radians(60 * k + 30))) for k in range(6)]
        d.polygon(pts, outline=(*JADE, a))

# árbol fractal de circuitos que crece desde abajo
nodes = []
def branch(x, y, ang, length, depth):
    if depth == 0 or length < 12:
        nodes.append((x, y))
        return
    # tramo recto + giro a 45° (estilo pista de PCB)
    mid = length * random.uniform(0.45, 0.6)
    x1, y1 = x + mid * math.cos(ang), y + mid * math.sin(ang)
    snap = math.radians(round(math.degrees(ang) / 45) * 45)
    x2, y2 = x1 + (length - mid) * math.cos(snap), y1 + (length - mid) * math.sin(snap)
    a = int(70 + 150 * depth / 10)
    wd = max(1, depth * 0.55)
    d.line([P(x, y), P(x1, y1), P(x2, y2)], fill=(*JADE, a), width=int(wd * S), joint="curve")
    if depth % 3 == 0:
        nodes.append((x1, y1))
    spread = random.uniform(0.32, 0.55)
    branch(x2, y2, ang - spread, length * random.uniform(0.68, 0.8), depth - 1)
    branch(x2, y2, ang + spread, length * random.uniform(0.68, 0.8), depth - 1)
    if random.random() < 0.18:
        branch(x2, y2, ang + random.uniform(-0.1, 0.1), length * 0.55, depth - 2)
branch(960, 1090, -math.pi / 2, 230, 10)
# raíces
for k in range(9):
    x = 960 + (k - 4) * 26
    pts = [(x, 1080)]
    xx, yy = x, 1080
    for _ in range(3):
        xx += (k - 4) * random.uniform(25, 60); yy -= random.uniform(0, 8)
        pts.append((xx, yy))
    d.line([P(*p) for p in pts], fill=(*TEAL, 90), width=2 * S)

for x, y in nodes:
    r = random.choice([2.5, 3, 4])
    d.ellipse([*P(x - r, y - r), *P(x + r, y + r)], fill=(*MINT, 230))
    if random.random() < 0.25:
        d.ellipse([*P(x - r * 2.6, y - r * 2.6), *P(x + r * 2.6, y + r * 2.6)], outline=(*MINT, 120), width=S)

# anillo de escaneo detrás del árbol
cx, cy = 960, 470
for r, a, wd in [(360, 70, 1), (372, 140, 2), (430, 50, 1)]:
    d.ellipse([*P(cx - r, cy - r), *P(cx + r, cy + r)], outline=(*JADE, a), width=wd * S)
for s0 in range(0, 360, 30):
    d.arc([*P(cx - 400, cy - 400), *P(cx + 400, cy + 400)], s0 + 3, s0 + 20, fill=(*MINT, 110), width=3 * S)

# hojas de datos (partículas tipo binario cayendo hacia arriba)
f = font(12)
for _ in range(90):
    x, y = random.uniform(80, W - 80), random.uniform(60, H - 200)
    d.text(P(x, y), random.choice("01"), font=f, fill=(*JADE, random.randint(30, 90)))

# HUD
HC = (*JADE, 160)
def bracket(x, y, sx, sy, L=50):
    d.line([*P(x, y), *P(x + sx * L, y)], fill=HC, width=S)
    d.line([*P(x, y), *P(x, y + sy * L)], fill=HC, width=S)
bracket(40, 70, 1, 1); bracket(W - 40, 70, -1, 1); bracket(40, H - 40, 1, -1); bracket(W - 40, H - 40, -1, -1)
d.text(P(72, H - 150), "VERDANT", font=font(40), fill=(*MINT, 235))
d.text(P(74, H - 100), "JADE PROTOCOL  //  BIO-CIRCUIT GROWTH", font=font(13), fill=(*JADE, 210))
d.line([*P(72, H - 78), *P(460, H - 78)], fill=(*JADE, 150), width=S)
d.text(P(74, H - 70), "ROOT SYNC: OK    BRANCHES: 1024", font=font(13), fill=(*TEAL, 180))
for i, line in enumerate(["▸ PHOTOSYNTH ......... 98.2%", "▸ NODES .............. ONLINE",
                          "▸ CANOPY ............. EXPANDING", "▸ ECOSYSTEM .......... STABLE"]):
    d.text(P(W - 450, H - 170 + i * 24), line, font=font(13), fill=(*JADE, 180))

glow = layer.filter(ImageFilter.GaussianBlur(7 * S))
bg.paste(glow, (0, 0), glow)
bg.paste(layer, (0, 0), layer)

bg = bg.resize((W, H), Image.LANCZOS)
vig = Image.radial_gradient("L").resize((W, W)).crop((0, (W - H) // 2, W, (W - H) // 2 + H))
vig = vig.point(lambda v: 255 - min(255, int(max(0, v - 110) * 1.3)))
bg = ImageChops.multiply(bg, Image.merge("RGB", (vig, vig, vig)))
bg.save(sys.argv[1])
print("saved", sys.argv[1])
