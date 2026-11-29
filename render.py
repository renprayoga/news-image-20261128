"""Draw the news-image-20261128 entry: a one-page newspaper front page
summing up the world's news of Saturday 28 November 2026.

Pure PIL drawing, no photos, no network. Deterministic: same input always
produces the same PNG bytes (PIL writes no timestamps).

Run:  python3 render.py [--out entry.png]
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 241, 227)   # warm newsprint
INK = (25, 23, 19)
RED = (166, 30, 26)
NAVY = (27, 42, 74)
SLATE = (90, 100, 112)
GOLD = (185, 138, 31)
SEA = (214, 228, 233)
LAND = (143, 163, 168)
LAND_LINE = (90, 110, 116)
CREAM = (250, 247, 238)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_I = lambda s: font("DejaVuSans-Oblique.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tracked_text(draw, xy, text, fnt, fill, tracking=3):
    """Draw text with extra letter spacing; returns width used."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- map data
# Rough continent outlines in (lon, lat); equirectangular, stylised.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 72), (-80, 70), (-60, 60),
     (-55, 52), (-65, 45), (-75, 38), (-80, 32), (-90, 28), (-97, 26),
     (-105, 22), (-110, 28), (-125, 40), (-125, 50), (-140, 60), (-165, 60)],
    # Greenland
    [(-55, 60), (-40, 70), (-25, 72), (-20, 68), (-35, 62)],
    # South America
    [(-80, 8), (-70, 10), (-60, 5), (-50, 0), (-40, -5), (-35, -10),
     (-40, -20), (-50, -30), (-60, -38), (-68, -45), (-72, -52), (-75, -40),
     (-80, -25), (-80, -15)],
    # Africa
    [(-18, 15), (-10, 28), (0, 35), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (48, 10), (51, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -28), (12, -18), (8, -2), (-5, 5), (-15, 8)],
    # Eurasia (simplified outline)
    [(0, 37), (10, 44), (20, 40), (28, 45), (35, 36), (42, 38), (48, 42),
     (55, 48), (62, 54), (72, 60), (85, 66), (100, 70), (120, 72),
     (140, 70), (160, 67), (175, 64), (162, 56), (150, 50), (140, 44),
     (132, 38), (127, 34), (121, 28), (112, 21), (106, 14), (100, 8),
     (95, 10), (90, 16), (84, 19), (79, 13), (75, 9), (71, 21), (66, 25),
     (60, 25), (55, 27), (50, 29), (45, 28), (40, 30), (35, 36), (28, 38),
     (20, 42), (12, 44), (5, 38)],
    # Australia
    [(113, -22), (125, -15), (135, -12), (142, -15), (150, -22), (153, -28),
     (150, -37), (140, -38), (130, -32), (120, -34), (113, -30)],
    # Madagascar
    [(47, -15), (50, -20), (47, -25), (44, -18)],
    # Japan (two blobs)
    [(130, 31), (133, 33), (132, 36), (129, 33)],
    [(138, 35), (141, 38), (142, 42), (139, 40)],
    # Britain
    [(-5, 50), (-2, 53), (-1, 57), (-4, 58), (-6, 54)],
]

# (number, lon, lat) — numbers match the story order: 1 lead, 2-7 grid.
MARKERS = [
    (1, 96, 21),    # Myanmar (lead)
    (2, 67, 34),    # Afghanistan
    (3, 30, 52),    # Ukraine
    (4, 49, 23),    # Saudi Arabia
    (5, 31, 28),    # Gaza
    (6, 121, 24),   # Taiwan
    (7, 145, -37),  # Victoria, Australia
]


