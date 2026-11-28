#!/usr/bin/env python3
"""Render the 27 November 2026 world-news infographic (1024x1024 PNG).

Fresh design for this day only: six verified stories of Friday
27 November 2026 plus an "Also today" strip. Sources checked against
AP / Reuters / SCMP / Open Chronicle briefs of 27 Nov 2026.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 27, 52)          # deep navy
PANEL = (255, 255, 255)
INK = (16, 24, 40)
MUTED = (90, 100, 118)
GOLD = (212, 175, 55)
RED = (178, 34, 34)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_TITLE = font("DejaVuSans-Bold.ttf", 64)
F_DATE = font("DejaVuSans-Bold.ttf", 34)
F_KICK = font("DejaVuSans-Bold.ttf", 22)
F_TAG = font("DejaVuSans-Bold.ttf", 20)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 20)
F_ALSO = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 19)

STORIES = [
    ("EUROPE", (27, 78, 140),
     "EU summit fails on Ukraine cash",
     "Leaders end 12+ hours of talks in Brussels with no deal on the "
     "2028-34 budget or a \u20ac45bn Ukraine loan."),
    ("RUSSIA", (140, 40, 40),
     "Record defence budget approved",
     "Moscow passes a $609bn defence budget, its largest since the "
     "Soviet era, as the war grinds on."),
    ("MIDDLE EAST", (150, 96, 10),
     "Houthis target Riyadh; Sanaa hit",
     "Houthis launch attacks toward Riyadh; Saudi-led strikes hit Sanaa "
     "as the Yemen war escalates."),
    ("UKRAINE", (30, 110, 90),
     "155 drones overnight; laser first",
     "Russia fires 155 drones at Ukraine overnight; Kyiv says a laser "
     "downed a jet drone for the first time."),
    ("OCEANIA", (90, 60, 140),
     "New Zealand hung parliament",
     "The final count leaves the ruling coalition on 65 of 130 seats, "
     "one short of a majority."),
    ("CYBER / USA", (60, 60, 70),
     "US Air Force cloud hacked",
     "Hackers breach the Air Force's Cloud One platform; Thanksgiving "
     "storms cut power across the US."),
]

ALSO = ("Also today:  Brent crude nears $98  \u00b7  Norse Atlantic bankrupt  "
        "\u00b7  Spain votes 29 Nov  \u00b7  Trump invites Putin to the G20  "
        "\u00b7  Congo Ebola passes 12,000 cases")

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- header ----
d.rectangle([0, 0, W, 148], fill=BG)
d.rectangle([0, 148, W, 154], fill=GOLD)
d.text((36, 26), "WORLD NEWS", font=F_TITLE, fill=(255, 255, 255))
d.text((36, 100), "FRIDAY  \u00b7  27 NOVEMBER 2026", font=F_DATE, fill=GOLD)
d.text((W - 36, 44), "ONE DAY", font=F_KICK, fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 76), "IN THE WORLD", font=F_KICK, fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 108), "6 STORIES", font=F_KICK, fill=GOLD, anchor="ra")

# ---- story grid: 2 columns x 3 rows ----
GX, GY = 28, 176
CW, CH, GAP = 474, 208, 20
for i, (tag, colour, head, body) in enumerate(STORIES):
    x = GX + (i % 2) * (CW + GAP)
    y = GY + (i // 2) * (CH + GAP)
    d.rounded_rectangle([x, y, x + CW, y + CH], radius=14, fill=PANEL)
    d.rectangle([x, y, x + 10, y + CH], fill=colour)
    d.text((x + 28, y + 16), tag, font=F_TAG, fill=colour)
    lines = textwrap.wrap(head, width=24)
    ty = y + 46
    for ln in lines[:2]:
        d.text((x + 28, ty), ln, font=F_HEAD, fill=INK)
        ty += 34
    blines = textwrap.wrap(body, width=36)
    by = ty + 6
    for ln in blines[:3]:
        d.text((x + 28, by), ln, font=F_BODY, fill=MUTED)
        by += 27

# ---- also today ----
ay = GY + 3 * CH + 2 * GAP + 12
d.rounded_rectangle([GX, ay, W - GX, ay + 96], radius=12, fill=(24, 44, 78))
d.text((GX + 24, ay + 12), "ALSO TODAY", font=F_TAG, fill=GOLD)
alines = textwrap.wrap(ALSO, width=86)
by = ay + 40
for ln in alines[:2]:
    d.text((GX + 24, by), ln, font=F_ALSO, fill=(225, 230, 240))
    by += 26

# ---- footer ----
d.text((36, H - 44), "One image, one day  \u00b7  Events of 27 November 2026  \u00b7  make.fun daily news image",
       font=F_FOOT, fill=(150, 165, 190))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
