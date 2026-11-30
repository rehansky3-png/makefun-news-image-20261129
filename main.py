#!/usr/bin/env python3
"""Generate the news-image-20261129 entry: one 1024x1024 PNG summing up
29 November 2026 world news. Deterministic, stdlib + Pillow only, no network.
Everything is drawn with code; no external assets.
Usage: python3 main.py [output_dir]   (default output dir: /output)
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---- palette ----
BG = (10, 17, 34)
PANEL = (20, 30, 51)
PANEL2 = (26, 38, 64)
GOLD = (242, 183, 5)
WHITE = (245, 247, 250)
MUTED = (169, 180, 199)
FAINT = (120, 130, 152)
RED = (220, 60, 60)
TEAL = (45, 180, 170)
BLUE = (90, 140, 230)
GREEN = (70, 190, 110)
ORANGE = (240, 140, 60)
LAND = (52, 74, 110)

FONT_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]
FONT_REG = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
]


def font(bold, size):
    for path in FONT_BOLD if bold else FONT_REG:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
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


def vband(draw, box, c_top, c_bot, steps=18):
    """Vertical gradient band inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(steps):
        t0 = i / steps
        t1 = (i + 1) / steps
        c = tuple(int(c_top[k] + (c_bot[k] - c_top[k]) * (t0 + t1) / 2)
                  for k in range(3))
        draw.rectangle([x0, y0 + int(t0 * h), x1, y0 + int(t1 * h)], fill=c)


def masthead(draw):
    draw.rectangle([0, 0, W, 56], fill=(8, 13, 26))
    draw.rectangle([0, 56, W, 59], fill=GOLD)
    draw.text((16, 10), "THE WORLD IN ONE IMAGE",
              font=font(True, 28), fill=WHITE)
    draw.text((1008, 12), "SUNDAY 29 NOVEMBER 2026",
              font=font(True, 15), fill=GOLD, anchor="ra")
    draw.text((1008, 32), "29 stories  ·  figures  ·  world map",
              font=font(False, 11), fill=MUTED, anchor="ra")


