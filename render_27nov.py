#!/usr/bin/env python3
"""Render the 27 November 2026 front page for the make.fun bounty
news-image-20261127 ("Sum up 27 November's world news in one image").

Build-time only: renders a 1024x1024 newspaper front page to entry.png
using Pillow. No network calls at render time — the three top-story
photos were downloaded beforehand from Wikimedia Commons (see
photos/ and README.md for sources and licences). Deterministic output:
no random values, no timestamps, fixed text and fixed geometry.

Data: research/berita-27nov.md (42 verified stories, Friday
27 November 2026). Facts (names, numbers, places, outcomes) are kept
identical to that file; only the wording of titles/summaries is mine.

DATE CHECK: 27 November 2026 is a FRIDAY (26 Nov was Thursday).
Stories whose event happened on 25 Nov (Rams-Packers, RSF Blue Nile
strike) or 23 Nov (Andy Taylor's death, announced 25 Nov) are dated
with their real date, not relabelled 27 Nov.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 24  # side margin
PAPER = (251, 248, 241)
INK = (17, 17, 17)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
SEA = (214, 228, 240)
LAND = (232, 224, 204)
GREY = (90, 90, 90)
LINE = (210, 205, 195)
BODY = (40, 40, 40)

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
HERE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)


def wrap(text, fnt, width):
    """Split text into lines that fit `width` pixels with font `fnt`."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, cx, y, text, fnt, fill):
    draw.text((cx - fnt.getlength(text) / 2, y), text, font=fnt, fill=fill)