def draw_hero(draw, x0, y0, x1, y1):
    """Drawn scene: a wedding venue at dusk after the strike."""
    w, h = x1 - x0, y1 - y0
    # Dusk sky: horizontal bands, dark slate to burnt orange.
    bands = [(42, 50, 66), (74, 62, 58), (122, 74, 44), (168, 96, 36),
             (198, 106, 36)]
    n = len(bands)
    for i in range(h):
        t = i / max(h - 1, 1) * (n - 1)
        a, b = bands[int(t)], bands[min(int(t) + 1, n - 1)]
        f = t - int(t)
        col = tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=col)
    # Low sun.
    draw.ellipse([x0 + 52, y0 + 88, x0 + 92, y0 + 128], fill=(242, 200, 121))
    # Birds.
    for bx, by in [(x0 + 180, y0 + 30), (x0 + 215, y0 + 44)]:
        draw.line([(bx, by), (bx + 8, by - 6), (bx + 16, by)], fill=INK,
                  width=2)
    # Ruined skyline silhouettes.
    base = y1
    sil = [(0, 34), (34, 52), (70, 40), (104, 62), (140, 30), (176, 48),
           (210, 36), (246, 58), (282, 42), (318, 54)]
    for sx, sh in sil:
        draw.rectangle([x0 + sx, base - sh, x0 + sx + 34, base],
                       fill=(30, 34, 43))
    # One leaning, broken tower.
    draw.polygon([(x0 + 250, base - 58), (x0 + 284, base - 58),
                  (x0 + 296, base), (x0 + 262, base)], fill=(30, 34, 43))
    # Blast starburst.
    cx, cy = x0 + 218, base - 66
    pts = []
    import math
    for k in range(24):
        ang = math.pi * k / 12
        r = 36 if k % 2 == 0 else 15
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=(245, 166, 35))
    draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(247, 215, 116))
    # Smoke curls rising from the blast, overlapping it.
    for sx, sy, sr in [(cx - 30, cy - 30, 16), (cx - 2, cy - 48, 19),
                       (cx + 26, cy - 62, 14), (cx + 8, cy - 70, 11)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(107, 111, 118))
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     outline=(70, 74, 80), width=2)
    # Fallen wedding arch: two bent arcs + scattered flowers, foreground.
    ax, ay = x0 + 18, base - 26
    draw.arc([ax, ay - 26, ax + 64, ay + 26], 200, 340, fill=(250, 247, 238),
             width=4)
    draw.arc([ax + 10, ay - 14, ax + 54, ay + 14], 200, 340,
             fill=(242, 200, 121), width=3)
    for fx, fy, fc in [(ax + 6, ay + 8, (255, 255, 255)),
                       (ax + 22, ay + 14, (232, 120, 130)),
                       (ax + 40, ay + 6, (255, 255, 255)),
                       (ax + 56, ay + 16, (232, 120, 130)),
                       (ax + 70, ay + 10, (255, 255, 255))]:
        draw.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=fc)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=3)


def draw_map(draw, x0, y0, x1, y1):
    """Stylised world map with numbered story markers."""
    draw.rectangle([x0, y0, x1, y1], fill=SEA, outline=INK, width=2)
    lon0, lon1, lat0, lat1 = -170, 190, 75, -55

    def px(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0),
                y0 + (lat0 - lat) / (lat0 - lat1) * (y1 - y0))

    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    for num, lon, lat in MARKERS:
        mx, my = px(lon, lat)
        r = 10
        draw.ellipse([mx - r, my - r, mx + r, my + r], fill=RED,
                     outline=(255, 255, 255), width=2)
        fnt = SANS_B(13)
        tw = draw.textlength(str(num), font=fnt)
        draw.text((mx - tw / 2, my - 7), str(num), font=fnt,
                  fill=(255, 255, 255))


