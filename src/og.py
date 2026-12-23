"""Share image: the title half under water."""
import math, os
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = 2
t = TTFont(R + "/fonts/dela-gothic-one-latin-400-normal.woff2"); t.flavor = None; t.save("/tmp/dela.ttf")
F = lambda n: ImageFont.truetype("/tmp/dela.ttf", n * S)
W, H = 1200 * S, 630 * S; wl = 318 * S
a = Image.new("RGB", (W, H), (255, 179, 143)); d = ImageDraw.Draw(a); d.ellipse([90 * S, 54 * S, 230 * S, 194 * S], fill=(255, 210, 63))
d.rectangle([760 * S, 150 * S, W, 166 * S], fill=(11, 42, 68)); d.rectangle([760 * S, 150 * S, W, 156 * S], fill=(55, 198, 214))
for x in (1030, 1120): d.rectangle([x * S, 166 * S, (x + 16) * S, H], fill="white")
for y in (190, 230, 270): d.rectangle([1030 * S, y * S, 1130 * S, (y + 7) * S], fill="white")
c = (138, 79, 50); X, Y = 800, 122
d.line([(X + 2) * S, (Y - 46) * S, (X - 14) * S, (Y - 74) * S], fill=c, width=8 * S); d.line([(X + 26) * S, (Y - 46) * S, (X + 42) * S, (Y - 74) * S], fill=c, width=8 * S)
d.rounded_rectangle([X * S, (Y - 52) * S, (X + 28) * S, (Y - 20) * S], 6 * S, fill=c); d.rectangle([(X + 3) * S, (Y - 22) * S, (X + 25) * S, (Y + 4) * S], fill=(240, 68, 46)); d.rectangle([(X + 5) * S, (Y + 4) * S, (X + 11) * S, (Y + 28) * S], fill=c); d.rectangle([(X + 17) * S, (Y + 4) * S, (X + 23) * S, (Y + 28) * S], fill=c)
d.ellipse([(X - 1) * S, (Y - 84) * S, (X + 29) * S, (Y - 54) * S], fill=c); d.pieslice([(X - 1) * S, (Y - 84) * S, (X + 29) * S, (Y - 54) * S], 180, 360, fill=(255, 210, 63)); d.rounded_rectangle([X * S, (Y - 71) * S, (X + 28) * S, (Y - 61) * S], 3 * S, fill=(11, 42, 68))
f = F(158); tw = d.textlength("DEEPDIVE", font=f); x0 = (W - tw) / 2; y0 = 214 * S
d.text((x0, y0), "DEEPDIVE", font=f, fill=(240, 68, 46))
b = Image.new("RGB", (W, H)); q = ImageDraw.Draw(b)
for y in range(H):
    k = max(0, (y - wl) / (H - wl)); q.line([0, y, W, y], fill=tuple(int(m + (n - m) * k ** .8) for m, n in zip((55, 198, 214), (3, 46, 84))))
q.text((x0, y0), "DEEPDIVE", font=f, fill=(255, 217, 196))
o = b.copy()
for y in range(wl, H, 2): o.paste(b.crop((0, y, W, y + 2)), (int(math.sin(y / 17) * 9 + math.sin(y / 7) * 4), y))
m = Image.new("L", (W, H), 0); e = ImageDraw.Draw(m); e.polygon([(0, H)] + [(x, wl + math.sin(x / 70) * 9) for x in range(0, W + 8, 8)] + [(W, H)], fill=255)
a.paste(o, (0, 0), m); d = ImageDraw.Draw(a)
s = "HOW THINGS WORK, SHALLOW TO DEEP"; g = F(30); d.text(((W - d.textlength(s, font=g)) / 2, 500 * S), s, font=g, fill="white")
a.resize((1200, 630), Image.LANCZOS).save(R + "/og.png")
ic = Image.new("RGB", (720, 720), (255, 179, 143)); q = ImageDraw.Draw(ic); q.polygon([(0, 720)] + [(x, 390 + math.sin(x / 57) * 24) for x in range(0, 728, 8)] + [(720, 720)], fill=(10, 122, 158)); q.line([360, 90, 360, 500], fill=(240, 68, 46), width=100); q.line([200, 370, 360, 540, 520, 370], fill=(240, 68, 46), width=100, joint="curve")
ic.resize((180, 180), Image.LANCZOS).save(R + "/apple-touch-icon.png"); print("og ok")