def draw_spain(draw, x, y, w, h):
    """Ballot box against Spanish red-yellow-red bands."""
    vband(draw, (x, y, x + w, y + h), (170, 11, 30), (255, 196, 0), steps=3)
    draw.rectangle([x, y + h // 3, x + w, y + 2 * h // 3], fill=(255, 196, 0))
    # ballot box
    bx0, by0, bx1, by1 = x + 105, y + 58, x + 215, y + 122
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=6, fill=WHITE)
    draw.rectangle([bx0 + 30, by0 + 6, bx1 - 30, by0 + 11], fill=(40, 48, 66))
    # ballot paper sticking out of the slot
    draw.polygon([(bx0 + 62, by0 - 26), (bx0 + 96, by0 - 22),
                  (bx0 + 92, by0 + 8), (bx0 + 58, by0 + 4)],
                 fill=(250, 250, 245), outline=(150, 150, 150))
    # red check mark on the paper
    draw.line([(bx0 + 66, by0 - 12), (bx0 + 74, by0 - 4),
               (bx0 + 90, by0 - 20)], fill=(198, 11, 30), width=4)
    # small "VOTA" tag
    draw.text((x + w - 12, y + 10), "VOTA", font=font(True, 13),
              fill=(255, 255, 255), anchor="ra")


def draw_pakistan(draw, x, y, w, h):
    """Desert dusk, dunes and a small convoy."""
    vband(draw, (x, y, x + w, y + h), (64, 32, 72), (232, 122, 48))
    draw.ellipse([x + w - 78, y + 12, x + w - 34, y + 56], fill=(255, 214, 130))
    # dunes
    draw.ellipse([x - 60, y + 78, x + 190, y + 150], fill=(196, 138, 66))
    draw.ellipse([x + 130, y + 92, x + w + 60, y + 150], fill=(172, 112, 52))
    # three trucks
    for i, tx in enumerate((x + 34, x + 128, x + 222)):
        ty = y + 96 + (i % 2) * 6
        body = (150, 168, 60) if i != 1 else (110, 132, 46)
        draw.rectangle([tx, ty, tx + 52, ty + 18], fill=body)
        draw.rectangle([tx + 38, ty - 10, tx + 52, ty], fill=body)
        draw.rectangle([tx + 42, ty - 7, tx + 49, ty - 1], fill=(180, 220, 240))
        draw.ellipse([tx + 8, ty + 16, tx + 18, ty + 26], fill=(20, 22, 28))
        draw.ellipse([tx + 34, ty + 16, tx + 44, ty + 26], fill=(20, 22, 28))
    # green flag on the lead truck
    draw.line([(x + 40, y + 66), (x + 40, y + 96)], fill=(230, 230, 230), width=2)
    draw.polygon([(x + 40, y + 66), (x + 66, y + 71), (x + 40, y + 77)],
                 fill=(1, 65, 28))


def draw_cop31(draw, x, y, w, h):
    """Factory smokestacks beside a small globe."""
    vband(draw, (x, y, x + w, y + h), (12, 52, 58), (20, 96, 92))
    # globe
    cx, cy, r = x + 62, y + 62, 40
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(38, 110, 170))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 210, 230), width=2)
    draw.arc([cx - r, cy - r, cx + r, cy + r], 300, 60, fill=(150, 210, 230), width=2)
    draw.ellipse([cx - r + 8, cy - r + 10, cx - 2, cy - 2], fill=(70, 170, 110))
    draw.ellipse([cx + 4, cy + 6, cx + r - 8, cy + r - 10], fill=(70, 170, 110))
    # factory
    fx0, fy1 = x + 150, y + 118
    draw.rectangle([fx0, y + 78, fx0 + 130, fy1], fill=(30, 38, 54))
    draw.rectangle([fx0 + 8, y + 66, fx0 + 26, y + 80], fill=(30, 38, 54))
    draw.rectangle([fx0 + 100, y + 84, fx0 + 128, fy1], fill=(44, 54, 74))
    for sx in (fx0 + 34, fx0 + 62, fx0 + 90):
        draw.rectangle([sx, y + 40, sx + 14, y + 80], fill=(52, 62, 84))
    # smoke puffs
    for i, (sx, sy, sr) in enumerate(((fx0 + 41, y + 26, 12),
                                      (fx0 + 69, y + 16, 15),
                                      (fx0 + 97, y + 26, 12))):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 158, 172))
    # red cross over the smoke = no deal
    draw.line([(x + w - 34, y + 12), (x + w - 12, y + 34)], fill=RED, width=4)
    draw.line([(x + w - 12, y + 12), (x + w - 34, y + 34)], fill=RED, width=4)


def draw_myanmar(draw, x, y, w, h):
    """Dusk sky, pagoda silhouette and an explosion burst."""
    vband(draw, (x, y, x + w, y + h), (26, 28, 52), (150, 72, 34))
    # explosion burst, upper right
    cx, cy = x + 228, y + 48
    for r, col in ((40, (226, 96, 32)), (28, (246, 158, 52)),
                   (16, (255, 214, 110))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # burst rays
    for dx, dy in ((-46, -14), (-40, 22), (44, -20), (48, 16), (6, -46),
                   (-4, 46)):
        draw.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 200, 90), width=3)
    # smoke puffs
    for sx, sy, sr in ((x + 196, y + 30, 12), (x + 258, y + 26, 14),
                       (x + 268, y + 62, 11)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(96, 92, 104))
    # ground
    draw.rectangle([x, y + h - 12, x + w, y + h], fill=(10, 12, 20))
    # pagoda silhouette, lower left
    px = x + 74
    draw.polygon([(px - 44, y + h), (px + 44, y + h), (px + 34, y + 106),
                  (px - 34, y + 106)], fill=(14, 16, 26))
    draw.polygon([(px - 34, y + 106), (px + 34, y + 106), (px + 26, y + 92),
                  (px - 26, y + 92)], fill=(14, 16, 26))
    draw.polygon([(px - 26, y + 92), (px + 26, y + 92), (px + 18, y + 80),
                  (px - 18, y + 80)], fill=(14, 16, 26))
    draw.rectangle([px - 2, y + 56, px + 2, y + 80], fill=(14, 16, 26))
    draw.ellipse([px - 5, y + 50, px + 5, y + 60], fill=(242, 183, 5))


