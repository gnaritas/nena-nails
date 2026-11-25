#!/usr/bin/env python3
"""og.png 1200x630 — Nena Nails — wine plate: gold hairline frame, huge serif
wordmark with italic champagne 'Nails', six polish swatch chips, address strip in mono."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "og.png")

WINE = (74, 19, 34); WINE2 = (95, 31, 49)
GOLD = (177, 134, 63); GOLD_HI = (220, 185, 124)
IVORY = (247, 240, 230); CREAM = (238, 219, 205)
SW = [(207, 85, 97), (87, 31, 43), (219, 169, 140), (33, 19, 23), (231, 211, 177), (125, 90, 107)]

def font(paths, size):
    bases = ["/System/Library/Fonts/", "/System/Library/Fonts/Supplemental/"]
    for b in bases:
        for n in paths:
            p = b + n
            if os.path.exists(p):
                try: return ImageFont.truetype(p, size)
                except Exception: pass
    return ImageFont.load_default()

disp = lambda s: font(["Didot.ttc", "Bodoni 72.ttc", "Baskerville.ttc", "Palatino.ttc", "Georgia.ttf"], s)
mono = lambda s: font(["Menlo.ttc", "Menlo-Bold.ttf", "Courier New.ttf"], s)

img = Image.new("RGB", (W, H), WINE)
d = ImageDraw.Draw(img)

# soft top sheen
for yy in range(0, 250):
    a = yy / 250.0
    col = tuple(int(WINE2[i] + (WINE[i] - WINE2[i]) * a) for i in range(3))
    d.line([(0, yy), (W, yy)], fill=col)

# gold hairline frame
d.rectangle([26, 26, W - 27, H - 27], outline=GOLD, width=2)

def wtxt(txt, fnt, color, tracking=0):
    widths = [d.textbbox((0, 0), ch, font=fnt)[2] + tracking for ch in txt]
    return sum(widths), widths

def center(y, txt, fnt, color, tracking=0):
    total, widths = wtxt(txt, fnt, color, tracking)
    x = (W - total) // 2
    for ch, cw in zip(txt, widths):
        d.text((x, y), ch, font=fnt, fill=color)
        x += cw
    return total

center(118, "NENA", disp(140), IVORY, 14)
total, widths = wtxt("NAILS", disp(140), GOLD_HI, 8)
x = (W - total) // 2
y = 262
for ch, cw in zip("NAILS", widths):
    bb = d.textbbox((0, 0), ch, font=disp(140))
    d.text((x + 10, y), ch, font=disp(140), fill=GOLD_HI)  # faux-italic slant nudge
    x += cw

# polish swatch chips row
chips_y, cw_, ch_, gap = 452, 46, 62, 12
n = len(SW)
x0 = (W - (n * cw_ + (n - 1) * gap)) // 2
for i, c in enumerate(SW):
    x = x0 + i * (cw_ + gap)
    d.rounded_rectangle([x, chips_y, x + cw_, chips_y + ch_], radius=12, fill=c,
                        outline=(120, 96, 48), width=1)

# eyebrow + address strip
center(70, mono(15), CREAM) if False else None
def center_mono(y, txt, fnt, color):
    bb = d.textbbox((0, 0), txt, font=fnt)
    d.text(((W - (bb[2] - bb[0])) / 2, y), txt, font=fnt, fill=color)

center_mono(74, "N O W   O P E N   ·   V I R G I N I A   B E A C H   B L V D", mono(16), GOLD_HI)
center_mono(548, "5045 Virginia Beach Blvd, Suite 105  ·  (908) 768-8703", mono(19), CREAM)
center_mono(580, "Manicures  ·  Pedicures  ·  Extensions  ·  Custom Nail Art", mono(15), (168, 132, 120))

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT))