def photo_crop(path, w, h):
    """Centre-crop a photo to exactly (w, h)."""
    img = Image.open(path).convert("RGB")
    iw, ih = img.size
    scale = max(w / iw, h / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    img = img.resize((nw, nh), Image.LANCZOS)
    x0 = (nw - w) // 2
    y0 = (nh - h) // 2
    return img.crop((x0, y0, x0 + w, y0 + h))


# ---------------------------------------------------------------- data
# Headline stories 1-3: (number, title, summary, photo file, photo label)
TOP_STORIES = [
    (
        "1",
        "EU BUDGET DEADLOCK IN BRUSSELS",
        "EU leaders fail to agree the \u20ac1.58tn budget and \u20ac45bn "
        "Ukraine loan; France and Germany want a deal by year-end.",
        "brussels.jpg",
        "BRUSSELS",
    ),
    (
        "2",
        "RUSSIA HITS KYIV WITH 113 DRONES",
        "Missiles and 113 drones hit Kyiv and Kharkiv overnight; "
        "3 killed. Zelenskyy warns of a bigger attack on the grid.",
        "kyiv.jpg",
        "KYIV",
    ),
    (
        "3",
        "ISRAEL STRIKES GAZA DESPITE CEASEFIRE",
        "Israeli strikes kill 9\u201310 Palestinians on 26 Nov, "
        "including a Hamas deputy education minister, as the "
        "ceasefire frays.",
        "gaza.jpg",
        "GAZA CITY",
    ),
]

# Stories 4-42, region-ordered: (number, region, title)
GRID = [
    (6, "EUROPE", "IAEA seeks local ceasefire to repair Zaporizhzhia power line \u2014 28th blackout"),
    (11, "EUROPE", "Duterte ICC trial opens Monday \u2014 85 murder counts, families seek justice"),
    (12, "EUROPE", "UK contacts 100,000 reservists for first time since the Cold War"),
    (13, "EUROPE", "Sweden's centre-right to table joint budget on Friday"),
    (18, "EUROPE", "Diesel tanker capsizes off Ibiza, 1 dead; Spain races to stop oil spill"),
    (4, "MIDDLE EAST", "Iranian drone strike on Kuwait kills 2 Italian technicians, wounds 4"),
    (5, "MIDDLE EAST", "Houthis hit Ras Tanura refinery; Saudi coalition strikes Hodeidah port"),
    (14, "MIDDLE EAST", "Israel's Yashar and Democrats sign coalition deal \u2014 Netanyahu's rivals unite"),
    (15, "MIDDLE EAST", "Israeli judge urges dropping gravest Netanyahu charge; PM says case 'collapsed'"),
    (7, "AMERICAS", "Trump: Putin can come to the G20 in Florida 'if he wants'"),
    (8, "AMERICAS", "Trump and NATO chief Rutte press Russia not to widen the Ukraine war"),
    (9, "AMERICAS", "US approves $622m F-16 support package for Ukraine, paid by Europe"),
    (22, "AMERICAS", "Winter storm disrupts US Thanksgiving travel; Macy's parade moved"),
    (36, "AMERICAS", "Pope Leo XIV to vote by mail in US midterms \u2014 dual US\u2013Vatican citizen"),
    (10, "ASIA-PACIFIC", "NZ final count: ruling coalition 65/130 \u2014 hung parliament, Opportunity decides"),
    (17, "ASIA-PACIFIC", "Bangkok refinery blast injures 9, four critical; all units shut"),
    (19, "ASIA-PACIFIC", "Hong Kong marks one year since the deadly high-rise fire"),
    (20, "ASIA-PACIFIC", "Mayon Volcano erupts in the Philippines \u2014 residents fear a bigger blast"),
    (21, "ASIA-PACIFIC", "Indonesia: M5.5 quake off Sumbawa; Mount Slamet raised to Level II alert"),
    (26, "ASIA-PACIFIC", "2nd Test: New Zealand 77\u20131 at lunch on day one vs India in Christchurch"),
    (31, "ASIA-PACIFIC", "Japan eyes \u00a556.3tn five-year defence plan, below the military's ask"),
    (37, "ASIA-PACIFIC", "Bangladesh police fire tear gas at garment workers protesting over pay"),
    (38, "ASIA-PACIFIC", "Australia and Solomon Islands sign broad pact to counter China"),
    (39, "ASIA-PACIFIC", "Vietnam rushes to lock in a US trade deal after Trump's new tariffs"),
    (40, "ASIA-PACIFIC", "Taiwan reports cyberattacks on officials ahead of local elections on 28 Nov"),
    (16, "AFRICA", "Cairo fuel tanker explosion kills 31, injures 20+; driver arrested"),
    (41, "AFRICA", "Guinea-Bissau junta delays elections to Nov 2028 \u2014 two years late"),
    (42, "AFRICA", "RSF drone strike in Blue Nile kills 19 (25 Nov) \u2014 reported 25\u201326 Nov"),
    (32, "ECONOMY", "Japan Tobacco up 2% on Imperial Brands takeover talk; Altria mulls cash bid"),
    (33, "ECONOMY", "Asian shares steady after a bruising month; Brent near $96, up 3.9% on week"),
    (34, "ECONOMY", "Bank of Japan: policymakers must guard against digital-money and AI risks"),
    (27, "TECH", "FCC lets SpaceX launch up to 1m orbital AI data-centre satellites \u2014 astronomers protest"),
    (28, "TECH", "Nvidia: Jensen Huang reinstated as CEO; Trump 'a little concerned' as market slid 4%"),
    (29, "TECH", "Huawei found guilty in US over Iran sanctions breaches and trade-secret theft"),
    (30, "TECH", "OpenAI admits GPT-6.2 billing bug; DeepL launches Aure v2 voice translation in Tokyo"),
    (23, "SPORT & CULTURE", "Eagles erase 21 points, stun Cowboys 39\u201338 \u2014 59-yard FG with 2 seconds left"),
    (24, "SPORT & CULTURE", "Bears beat Lions 39\u201335 \u2014 Odunze TD with 3 seconds left; Bears top NFC North"),
    (25, "SPORT & CULTURE", "Rams beat Packers 26\u201313 in the first Thanksgiving Eve game ever (25 Nov)"),
    (35, "SPORT & CULTURE", "Duran Duran guitarist Andy Taylor dies at 65 (died 23 Nov, announced 25 Nov)"),
]

REGION_ORDER = [
    "EUROPE", "MIDDLE EAST", "AMERICAS", "ASIA-PACIFIC", "AFRICA",
    "ECONOMY", "TECH", "SPORT & CULTURE",
]

# The day in numbers: (big figure, label)
NUMBERS = [
    ("113", "Russian drones in the overnight attack on Ukraine"),
    ("65/130", "seats for NZ's ruling coalition \u2014 one short of a majority"),
    ("$96", "Brent crude, up 3.9% on the week as Mideast tension rises"),
    ("31", "people killed in the Cairo fuel tanker fire"),
    ("39\u201338", "Eagles stun Cowboys \u2014 59-yard FG, 2 seconds left"),
    ("\u20ac1.58tn", "EU budget 2028\u20132034 still deadlocked in Brussels"),
]

# Map pins: (lat, lon, label for the key). Cairo is NOT pinned: its pin
# would sit ~9 px from Gaza's. Dhaka (garment protest) takes that slot.
PINS = [
    (50.85, 4.35, "Brussels \u2014 EU budget deadlock"),
    (50.45, 30.52, "Kyiv \u2014 Russian missile & drone attack"),
    (31.50, 34.47, "Gaza \u2014 Israeli strikes kill 9\u201310"),
    (26.65, 50.06, "Ras Tanura \u2014 Houthi refinery attack"),
    (-41.29, 174.78, "Wellington \u2014 hung parliament"),
    (13.76, 100.50, "Bangkok \u2014 refinery blast, 9 hurt"),
    (22.32, 114.17, "Hong Kong \u2014 fire anniversary"),
    (13.14, 123.73, "Mayon \u2014 volcano erupts"),
    (40.71, -74.01, "New York \u2014 Thanksgiving storm"),
    (23.81, 90.41, "Dhaka \u2014 garment workers gassed"),
    (11.76, 34.35, "Blue Nile \u2014 RSF drone strike kills 19"),
]

DATE_CHECK_BODY = (
    "Not 27 November, so left out: Bills vs Chiefs final score \u2014 game "
    "still in progress at research time and scores online conflicted \u00b7 "
    "'Mount Merapi erupts again' \u2014 only on a mirror site, text recycled "
    "from 2010 \u00b7 '300+ Russian soldiers killed in Mali' \u2014 unverified, "
    "no primary source \u00b7 '16 Gaza schoolchildren killed' \u2014 unverified. "
    "Dated as they happened, not as 27 Nov: Rams\u2013Packers 25 Nov, Andy "
    "Taylor died 23 Nov, RSF Blue Nile strike 25 Nov."
)

SOURCES = (
    "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 USA Today \u00b7 Fox News \u00b7 "
    "The Philadelphia Eagles \u00b7 Mildgrim News \u00b7 PiQ Markets \u00b7 The "
    "Munich Eye \u00b7 APEX World News \u00b7 AGI Hunt \u00b7 KIMKJ \u00b7 Council "
    "on Foreign Relations \u00b7 Dabanga \u00b7 VolcanoDiscovery \u00b7 BMKG \u00b7 "
    "Asahi. Photos: Wikimedia Commons (see README). "
    "All stories from Friday 27 Nov 2026; events of 25\u201326 Nov dated as "
    "they happened. Built by @drac-ximer."
)

# Continent outlines (lon, lat) — drawn as polygons, equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-70, 62), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-85, 20), (-90, 14), (-95, 16), (-100, 20), (-105, 22),
     (-110, 28), (-115, 32), (-120, 34), (-125, 40), (-125, 48),
     (-135, 58), (-150, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-25, 70), (-30, 76),
     (-45, 76), (-58, 70), (-60, 64)],
    [(-80, 10), (-75, 12), (-70, 12), (-60, 8), (-50, 4), (-45, 0),
     (-40, -5), (-35, -8), (-40, -15), (-45, -22), (-50, -28), (-55, -35),
     (-60, -40), (-65, -45), (-70, -52), (-73, -45), (-75, -35),
     (-78, -25), (-80, -15), (-82, -5), (-80, 5)],
    [(-17, 15), (-15, 25), (-10, 30), (-5, 35), (0, 36), (10, 37),
     (15, 32), (20, 32), (30, 31), (35, 28), (40, 20), (43, 12), (48, 10),
     (51, 12), (45, 5), (40, -2), (38, -10), (35, -18), (32, -25),
     (28, -32), (20, -35), (15, -30), (12, -18), (10, -5), (8, 4), (0, 5),
     (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 55),
     (10, 58), (12, 60), (18, 62), (20, 65), (25, 70), (30, 70), (40, 68),
     (50, 69), (60, 70), (70, 72), (80, 73), (90, 75), (100, 76),
     (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69),
     (170, 66), (178, 65), (170, 60), (162, 58), (158, 52), (150, 45),
     (142, 40), (140, 35), (135, 33), (130, 31), (127, 35), (122, 38),
     (120, 32), (115, 25), (110, 20), (108, 12), (105, 8), (100, 8),
     (98, 12), (95, 16), (92, 20), (88, 22), (85, 19), (80, 15), (77, 8),
     (75, 12), (72, 20), (68, 23), (65, 25), (60, 25), (57, 26), (54, 27),
     (52, 28), (50, 30), (48, 30), (46, 32), (44, 35), (42, 38), (40, 40),
     (38, 42), (35, 42), (33, 40), (30, 38), (28, 38), (26, 38), (23, 36),
     (20, 38), (18, 40), (15, 40), (12, 42), (10, 44), (8, 44), (5, 43),
     (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (134, 34), (137, 35), (139, 37), (141, 39),
     (141, 42), (143, 44), (145, 44), (142, 42), (140, 38), (138, 35),
     (136, 33), (133, 32)],
    [(95, 5), (100, 0), (104, -3), (106, -6), (103, -5), (100, 0)],
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -4),
     (110, -2)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (146, -8),
     (141, -8), (136, -4), (132, -2)],
    [(105, -6), (110, -7), (114, -7), (114, -8), (108, -8), (105, -7)],
    [(119, 0), (121, 1), (123, 0), (121, -2), (120, -4), (119, -2)],
    [(114, -22), (114, -30), (115, -33), (118, -35), (124, -33),
     (130, -32), (135, -35), (138, -35), (140, -38), (145, -38),
     (150, -37), (153, -32), (153, -27), (150, -22), (146, -19),
     (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20)],
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
     (175, -40), (172, -43), (168, -46)],
]