LEADS = [
    ("SPAIN VOTES IN SNAP ELECTION",
     "Sánchez and Feijóo urge high turnout; polls hint at a sharp shift to the right.",
     draw_spain, GOLD),
    ("PAKISTAN SENDS TROOPS TO SAUDI ARABIA",
     "Bolstering Saudi defences as Houthis threaten ports, power plants and airlines.",
     draw_pakistan, GREEN),
    ("MYANMAR JETS BOMB WEDDING, 21 KILLED",
     "Moe Bye venue bombed; 21 dead, 5 children. A second bomb fell on rescuers.",
     draw_myanmar, RED),
]


def leads(img, draw):
    x0, y0, pw, ph, gap = 8, 64, 320, 236, 8
    for i, (head, sub, art, accent) in enumerate(LEADS):
        x = x0 + i * (pw + gap)
        draw.rounded_rectangle([x, y0, x + pw, y0 + ph], radius=10, fill=PANEL)
        # render the illustration on its own canvas so nothing spills
        # outside the panel, then paste it with a rounded-corner mask
        aw, ah = pw - 12, 132
        art_img = Image.new("RGB", (aw, ah), BG)
        art_draw = ImageDraw.Draw(art_img)
        art(art_draw, 0, 0, aw, ah)
        mask = Image.new("L", (aw, ah), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, aw, ah], radius=8, fill=255)
        img.paste(art_img, (x + 6, y0 + 6), mask)
        draw.rectangle([x, y0 + 140, x + pw, y0 + 143], fill=accent)
        hl = wrap(draw, head, font(True, 19), pw - 24)
        hy = y0 + 150
        for line in hl[:2]:
            draw.text((x + 12, hy), line, font=font(True, 19), fill=WHITE)
            hy += 23
        sl = wrap(draw, sub, font(False, 13), pw - 24)
        sy = y0 + 150 + 2 * 23 + 6
        for line in sl[:2]:
            draw.text((x + 12, sy), line, font=font(False, 13), fill=MUTED)
            sy += 16


FIGURES = [
    ("5.0", "California quake magnitude"),
    ("10 / 110", "killed / wounded, Afghan school blast"),
    ("21", "killed at Myanmar wedding"),
    ("$11.4bn", "Buffett Berkshire transfer"),
    ("1,000,000", "SpaceX satellites approved"),
    ("34", "dead in Ecuador El Niño floods"),
]


