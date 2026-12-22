import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

random.seed(1897)
W, H = 1920, 1080
S = 2  # supersample
w, h = W * S, H * S
FONT = "/usr/share/fonts/TTF/JetBrainsMonoNerdFontMono-Bold.ttf"

def P(x, y):
    return (x * S, y * S)

def font(sz):
    return ImageFont.truetype(FONT, sz * S)

# ---------- background: radial crimson gradient ----------
bg = Image.new("RGB", (w, h))
grad = Image.radial_gradient("L").resize((w, int(w)))  # 0 centre -> 255 edge
grad = grad.crop((0, (w - h) // 2 - int(h * 0.12), w, (w - h) // 2 - int(h * 0.12) + h))
dark = Image.new("RGB", (w, h), (4, 0, 1))
mid = Image.new("RGB", (w, h), (70, 2, 10))
bg = Image.composite(dark, mid, grad.point(lambda v: min(255, int(v * 1.35))))

# ---------- blood moon ----------
glow = Image.new("RGB", (w, h), 0)
gd = ImageDraw.Draw(glow)
mx, my, mr = 960, 360, 250
gd.ellipse([*P(mx - mr * 1.6, my - mr * 1.6), *P(mx + mr * 1.6, my + mr * 1.6)], fill=(110, 0, 10))
glow = glow.filter(ImageFilter.GaussianBlur(120 * S))
bg = ImageChops.add(bg, glow)
moon = Image.new("RGBA", (w, h), (0, 0, 0, 0))
md = ImageDraw.Draw(moon)
md.ellipse([*P(mx - mr, my - mr), *P(mx + mr, my + mr)], fill=(150, 8, 20, 255))
for _ in range(40):  # craters
    a = random.uniform(0, 2 * math.pi); d = random.uniform(0, mr * 0.85); r = random.uniform(8, 45)
    cx, cy = mx + d * math.cos(a), my + d * math.sin(a)
    md.ellipse([*P(cx - r, cy - r), *P(cx + r, cy + r)], fill=(120, 4, 14, 255))
moon = moon.filter(ImageFilter.GaussianBlur(3 * S))
bg.paste(moon, (0, 0), moon)

# ---------- control-art seal behind the figure ----------
seal = Image.new("RGBA", (w, h), (0, 0, 0, 0))
sd = ImageDraw.Draw(seal)
cx, cy = 960, 560
red = (255, 30, 55, 255)
for r, wd in [(430, 3), (410, 1), (330, 2), (318, 1), (160, 2)]:
    sd.ellipse([*P(cx - r, cy - r), *P(cx + r, cy + r)], outline=red, width=wd * S)
def star(n, step, r, rot=-90):
    pts = [(cx + r * math.cos(math.radians(rot + i * 360 / n)), cy + r * math.sin(math.radians(rot + i * 360 / n))) for i in range(n)]
    for i in range(n):
        a, b = pts[i], pts[(i + step) % n]
        sd.line([*P(*a), *P(*b)], fill=red, width=2 * S)
star(5, 2, 318)
star(6, 2, 160, rot=0)
# rune ring text
txt = "  NOSFERATU ALUCARD  //  CONTROL ART RESTRICTION SYSTEM  //  LEVEL 0  //  RELEASE  //"
f = font(17)
rr = 370
n = len(txt)
for i, ch in enumerate(txt):
    ang = -90 + i * 360 / n
    tile = Image.new("RGBA", (40 * S, 40 * S), (0, 0, 0, 0))
    ImageDraw.Draw(tile).text((20 * S, 20 * S), ch, font=f, fill=red, anchor="mm")
    tile = tile.rotate(-(ang + 90), resample=Image.BICUBIC)
    x = cx + rr * math.cos(math.radians(ang)); y = cy + rr * math.sin(math.radians(ang))
    seal.alpha_composite(tile, (int(x * S - 20 * S), int(y * S - 20 * S)))
# tick marks
for i in range(120):
    a = math.radians(i * 3)
    r1, r2 = (430, 445) if i % 5 else (430, 460)
    sd.line([*P(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), *P(cx + r2 * math.cos(a), cy + r2 * math.sin(a))], fill=red, width=S)
sglow = seal.filter(ImageFilter.GaussianBlur(10 * S))
seal_a = seal.getchannel("A").point(lambda v: int(v * 0.55))
seal.putalpha(seal_a)
bg.paste(sglow, (0, 0), sglow)
bg.paste(seal, (0, 0), seal)

# ---------- bats ----------
def bat(d, x, y, s, col):
    pts = [(0, 0), (-2, -1.2), (-5, -3), (-9, -2.2), (-12, -4.5), (-10, -0.5), (-8, 0.6), (-6, 0), (-4.5, 1.6), (-2, 1), (0, 2.4),
           (2, 1), (4.5, 1.6), (6, 0), (8, 0.6), (10, -0.5), (12, -4.5), (9, -2.2), (5, -3), (2, -1.2)]
    d.polygon([P(x + px * s, y + py * s) for px, py in pts], fill=col)
bd = ImageDraw.Draw(bg)
for _ in range(26):
    x = random.uniform(500, 1450); y = random.uniform(90, 520)
    if math.hypot(x - mx, y - my) < mr * 0.95 or random.random() < 0.5:
        bat(bd, x, y, random.uniform(1.6, 4.2), (6, 0, 2))

# ---------- Alucard silhouette ----------
sil = Image.new("L", (w, h), 0)
d = ImageDraw.Draw(sil)
# coat, flaring and torn at the bottom
coat = [(930, 505), (990, 505), (1060, 540), (1120, 575), (1150, 680), (1190, 820), (1260, 930), (1360, 1010), (1470, 1080),
        (1380, 1060), (1330, 1080), (1260, 1050), (1180, 1080), (1100, 1055), (1020, 1080), (960, 1060), (900, 1080), (820, 1055),
        (740, 1080), (660, 1050), (590, 1080), (520, 1060), (450, 1080), (560, 1000), (660, 920), (730, 820), (770, 680), (800, 575), (860, 540)]
d.polygon([P(*p) for p in coat], fill=255)
# high collar flaps
d.polygon([P(*p) for p in [(870, 470), (930, 520), (880, 560), (835, 545)]], fill=255)
d.polygon([P(*p) for p in [(1050, 470), (990, 520), (1040, 560), (1085, 545)]], fill=255)
# long hair
d.polygon([P(*p) for p in [(905, 410), (875, 470), (860, 580), (900, 530), (920, 470)]], fill=255)
d.polygon([P(*p) for p in [(1015, 410), (1045, 470), (1060, 580), (1020, 530), (1000, 470)]], fill=255)
# face
d.polygon([P(*p) for p in [(918, 405), (1002, 405), (998, 470), (980, 498), (960, 508), (940, 498), (922, 470)]], fill=255)
# hat crown + brim (slight tilt)
d.polygon([P(*p) for p in [(885, 405), (893, 300), (920, 282), (960, 276), (1002, 282), (1028, 300), (1035, 405)]], fill=255)
d.ellipse([*P(745, 378), *P(1175, 428)], fill=255)

# rim light
rim = sil.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14 * S))
rim_rgb = Image.new("RGB", (w, h), (255, 20, 40))
bg = Image.composite(rim_rgb, bg, rim.point(lambda v: int(v * 0.9)))
figure = Image.new("RGB", (w, h), (8, 0, 2))
bg = Image.composite(figure, bg, sil)
d = ImageDraw.Draw(bg)
# hat band
d.rectangle([*P(887, 382), *P(1033, 396)], fill=(60, 0, 8))
# crimson inner coat edges
for x0, sgn in [(930, -1), (990, 1)]:
    d.line([*P(x0, 520), *P(x0 + sgn * 40, 1080)], fill=(90, 0, 12), width=5 * S)
