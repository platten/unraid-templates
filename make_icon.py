#!/usr/bin/env python3
"""Generate icons/home-dashboard.png (512x512) matching the app theme."""
from PIL import Image, ImageDraw

S = 512
BG = (16, 16, 18)          # --bg dark
CARD = (26, 26, 30)        # --card dark
BORDER = (42, 42, 48)      # --border dark
ACCENT = (99, 102, 241)    # --accent #6366f1
ACCENT_LIGHT = (129, 140, 248)
MUTED = (113, 113, 122)
TEXT = (250, 250, 250)

img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# Rounded-square background
d.rounded_rectangle([0, 0, S - 1, S - 1], radius=96, fill=BG + (255,))
# Subtle top sheen
sheen = Image.new("RGBA", (S, S), (0, 0, 0, 0))
sd = ImageDraw.Draw(sheen)
sd.rounded_rectangle([0, 0, S - 1, S - 1], radius=96, fill=(255, 255, 255, 14))
img.alpha_composite(sheen)

# Search bar (accent pill)
bar = [72, 84, S - 72, 148]
d.rounded_rectangle(bar, radius=32, fill=ACCENT + (255,))
d.ellipse([98, 104, 132, 138], outline=TEXT + (255,), width=6)
d.line([126, 130, 140, 144], fill=TEXT + (255,), width=6)

# 2x2 grid of link boxes
margin, gap = 72, 28
top = 190
cw = (S - 2 * margin - gap) // 2
ch = 128
for row in range(2):
    for col in range(2):
        x0 = margin + col * (cw + gap)
        y0 = top + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rounded_rectangle([x0, y0, x1, y1], radius=24, fill=CARD + (255,),
                            outline=BORDER + (255,), width=3)
        # Accent dot + title line
        d.ellipse([x0 + 28, y0 + 32, x0 + 56, y0 + 60], fill=ACCENT_LIGHT + (255,))
        d.rounded_rectangle([x0 + 72, y0 + 38, x0 + cw - 32, y0 + 54],
                            radius=8, fill=MUTED + (255,))
        # URL line
        d.rounded_rectangle([x0 + 28, y0 + 84, x0 + cw - 72, y0 + 98],
                            radius=7, fill=(82, 82, 92, 255))

img.save("icons/home-dashboard.png")
print("wrote icons/home-dashboard.png", img.size)