def figures(draw):
    # 2 x 3 grid in the right half, beside the map
    x0, y0, bw, bh = 496, 308, 256, 76
    for i, (val, lab) in enumerate(FIGURES):
        col, row = divmod(i, 3)
        x = x0 + col * (bw + 8)
        y = y0 + row * (bh + 6)
        draw.rounded_rectangle([x, y, x + bw, y + bh], radius=8, fill=PANEL2)
        draw.rectangle([x, y, x + bw, y + 3], fill=GOLD)
        draw.text((x + bw // 2, y + 10), val, font=font(True, 20),
                  fill=WHITE, anchor="ma")
        ll = wrap(draw, lab, font(False, 10), bw - 12)
        ly = y + 38
        for line in ll[:2]:
            draw.text((x + bw // 2, ly), line, font=font(False, 10),
                      fill=MUTED, anchor="ma")
            ly += 12


# Simplified continent outlines as (lon, lat) polygons, equirectangular.
CONTINENTS = [
    # North America
    [(-168, 65), (-161, 58), (-152, 60), (-140, 60), (-135, 57), (-130, 54),
     (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20),
     (-97, 16), (-92, 15), (-86, 13), (-83, 9), (-79, 9), (-81, 13),
     (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-97, 26), (-93, 30),
     (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 40),
     (-70, 42), (-68, 45), (-65, 44), (-60, 47), (-55, 52), (-60, 55),
     (-65, 58), (-68, 55), (-72, 58), (-78, 62), (-85, 66), (-92, 66),
     (-95, 69), (-105, 68), (-115, 69), (-125, 70), (-135, 69), (-145, 70),
     (-155, 71), (-165, 68)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -50), (-66, -55),
     (-68, -52), (-65, -45), (-62, -40), (-57, -38), (-52, -33), (-48, -28),
     (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
     (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)],
    # Europe
    [(-9, 43), (-9, 37), (-6, 36), (-2, 37), (0, 38), (3, 42), (7, 44),
     (10, 44), (12, 42), (16, 40), (18, 40), (16, 38), (19, 42), (23, 40),
     (26, 38), (28, 41), (30, 46), (28, 45), (24, 45), (22, 44), (19, 45),
     (14, 45), (12, 44), (8, 44), (4, 43), (0, 40), (-2, 44), (-4, 48),
     (-1, 50), (2, 51), (5, 53), (8, 55), (10, 57), (12, 55), (18, 56),
     (21, 55), (24, 58), (21, 60), (18, 62), (12, 62), (10, 64), (5, 60),
     (5, 58), (10, 59), (18, 59), (24, 59), (28, 62), (30, 65), (30, 70),
     (35, 68), (40, 68), (44, 66), (42, 62), (38, 58), (34, 54), (30, 50),
     (28, 46), (24, 44), (20, 42), (16, 42), (12, 44), (8, 44), (3, 43),
     (-2, 44), (-5, 44), (-9, 44)],
    # Africa
    [(-17, 15), (-16, 20), (-15, 27), (-10, 31), (-6, 34), (0, 36), (10, 37),
     (11, 34), (20, 32), (25, 32), (30, 31), (32, 31), (34, 28), (37, 22),
     (39, 18), (43, 12), (48, 11), (51, 12), (46, 5), (42, 0), (40, -5),
     (40, -12), (36, -18), (33, -26), (28, -33), (20, -35), (17, -32),
     (15, -27), (13, -18), (12, -10), (13, -5), (9, 4), (4, 6), (-8, 5),
     (-13, 8), (-17, 12)],
    # Asia
    [(30, 36), (36, 36), (36, 33), (40, 31), (43, 30), (48, 30), (50, 29),
     (54, 27), (57, 26), (61, 25), (66, 25), (70, 24), (72, 20), (73, 16),
     (76, 10), (77, 8), (80, 7), (80, 10), (84, 18), (88, 22), (91, 22),
     (93, 16), (95, 15), (98, 10), (100, 8), (101, 6), (103, 2), (104, 2),
     (105, 9), (107, 11), (109, 13), (109, 18), (108, 12), (106, 20),
     (108, 22), (110, 20), (114, 22), (118, 25), (120, 28), (122, 32),
     (122, 38), (126, 40), (127, 35), (129, 35), (130, 38), (132, 43),
     (135, 44), (138, 46), (141, 50), (142, 52), (141, 59), (142, 55),
     (143, 60), (150, 60), (156, 52), (158, 56), (160, 60), (162, 58),
     (163, 60), (170, 60), (170, 66), (178, 65), (178, 68), (170, 70),
     (160, 70), (150, 70), (140, 72), (130, 72), (120, 73), (110, 74),
     (100, 76), (90, 75), (80, 73), (70, 72), (60, 70), (50, 69), (40, 68),
     (35, 68), (32, 70), (30, 70), (30, 66), (34, 62), (36, 58), (34, 52),
     (32, 48), (30, 44), (28, 42), (28, 38), (30, 36)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17), (114, -21)],
]

# (name, lat, lon, label?)
PINS = [
    ("Madrid", 40.42, -3.70, True),
    ("Riyadh", 24.71, 46.68, True),
    ("Islamabad", 33.69, 73.05, False),
    ("Kyiv", 50.45, 30.52, True),
    ("Kabul", 34.53, 69.17, True),
    ("California", 36.77, -119.42, True),
    ("Washington DC", 38.90, -77.04, False),
    ("Jerusalem", 31.77, 35.21, False),
    ("Paris", 48.85, 2.35, False),
    ("Brasilia", -15.79, -47.88, True),
]


def world_map(img, draw):
    # proper 2:1 equirectangular aspect (480x240) so continents look right;
    # drawn on its own canvas and pasted with a rounded mask
    mx0, my0, mw, mh = 8, 308, 480, 240
    mimg = Image.new("RGB", (mw, mh), PANEL)
    mdraw = ImageDraw.Draw(mimg)

    def proj(lon, lat):
        px = (lon + 180) / 360.0 * mw
        py = (90 - lat) / 180.0 * mh
        return (px, py)

    for poly in CONTINENTS:
        mdraw.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND)
    for name, lat, lon, show in PINS:
        px, py = proj(lon, lat)
        mdraw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                      outline=WHITE, width=1)
        if show:
            if name == "Madrid":
                mdraw.text((px - 8, py - 6), name, font=font(False, 10),
                           fill=WHITE, anchor="ra")
            else:
                mdraw.text((px + 8, py - 6), name, font=font(False, 10),
                           fill=WHITE, anchor="la")
    # title chip over the top-left corner
    mdraw.rectangle([0, 0, 168, 22], fill=PANEL)
    mdraw.text((12, 4), "WHERE IT HAPPENED", font=font(True, 13), fill=GOLD)
    mask = Image.new("L", (mw, mh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, mw, mh], radius=10, fill=255)
    img.paste(mimg, (mx0, my0), mask)