# ------------------------------------------------------------ sections

def draw_masthead(draw):
    centred(draw, W // 2, 8, "THE WORLD TODAY", SERIF_B(54), INK)
    draw.line([(M, 74), (W - M, 74)], fill=INK, width=2)
    draw.text((M, 80), "FRIDAY, 27 NOVEMBER 2026",
              font=SANS_B(13), fill=INK)
    right = "42 STORIES  \u00b7  8 REGIONS  \u00b7  ONE DAY"
    draw.text((W - M - SANS_B(13).getlength(right), 80), right,
              font=SANS_B(13), fill=INK)
    # red date band
    draw.rectangle([M, 98, W - M, 126], fill=RED)
    centred(draw, W // 2, 105,
            "THE DAY IN WORLD NEWS  \u2014  FRIDAY 27 NOVEMBER 2026",
            SANS_B(15), (255, 255, 255))
    # region counts, counted from the data
    counts = {}
    for _, region, _ in GRID:
        counts[region] = counts.get(region, 0) + 1
    counts["EUROPE"] += 2  # headlines 1 and 2 (Brussels, Kyiv)
    counts["MIDDLE EAST"] += 1  # headline 3 (Gaza)
    parts = ["%s %d" % (r, counts[r]) for r in REGION_ORDER if counts.get(r)]
    centred(draw, W // 2, 132, "   \u00b7   ".join(parts), SANS_B(12), INK)


def draw_numbers(draw):
    draw.text((M, 156), "THE DAY IN NUMBERS", font=SANS_B(14), fill=RED)
    box_w = (976 - 5 * 8) // 6
    y0, y1 = 176, 222
    for i, (big, label) in enumerate(NUMBERS):
        bx = M + i * (box_w + 8)
        draw.rectangle([bx, y0, bx + box_w, y1], outline=INK, width=1)
        draw.text((bx + 8, y0 + 4), big, font=SANS_B(18), fill=INK)
        draw_wrapped(draw, bx + 8, y0 + 25, label, SANS(9), box_w - 14,
                     GREY, 10)


def draw_top_stories(img, draw):
    draw.text((M, 232), "TOP STORIES", font=SANS_B(14), fill=RED)
    card_w = (976 - 24) // 3
    card_y, card_h = 250, 164
    photo_h = 80
    for i, (num, title, summary, photo, label) in enumerate(TOP_STORIES):
        cx = M + i * (card_w + 12)
        draw.rectangle([cx, card_y, cx + card_w, card_y + card_h],
                       outline=INK, width=1)
        ph = photo_crop(os.path.join(HERE, "photos", photo),
                        card_w - 2, photo_h)
        img.paste(ph, (cx + 1, card_y + 1))
        # photo label chip, top-left of the photo
        lab = SANS_B(10)
        lw = lab.getlength(label)
        draw.rectangle([cx + 5, card_y + 5, cx + 13 + lw, card_y + 19],
                       fill=(0, 0, 0))
        draw.text((cx + 9, card_y + 6), label, font=lab,
                  fill=(255, 255, 255))
        draw.text((cx + 8, card_y + 86), num, font=SERIF_B(20), fill=RED)
        title_lines = wrap(title, SERIF_B(16), card_w - 38)
        ty = card_y + 86
        for line in title_lines:
            draw.text((cx + 30, ty), line, font=SERIF_B(16), fill=INK)
            ty += 19
        draw_wrapped(draw, cx + 8, ty + 3, summary, SANS(11), card_w - 16,
                     BODY, 13)
    return card_y + card_h


def draw_map(draw, y0):
    """World map, height 110, equirectangular, with 11 numbered pins."""
    draw.text((M, y0), "WHERE IT HAPPENED", font=SANS_B(14), fill=RED)
    map_y0, map_y1 = y0 + 18, y0 + 128
    draw.rectangle([M, map_y0, W - M, map_y1], fill=SEA, outline=INK, width=1)

    def px(lon):
        return M + (lon + 180) / 360.0 * 976

    def py(lat):
        return map_y0 + (85 - lat) / 145.0 * 110

    # graticule every 30 degrees
    for lon in range(-180, 181, 30):
        x = px(lon)
        draw.line([(x, map_y0), (x, map_y1)], fill=(190, 205, 220), width=1)
    for lat in range(-60, 86, 30):
        y = py(lat)
        draw.line([(M, y), (W - M, y)], fill=(190, 205, 220), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [(px(lon), py(lat)) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(120, 110, 90))
    # pins — story numbers, in research order
    pin_nums = [1, 2, 3, 5, 10, 17, 19, 20, 22, 37, 42]
    for num, (lat, lon, _label) in zip(pin_nums, PINS):
        x, y = px(lon), py(lat)
        draw.ellipse([x - 9, y - 9, x + 9, y + 9], fill=RED,
                     outline=(255, 255, 255), width=1)
        snum = str(num)
        nf = SANS_B(10 if len(snum) == 1 else 9)
        draw.text((x - nf.getlength(snum) / 2, y - 6), snum, font=nf,
                  fill=(255, 255, 255))
    # pin key, two lines
    key1 = "  \u00b7  ".join("%d. %s" % (n, PINS[i][2])
                            for i, n in enumerate(pin_nums[:6]))
    key2 = "  \u00b7  ".join("%d. %s" % (n, PINS[i][2])
                            for i, n in enumerate(pin_nums[6:], start=6))
    draw.text((M, map_y1 + 4), key1, font=SANS(9), fill=GREY)
    draw.text((M, map_y1 + 15), key2, font=SANS(9), fill=GREY)
    return map_y1 + 26


def draw_also(draw, y0):
    """Stories 4-42, region-ordered, split in half across two columns."""
    draw.text((M, y0), "ALSO ON FRIDAY 27 NOVEMBER",
              font=SANS_B(14), fill=RED)
    col_w = (976 - 20) // 2
    half = (len(GRID) + 1) // 2
    columns = [GRID[:half], GRID[half:]]
    bottom = y0
    for ci, stories in enumerate(columns):
        cx = M + ci * (col_w + 20)
        y = y0 + 18
        last_region = None
        for num, region, title in stories:
            if region != last_region:
                draw.text((cx, y), region, font=SANS_B(10), fill=RED)
                y += 18
                last_region = region
            text = "%d. %s" % (num, title)
            y = draw_wrapped(draw, cx + 12, y, text, SANS(10),
                             col_w - 12, INK, 11)
        bottom = max(bottom, y)
    return bottom


def draw_date_check(draw, y0):
    draw.rectangle([M, y0, W - M, y0 + 56], outline=RED, width=2)
    draw.text((M + 8, y0 + 5), "DATE CHECK \u2014 LEFT OUT ON PURPOSE",
              font=SANS_B(11), fill=RED)
    draw_wrapped(draw, M + 8, y0 + 19, DATE_CHECK_BODY, SANS(10),
                 976 - 16, INK, 12)
    return y0 + 56


def draw_footer(draw, y0):
    draw.line([(M, y0), (W - M, y0)], fill=INK, width=1)
    return draw_wrapped(draw, M, y0 + 4, SOURCES, SANS(8), 976, GREY, 11)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_numbers(draw)
    cards_bottom = draw_top_stories(img, draw)
    map_bottom = draw_map(draw, cards_bottom + 8)
    also_bottom = draw_also(draw, map_bottom + 8)
    dc_bottom = draw_date_check(draw, also_bottom + 8)
    end = draw_footer(draw, dc_bottom + 6)
    assert end <= H, "page overflow: footer ends at y=%d" % end
    return img


def main():
    out = os.environ.get("RENDER_OUT") or os.path.join(HERE, "entry.png")
    img = render()
    img.save(out, "PNG")
    print("wrote %s (%dx%d)" % (out, W, H))


if __name__ == "__main__":
    main()
