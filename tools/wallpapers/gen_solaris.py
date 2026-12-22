"""Solaris — fondo amarillo/ámbar: eclipse + horizonte. Uso: python3 gen_solaris.py salida.png"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

random.seed(1977)
W, H, S = 1920, 1080, 2
w, h = W * S, H * S
FONT = "/usr/share/fonts/TTF/JetBrainsMonoNerdFontMono-Bold.ttf"
P = lambda x, y: (x * S, y * S)
font = lambda sz: ImageFont.truetype(FONT, int(sz * S))
GOLD, AMBER, PALE = (245, 196, 0), (255, 159, 28), (255, 224, 138)

HZ = 700  # línea del horizonte
bg = Image.new("RGB", (w, h))
bd = ImageDraw.Draw(bg)
for y in range(h):
    yy = y / S
    if yy < HZ:
        t = yy / HZ
        c = (int(12 + 50 * t ** 2), int(9 + 30 * t ** 2), int(4 + 4 * t))
    else:
        t = (yy - HZ) / (H - HZ)
        c = (int(30 * (1 - t) + 8), int(20 * (1 - t) + 6), 4)
    bd.line([(0, y), (w, y)], fill=c)

cx, cy, R = 960, 400, 190

# corona difusa
glow = Image.new("RGB", (w, h), 0)
gd = ImageDraw.Draw(glow)
gd.ellipse([*P(cx - R * 1.9, cy - R * 1.9), *P(cx + R * 1.9, cy + R * 1.9)], fill=(120, 70, 0))
glow = glow.filter(ImageFilter.GaussianBlur(90 * S))
bg = ImageChops.add(bg, glow)

# rayos de la corona
rays = Image.new("L", (w, h), 0)
rd = ImageDraw.Draw(rays)
for i in range(180):
    a = math.radians(i * 2 + random.uniform(-0.6, 0.6))
    L = R + random.uniform(30, 260) * (1.4 if i % 9 == 0 else 1)
    rd.line([*P(cx + R * math.cos(a), cy + R * math.sin(a)), *P(cx + L * math.cos(a), cy + L * math.sin(a))],
            fill=random.randint(40, 120), width=int(random.uniform(1, 2.5) * S))
rays = rays.filter(ImageFilter.GaussianBlur(3 * S))
bg = Image.composite(Image.new("RGB", (w, h), AMBER), bg, rays)

layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)

# anillo de fuego + disco negro (eclipse)
d.ellipse([*P(cx - R - 6, cy - R - 6), *P(cx + R + 6, cy + R + 6)], fill=(*PALE, 255))
d.ellipse([*P(cx - R, cy - R), *P(cx + R, cy + R)], fill=(10, 7, 2, 255))

# HUD de anillos
for r, a, wd in [(R + 40, 170, 2), (R + 52, 70, 1), (R + 110, 120, 1), (R + 180, 50, 1)]:
    d.ellipse([*P(cx - r, cy - r), *P(cx + r, cy + r)], outline=(*GOLD, a), width=wd * S)
for s0 in range(0, 360, 60):
    d.arc([*P(cx - R - 80, cy - R - 80), *P(cx + R + 80, cy + R + 80)], s0 + 6, s0 + 44, fill=(*GOLD, 170), width=4 * S)
for i in range(120):
    a = math.radians(i * 3)
    r1, r2 = R + 110, R + 110 + (14 if i % 10 == 0 else 5)
    d.line([*P(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), *P(cx + r2 * math.cos(a), cy + r2 * math.sin(a))], fill=(*GOLD, 140), width=S)
# hexágono alrededor
hx = [P(cx + (R + 150) * math.cos(math.radians(60 * k + 30)), cy + (R + 150) * math.sin(math.radians(60 * k + 30))) for k in range(6)]
d.polygon(hx, outline=(*AMBER, 60))

# rejilla en perspectiva (suelo)
VPx, VPy = cx, HZ
for i in range(-24, 25):
    x_bottom = cx + i * 120
    d.line([*P(VPx + i * 6, VPy), *P(x_bottom, H + 40)], fill=(*AMBER, 70), width=S)
y = HZ + 4
step = 6
while y < H:
    a = int(40 + 120 * (y - HZ) / (H - HZ))
    d.line([*P(0, y), *P(W, y)], fill=(*AMBER, a), width=S)
    step *= 1.28
    y += step
d.line([*P(0, HZ), *P(W, HZ)], fill=(*PALE, 200), width=2 * S)

# silueta de ciudad / montañas en el horizonte
pts = [(0, HZ)]
x = 0
while x < W:
    x += random.uniform(14, 40)
    hgt = random.choice([random.uniform(6, 30), random.uniform(25, 70)]) if abs(x - cx) > 260 else random.uniform(4, 14)
    pts += [(x, HZ - hgt), (x + random.uniform(10, 30), HZ - hgt)]
pts += [(W, HZ)]
d.polygon([P(*p) for p in pts], fill=(14, 10, 3, 255))

# HUD
HC = (*GOLD, 170)
def bracket(x, y, sx, sy, L=50):
    d.line([*P(x, y), *P(x + sx * L, y)], fill=HC, width=S)
    d.line([*P(x, y), *P(x, y + sy * L)], fill=HC, width=S)
bracket(40, 70, 1, 1); bracket(W - 40, 70, -1, 1); bracket(40, H - 40, 1, -1); bracket(W - 40, H - 40, -1, -1)
d.text(P(72, H - 150), "SOLARIS", font=font(40), fill=(*GOLD, 240))
d.text(P(74, H - 100), "AMBER CORE  //  ECLIPSE PROTOCOL", font=font(13), fill=(*PALE, 210))
d.line([*P(72, H - 78), *P(430, H - 78)], fill=(*GOLD, 150), width=S)
d.text(P(74, H - 70), "CORONA: 5778K    FLUX: NOMINAL", font=font(13), fill=(*AMBER, 190))
for i, line in enumerate(["◆ SOLAR ARRAY ........ 100%", "◆ ECLIPSE ............ TOTAL",
                          "◆ HORIZON ............ LOCKED", "◆ CORE TEMP .......... STABLE"]):
    d.text(P(W - 440, H - 170 + i * 24), line, font=font(13), fill=(*GOLD, 190))

soft = layer.filter(ImageFilter.GaussianBlur(5 * S))
bg.paste(soft, (0, 0), soft)
bg.paste(layer, (0, 0), layer)

bg = bg.resize((W, H), Image.LANCZOS)
vig = Image.radial_gradient("L").resize((W, W)).crop((0, (W - H) // 2, W, (W - H) // 2 + H))
vig = vig.point(lambda v: 255 - min(255, int(max(0, v - 110) * 1.3)))
bg = ImageChops.multiply(bg, Image.merge("RGB", (vig, vig, vig)))
bg.save(sys.argv[1])
print("saved", sys.argv[1])