def main():
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv \
        else os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Frame.
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=1)

    # ---- Masthead -------------------------------------------------------
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(56)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    sub = "SATURDAY 28 NOVEMBER 2026"
    tracked_text(d, ((W - (d.textlength(sub, font=SANS_B(23))
                           + 3 * len(sub))) / 2, 88),
                 sub, SANS_B(23), RED, tracking=3)
    rule(d, 28, 118, W - 28, width=2)

    # ---- Lead story ------------------------------------------------------
    d.text((28, 132), "LEAD STORY  ·  MYANMAR", font=SANS_B(19), fill=RED)
    head = ["A WEDDING", "BOMBED"]
    y = 158
    for line in head:
        d.text((28, y), line, font=SERIF_B(58), fill=INK)
        y += 62
    standfirst = ("Military jets struck a wedding in Moe Bye, killing 21 "
                  "people — five of them children. Two more strikes hit "
                  "homes in Rakhine the same day; at least 30 dead in all.")
    y = 288
    for line in wrap(d, standfirst, SANS(20), 588):
        d.text((28, y), line, font=SANS(20), fill=INK)
        y += 26

    draw_hero(d, 636, 124, 996, 300)
    cap = ("Moe Bye, Shan state — the wedding venue after the strike; two "
           "displaced people were to marry here. Drawn scene, no photograph.")
    y = 306
    for line in wrap(d, cap, SANS_I(15), 360):
        d.text((636, y), line, font=SANS_I(15), fill=SLATE)
        y += 19

    rule(d, 28, 376, W - 28, width=2)

    # ---- Story grid ------------------------------------------------------
    stories = [
        ("2  ·  AFGHANISTAN", "Blast beside a school kills 7 pupils",
         "An explosives depot blows up next to a middle school in Kunar; "
         "up to 99 people are hurt and the toll may rise."),
        ("3  ·  UKRAINE", "Record drone night: 1,246 claimed down",
         "Russia claims a record haul, 400+ bound for Moscow; Kyiv offers "
         "a Black Sea ceasefire so food exports can flow."),
        ("4  ·  SAUDI ARABIA", "Missile aimed at Riyadh shot down",
         "Saudi defences intercept a Houthi cruise missile — the third "
         "weapon type fired at the kingdom in 72 hours."),
        ("5  ·  GAZA", "Strike kills two MSF staff",
         "The medical charity says 17 of its staff have now been killed "
         "in Gaza since the war began."),
        ("6  ·  TAIWAN", "Island votes as warplanes circle",
         "Local elections and a nuclear referendum; China sends 33 "
         "warplanes and eight warships."),
        ("7  ·  AUSTRALIA", "Victoria turns after 12 years",
         "Conservatives win a landslide in the state election, ending "
         "Labor's long run in government."),
    ]
    col_x = [28, 356, 684]
    row_y = [388, 516]
    for i, (kick, head, body) in enumerate(stories):
        x = col_x[i % 3]
        y = row_y[i // 3]
        d.text((x, y), kick, font=SANS_B(15), fill=RED)
        y += 21
        for line in wrap(d, head, SANS_B(20), 312):
            d.text((x, y), line, font=SANS_B(20), fill=INK)
            y += 24
        y += 2
        for line in wrap(d, body, SANS(15), 312):
            d.text((x, y), line, font=SANS(15), fill=INK)
            y += 19
        if i % 3 < 2:
            d.line([(x + 322, row_y[i // 3] + 4),
                    (x + 322, row_y[i // 3] + 120)], fill=SLATE, width=1)
    rule(d, 28, 652, W - 28, width=2)

    # ---- Map + also ------------------------------------------------------
    d.text((28, 662), "WHERE IT HAPPENED — NUMBERS MATCH THE STORIES ABOVE",
           font=SANS_B(17), fill=NAVY)
    draw_map(d, 28, 686, 640, 848)

    d.text((660, 662), "ALSO ON THE DAY", font=SANS_B(17), fill=NAVY)
    also = [
        "Germany: record €556bn budget for 2027.",
        "Kenya: cult leader guilty over 123 deaths.",
        "Peru: helicopter crash kills eight.",
        "South Sudan: voter sign-up closes.",
        "Ukraine: drones sink Russian warship.",
        "Spain votes tomorrow in snap election.",
    ]
    y = 686
    for item in also:
        d.text((660, y), "•", font=SANS_B(15), fill=RED)
        for line in wrap(d, item, SANS(15), 316):
            d.text((680, y), line, font=SANS(15), fill=INK)
            y += 19
        y += 5

    rule(d, 28, 858, W - 28, width=2)

    # ---- Timeline --------------------------------------------------------
    d.text((28, 868), "THE DAY, HOUR BY HOUR", font=SANS_B(17), fill=NAVY)
    tl_y = 918
    d.line([(48, tl_y), (W - 48, tl_y)], fill=SLATE, width=2)
    moments = [
        ("MORNING", "Kunar school blast, Afghanistan"),
        ("MIDDAY", "Taiwan polls open; drone night over Ukraine"),
        ("AFTERNOON", "Wedding strike, Moe Bye, Myanmar"),
        ("EVENING", "Rakhine homes hit; Riyadh missile downed"),
    ]
    seg = (W - 96) / 4
    for i, (when, what) in enumerate(moments):
        cx = 48 + seg * i + seg / 2
        d.ellipse([cx - 7, tl_y - 7, cx + 7, tl_y + 7], fill=RED,
                  outline=(255, 255, 255), width=2)
        wf = SANS_B(15)
        tw = d.textlength(when, font=wf)
        d.text((cx - tw / 2, 892), when, font=wf, fill=RED)
        lines = wrap(d, what, SANS(14), 210)
        ly = tl_y + 14
        for line in lines:
            tw = d.textlength(line, font=SANS(14))
            d.text((cx - tw / 2, ly), line, font=SANS(14), fill=INK)
            ly += 17

    # ---- Footer ----------------------------------------------------------
    rule(d, 28, 972, W - 28, width=1, fill=SLATE)
    foot = ("Sources: AP · Reuters · AFP · BBC · Al Jazeera · 12 stories · "
            "7 regions · Drawn image, no photographs")
    ff = SANS(13)
    tw = d.textlength(foot, font=ff)
    d.text(((W - tw) / 2, 978), foot, font=ff, fill=SLATE)
    tag = "make.fun — news-image-20261128"
    tf2 = SANS_B(12)
    tw = d.textlength(tag, font=tf2)
    d.text(((W - tw) / 2, 995), tag, font=tf2, fill=SLATE)

    img.save(out, format="PNG", optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]}, {size} bytes)")
    assert img.size[0] <= 1024 and img.size[1] <= 1024
    assert size <= 1048576, "image over 1 MiB"


if __name__ == "__main__":
    main()