GRID = [
    ("El Niño floods kill 34 in Ecuador, 47,000 affected", ORANGE),
    ("Afghanistan school blast kills 10, wounds 110", RED),
    ("Myanmar jets bomb Mrauk-U market, 9 killed", RED),
    ("10 killed across Ukraine in near-record drone night", BLUE),
    ("Iran used Starlink in attacks on the US — WaPo", TEAL),
    ("Magnitude 5.0 earthquake hits California", ORANGE),
    ("US closes United Fidelity Bank, 7th failure of 2026", GOLD),
    ("Netanyahu to step aside first in unity deal", BLUE),
    ("FCC approves SpaceX for up to 1m satellites", TEAL),
    ("Houthi missile toward Riyadh intercepted", RED),
    ("Buffett transfers $11.4bn of Berkshire stock", GREEN),
    ("S&P cuts France outlook to negative, keeps A+", GOLD),
    ("Spain beats Great Britain 2-0, Davis Cup final", GREEN),
    ("US disables vessel Pacific Archer in Gulf of Oman", RED),
    ("Hackers breach US Air Force Cloud One platform", ORANGE),
    ("Russia hands over nuclear submarine Perm", BLUE),
    ("Karachi survivor pulled alive after 54 hours", GREEN),
    ("S&P 500 +1.6%, Nasdaq +2.3% in Black Friday rally", GOLD),
    ("Brazil: Lula taps Trabuco as finance minister", GREEN),
    ("Ukraine hits Efremov rubber plant in Tula", RED),
    ("North Korea halts missile deliveries to Russia", BLUE),
    ("Son of Hamas chief survives Gaza City airstrike", RED),
    ("Nearly 1m Americans without power after storm", ORANGE),
    ("EU shuts Russians out of Erasmus+", BLUE),
    ("Sea tribunal rejects Argentina bid on Sea Lion oil", TEAL),
    ("Musk: every US child to get two SpaceX shares", GOLD),
    ("42 US attorneys general move to block Character.AI sale", RED),
]


def grid(draw):
    draw.text((16, 556), "MORE FROM AROUND THE WORLD",
              font=font(True, 13), fill=GOLD)
    draw.text((1008, 556), "29 NOV 2026", font=font(True, 11),
              fill=FAINT, anchor="ra")
    y0, row_h = 576, 30
    for i, (head, color) in enumerate(GRID):
        col, row = divmod(i, 14)
        x = 16 + col * 508
        y = y0 + row * row_h
        draw.rectangle([x, y + 3, x + 8, y + 11], fill=color)
        draw.text((x + 14, y), head, font=font(False, 13), fill=WHITE)
    draw.text((512, 1002), "Sources: AP, Reuters, USGS, FDIC · Compiled 29 Nov 2026",
              font=font(False, 10), fill=FAINT, anchor="ma")


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    leads(img, draw)
    figures(draw)
    world_map(img, draw)
    grid(draw)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print("wrote", path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