# tinted round glasses + glow
gl = Image.new("RGB", (w, h), 0)
gg = ImageDraw.Draw(gl)
for gx in (938, 982):
    gg.ellipse([*P(gx - 17, 432), *P(gx + 17, 466)], fill=(255, 90, 0))
gl_b = gl.filter(ImageFilter.GaussianBlur(12 * S))
bg = ImageChops.add(bg, gl_b)
d = ImageDraw.Draw(bg)
for gx in (938, 982):
    d.ellipse([*P(gx - 17, 432), *P(gx + 17, 466)], fill=(255, 110, 10), outline=(40, 0, 0), width=2 * S)
    d.ellipse([*P(gx - 9, 438), *P(gx - 1, 446)], fill=(255, 230, 180))  # glint
d.line([*P(955, 447), *P(965, 447)], fill=(40, 0, 0), width=3 * S)
# the grin
teeth = []
for i in range(13):
    x = 932 + i * 56 / 12
    y = 482 + 6 * math.sin(math.pi * i / 12)
    teeth.append((x, y))
upper = [(x, y - 2) for x, y in teeth]
lower = []
for i, (x, y) in enumerate(reversed(teeth)):
    lower.append((x, y + (7 if i % 2 else 3)))
d.polygon([P(*p) for p in upper + lower], fill=(245, 235, 225))
d.line([P(*p) for p in teeth], fill=(70, 0, 0), width=S)

# ---------- blood drips from the top ----------
blood = Image.new("RGBA", (w, h), (0, 0, 0, 0))
bdr = ImageDraw.Draw(blood)
BL = (140, 0, 12, 255)
bdr.rectangle([0, 0, w, 26 * S], fill=BL)
x = 0
while x < W:
    wd = random.uniform(10, 46)
    bdr.ellipse([*P(x, 8), *P(x + wd, 40 + random.uniform(0, 20))], fill=BL)
    if random.random() < 0.55:
        L = random.choice([random.uniform(40, 160), random.uniform(150, 420)]) if random.random() < 0.8 else random.uniform(400, 700)
        dw = random.uniform(5, min(wd, 18))
        dx = x + wd / 2
        bdr.rectangle([*P(dx - dw / 2, 20), *P(dx + dw / 2, L)], fill=BL)
        r = dw * 0.85
        bdr.ellipse([*P(dx - r, L - r), *P(dx + r, L + r * 1.3)], fill=BL)
    x += wd * random.uniform(0.6, 1.1)
