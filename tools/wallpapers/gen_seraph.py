"""Seraph — fondo morado 'tech divino' (sin neón). Uso: python3 seraph.py salida.png"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

random.seed(777)
W, H = 1920, 1080
S = 2
w, h = W * S, H * S
FONT = "/usr/share/fonts/TTF/JetBrainsMonoNerdFontMono-Bold.ttf"
P = lambda x, y: (x * S, y * S)
font = lambda sz: ImageFont.truetype(FONT, int(sz * S))

LAV = (165, 143, 214)
GOLD = (207, 181, 122)
DEEP = (110, 79, 168)

# ---------- fondo: degradado vertical profundo ----------
top, bot = (30, 20, 52), (8, 5, 14)
bg = Image.new("RGB", (w, h))
bd = ImageDraw.Draw(bg)
for y in range(h):
    t = y / h
    bd.line([(0, y), (w, y)], fill=tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3)))

cx, cy = 960, 430

# luz central suave (no neón: amplia, tenue)
lg = Image.new("RGB", (w, h), 0)
ImageDraw.Draw(lg).ellipse([*P(cx - 520, cy - 520), *P(cx + 520, cy + 520)], fill=(60, 42, 96))
lg = lg.filter(ImageFilter.GaussianBlur(200 * S))
bg = ImageChops.add(bg, lg)

# rayos de luz desde arriba
rays = Image.new("L", (w, h), 0)
rd = ImageDraw.Draw(rays)
for i in range(14):
    a = math.radians(-90 + random.uniform(-38, 38))
    spread = math.radians(random.uniform(1.2, 3.5))
    L = 1500
    p0 = P(cx, cy)
    p1 = P(cx + L * math.cos(a - spread), cy - L * abs(math.sin(a - spread)) * -1 + 0)
    p2 = P(cx + L * math.cos(a + spread), cy - L * abs(math.sin(a + spread)) * -1 + 0)
    # rayos hacia abajo y afuera
    rd.polygon([p0, P(cx + L * math.cos(a - spread), cy + L * math.sin(-a + spread)),
                P(cx + L * math.cos(a + spread), cy + L * math.sin(-a - spread))], fill=random.randint(14, 30))
rays = rays.filter(ImageFilter.GaussianBlur(30 * S))
bg = Image.composite(Image.new("RGB", (w, h), (190, 170, 230)), bg, rays)

layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)

def ring(r, col, a, wd=1, start=0, end=360):
    box = [*P(cx - r, cy - r), *P(cx + r, cy + r)]
    if end - start >= 360:
        d.ellipse(box, outline=(*col, a), width=int(wd * S))
    else:
        d.arc(box, start, end, fill=(*col, a), width=int(wd * S))

# ---------- flor de la vida (tenue) ----------
R = 62
pts = [(0, 0)]
for k in range(1, 4):
    for i in range(6):
        for j in range(k):
            a1 = math.radians(60 * i); a2 = math.radians(60 * (i + 2))
            x = k * R * math.cos(a1) + j * R * math.cos(a2)
            y = k * R * math.sin(a1) + j * R * math.sin(a2)
            pts.append((x, y))
for x, y in pts:
    if math.hypot(x, y) <= 3 * R + 1:
        d.ellipse([*P(cx + x - R, cy + y - R), *P(cx + x + R, cy + y + R)], outline=(*LAV, 34), width=S)

# ---------- cubo de metatrón ----------
nodes = [(0, 0)] + [(2 * R * math.cos(math.radians(60 * i + 30)), 2 * R * math.sin(math.radians(60 * i + 30))) for i in range(6)] \
        + [(4 * R * math.cos(math.radians(60 * i + 30)), 4 * R * math.sin(math.radians(60 * i + 30))) for i in range(6)]
for i in range(len(nodes)):
    for j in range(i + 1, len(nodes)):
        d.line([*P(cx + nodes[i][0], cy + nodes[i][1]), *P(cx + nodes[j][0], cy + nodes[j][1])], fill=(*LAV, 26), width=S)
for x, y in nodes:
    d.ellipse([*P(cx + x - 4, cy + y - 4), *P(cx + x + 4, cy + y + 4)], fill=(*GOLD, 160))

# ---------- halo: anillos técnicos ----------
ring(300, GOLD, 200, 2.2)
ring(292, GOLD, 90, 1)
ring(340, LAV, 120, 1)
for s0 in range(0, 360, 45):  # arcos segmentados
    ring(370, LAV, 150, 3, s0 + 4, s0 + 32)
ring(410, LAV, 55, 1)
ring(250, LAV, 70, 1)
for i in range(180):  # marcas
    a = math.radians(i * 2)
    r1 = 300; r2 = 300 + (16 if i % 15 == 0 else 7 if i % 5 == 0 else 3)
    d.line([*P(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), *P(cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
           fill=(*GOLD, 170 if i % 5 == 0 else 90), width=S)
# texto en el anillo
txt = "  SANCTUS  ·  SANCTUS  ·  SANCTUS  ·  DIVINE SYSTEM v7.77  ·  LUX EX MACHINA  ·"
f = font(14)
rr = 322
for i, ch in enumerate(txt):
    ang = -90 + i * 360 / len(txt)
    tile = Image.new("RGBA", (36 * S, 36 * S), (0, 0, 0, 0))
    ImageDraw.Draw(tile).text((18 * S, 18 * S), ch, font=f, fill=(*GOLD, 190), anchor="mm")
    tile = tile.rotate(-(ang + 90), resample=Image.BICUBIC)
    x = cx + rr * math.cos(math.radians(ang)); y = cy + rr * math.sin(math.radians(ang))
    layer.alpha_composite(tile, (int(x * S - 18 * S), int(y * S - 18 * S)))

# ---------- alas geométricas ----------
def wing(sign):
    base = (cx + sign * 230, cy + 40)
    for k in range(16):
        t = k / 15
        ang = math.radians(200 - t * 95) if sign < 0 else math.radians(-20 + t * 95)
        ang = math.radians(180) - ang if sign < 0 else ang
        L = 260 + 420 * math.sin(math.pi * (0.15 + 0.7 * t)) * (1 - 0.35 * t)
        # pluma: línea + rombo final
        ex = base[0] + sign * L * math.cos(math.radians(-15 - t * 70)) * 1.0
        ey = base[1] - L * math.sin(math.radians(-15 - t * 70)) * -1.0
        ey = base[1] - (L * 0.55) * math.sin(math.radians(25 - t * 95))
        a = 70 + int(80 * (1 - abs(t - 0.5) * 2))
        d.line([*P(*base), *P(ex, ey)], fill=(*LAV, a), width=int(1.4 * S))
        mx_, my_ = base[0] + (ex - base[0]) * 0.72, base[1] + (ey - base[1]) * 0.72
        d.line([*P(mx_, my_), *P(ex + sign * 30, ey + 18)], fill=(*LAV, a // 2), width=S)
        r = 5
        d.polygon([P(ex, ey - r), P(ex + r, ey), P(ex, ey + r), P(ex - r, ey)], fill=(*GOLD, 200))
wing(-1); wing(1)

# ---------- circuitos que bajan del halo ----------
for i in range(34):
    side = random.choice([-1, 1])
    x = cx + side * random.uniform(30, 330)
    y = cy + math.sqrt(max(0, 300 ** 2 - (x - cx) ** 2)) + 8
    pts_ = [(x, y)]
    for _ in range(random.randint(3, 6)):
        if random.random() < 0.55:
            y += random.uniform(40, 120)
        else:
            dx = side * random.uniform(30, 120)
            x += dx; y += abs(dx)  # diagonal 45°
        pts_.append((x, y))
    a = random.randint(45, 110)
    d.line([P(*p) for p in pts_], fill=(*LAV, a), width=int(1.3 * S), joint="curve")
    ex, ey = pts_[-1]
    d.ellipse([*P(ex - 4, ey - 4), *P(ex + 4, ey + 4)], outline=(*GOLD, a + 60), width=S)

# ---------- núcleo: rombo / estrella ----------
for r, a in [(46, 220), (30, 150)]:
    d.polygon([P(cx, cy - r * 1.5), P(cx + r, cy), P(cx, cy + r * 1.5), P(cx - r, cy)], outline=(*GOLD, a), width=int(2 * S))
d.polygon([P(cx, cy - 22), P(cx + 13, cy), P(cx, cy + 22), P(cx - 13, cy)], fill=(*GOLD, 230))

# ---------- HUD discreto ----------
HC = (*LAV, 150)
def bracket(x, y, sx, sy, L=50):
    d.line([*P(x, y), *P(x + sx * L, y)], fill=HC, width=S)
    d.line([*P(x, y), *P(x, y + sy * L)], fill=HC, width=S)
bracket(40, 70, 1, 1); bracket(W - 40, 70, -1, 1); bracket(40, H - 40, 1, -1); bracket(W - 40, H - 40, -1, -1)
d.text(P(72, H - 150), "SERAPH", font=font(40), fill=(*GOLD, 230))
d.text(P(74, H - 100), "DIVINE SYSTEM  //  SIX-WINGED PROTOCOL", font=font(13), fill=(*LAV, 200))
d.line([*P(72, H - 78), *P(440, H - 78)], fill=(*GOLD, 140), width=S)
d.text(P(74, H - 70), "GRACE: 100%    HALO SYNC: STABLE", font=font(13), fill=(*LAV, 170))
for i, line in enumerate(["◇ CHOIR NODES ........ 7/7", "◇ LIGHT FLUX ......... NOMINAL",
                          "◇ SANCTUM ............ SEALED", "◇ ORDER .............. SERAPHIM"]):
    d.text(P(W - 440, H - 170 + i * 24), line, font=font(13), fill=(*LAV, 170))

# sombra suave (profundidad, no neón)
soft = layer.filter(ImageFilter.GaussianBlur(5 * S))
sa = soft.getchannel("A").point(lambda v: int(v * 0.5))
soft.putalpha(sa)
bg.paste(soft, (0, 0), soft)
bg.paste(layer, (0, 0), layer)

# ---------- partículas ----------
pd = ImageDraw.Draw(bg)
for _ in range(260):
    x, y = random.uniform(0, W), random.uniform(0, H)
    r = random.choice([0.6, 0.8, 1.0, 1.4])
    c = random.choice([LAV, GOLD, (220, 210, 240)])
    k = random.uniform(0.25, 0.7)
    pd.ellipse([*P(x - r, y - r), *P(x + r, y + r)], fill=tuple(int(v * k) for v in c))

bg = bg.resize((W, H), Image.LANCZOS)
vig = Image.radial_gradient("L").resize((W, W)).crop((0, (W - H) // 2, W, (W - H) // 2 + H))
vig = vig.point(lambda v: 255 - min(255, int(max(0, v - 110) * 1.3)))
bg = ImageChops.multiply(bg, Image.merge("RGB", (vig, vig, vig)))
bg.save(sys.argv[1])
print("saved", sys.argv[1])