# splatter
for _ in range(14):
    sx, sy = random.uniform(0, W), random.uniform(150, H)
    if 700 < sx < 1220:
        continue
    for _ in range(random.randint(8, 30)):
        a = random.uniform(0, 2 * math.pi); dd = abs(random.gauss(0, 50)); r = max(1, random.gauss(5, 4) * (1 - dd / 200))
        px, py = sx + dd * math.cos(a), sy + dd * math.sin(a)
        bdr.ellipse([*P(px - r, py - r), *P(px + r, py + r)], fill=(120, 0, 10, 230))
    R = random.uniform(10, 26)
    bdr.ellipse([*P(sx - R, sy - R), *P(sx + R, sy + R)], fill=(110, 0, 10, 240))
blood = blood.filter(ImageFilter.GaussianBlur(1.2 * S))
# glossy highlight: emboss-ish shift
hl = blood.getchannel("A").filter(ImageFilter.GaussianBlur(4 * S))
hl = ImageChops.subtract(hl, ImageChops.offset(hl, 3 * S, 4 * S)).point(lambda v: min(255, v * 2))
bg.paste(blood, (0, 0), blood)
bg = Image.composite(Image.new("RGB", (w, h), (255, 120, 120)), bg, hl.point(lambda v: int(v * 0.5)))

# ---------- futuristic HUD ----------
hud = Image.new("RGBA", (w, h), (0, 0, 0, 0))
hd = ImageDraw.Draw(hud)
HC = (255, 40, 60, 220)
def bracket(x, y, sx, sy, L=60):
    hd.line([*P(x, y), *P(x + sx * L, y)], fill=HC, width=2 * S)
    hd.line([*P(x, y), *P(x, y + sy * L)], fill=HC, width=2 * S)
bracket(40, 70, 1, 1); bracket(W - 40, 70, -1, 1); bracket(40, H - 40, 1, -1); bracket(W - 40, H - 40, -1, -1)
fb, fs = font(46), font(15)
hd.text(P(70, H - 160), "ALUCARD", font=fb, fill=(255, 40, 60, 255))
hd.text(P(72, H - 105), "THE NO-LIFE KING  //  NOSFERATU", font=fs, fill=(255, 120, 130, 220))
hd.line([*P(70, H - 80), *P(470, H - 80)], fill=HC, width=2 * S)
hd.text(P(72, H - 72), "SEAL STATUS: RELEASED   LV.0", font=fs, fill=(255, 60, 80, 220))
for i, line in enumerate(["> HUNTER PROTOCOL ......... ONLINE", "> CASULL .454 ............. ARMED",
                          "> JACKAL 13mm ............. ARMED", "> BLOOD SIGNAL ............ 666",
                          "> TARGET .................. ALL"]):
    hd.text(P(W - 470, H - 200 + i * 24), line, font=fs, fill=(255, 70, 90, 210))
for i in range(36):  # side scale
    y = 160 + i * 20
    hd.line([*P(W - 60, y), *P(W - 60 - (30 if i % 5 == 0 else 12), y)], fill=HC, width=S)
    hd.line([*P(60, y), *P(60 + (30 if i % 5 == 0 else 12), y)], fill=HC, width=S)
hglow = hud.filter(ImageFilter.GaussianBlur(6 * S))
bg.paste(hglow, (0, 0), hglow)
bg.paste(hud, (0, 0), hud)

# ---------- finishing: scanlines, vignette, chromatic aberration ----------
bg = bg.resize((W, H), Image.LANCZOS)
sl = Image.new("L", (W, H), 255)
sld = ImageDraw.Draw(sl)
for y in range(0, H, 3):
    sld.line([(0, y), (W, y)], fill=215)
bg = ImageChops.multiply(bg, Image.merge("RGB", (sl, sl, sl)))
vig = Image.radial_gradient("L").resize((W, W)).crop((0, (W - H) // 2, W, (W - H) // 2 + H))
vig = vig.point(lambda v: 255 - min(255, int(max(0, v - 90) * 1.6)))
bg = ImageChops.multiply(bg, Image.merge("RGB", (vig, vig, vig)))
r, g, b = bg.split()
r = ImageChops.offset(r, 2, 0); b = ImageChops.offset(b, -2, 0)
bg = Image.merge("RGB", (r, g, b))
noise = Image.effect_noise((W, H), 18).point(lambda v: v // 10)
bg = ImageChops.add(bg, Image.merge("RGB", (noise, Image.new("L", (W, H), 0), Image.new("L", (W, H), 0))))
bg.save(sys.argv[1], quality=95)
print("saved", sys.argv[1])
