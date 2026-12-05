#!/usr/bin/env python3
"""Render the Friday 4 December 2026 world-news entry image (1024x1024).

Charcoal edition: yellow masthead, map on the left, three hero panels on
the right, a cream ALSO band across the middle and ten scene cards below.
Facts come from the verified 4 December pool; earlier events keep their
original dates and the Hormuz story is labelled as an unverified claim.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (22, 24, 28)
PANEL = (33, 37, 44)
PANEL2 = (40, 45, 53)
YELLOW = (250, 204, 21)
AMBER = (245, 158, 11)
CREAM = (246, 236, 214)
INK = (18, 20, 24)
WHITE = (243, 245, 247)
MUTED = (172, 180, 190)
RED = (226, 75, 55)
TEAL = (45, 175, 168)
BLUE = (66, 135, 245)
GREEN = (74, 190, 120)

FONT_DIR = "/usr/share/fonts/truetype"
FONTS = {
    "serif": FONT_DIR + "/noto/NotoSerif-Black.ttf",
    "cond": FONT_DIR + "/noto/NotoSans-CondensedBold.ttf",
    "bold": FONT_DIR + "/noto/NotoSans-Bold.ttf",
    "reg": FONT_DIR + "/noto/NotoSans-Regular.ttf",
    "xbold": FONT_DIR + "/noto/NotoSans-ExtraBold.ttf",
}


def font(kind, size):
    return ImageFont.truetype(FONTS[kind], size)


def wrap(draw, text, fnt, max_width):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, xy, text, fnt, fill, max_width, leading, max_lines=9):
    x, y = xy
    for line in wrap(draw, text, fnt, max_width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, box, fill=PANEL, outline=(70, 78, 90), radius=10, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def badge(draw, cx, cy, number, fill=YELLOW, fg=INK, r=11):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    fnt = font("xbold", 12 if number < 10 else 10)
    draw.text((cx, cy), str(number), font=fnt, fill=fg, anchor="mm")


def pill(draw, x, y, text, fill, fg=INK):
    fnt = font("xbold", 9)
    w = draw.textlength(text, font=fnt) + 14
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=8, fill=fill)
    draw.text((x + w / 2, y + 8), text, font=fnt, fill=fg, anchor="mm")
    return x + w


def scene(draw, box, kind, accent):
    """Small flat illustration per story; shapes only, no stock imagery."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    draw.rounded_rectangle(box, radius=8, fill=(27, 34, 46))
    # horizon bands
    draw.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(24, 42, 52))
    draw.line([x0, y0 + h * 0.62, x1, y0 + h * 0.62], fill=accent, width=2)
    cx, cy = x0 + w / 2, y0 + h / 2
    if kind == "papua":  # mountains over a village
        for i, peak in enumerate((0.18, 0.45, 0.72)):
            px = x0 + w * peak
            draw.polygon([(px - w * 0.22, y0 + h * 0.66), (px, y0 + h * 0.16),
                          (px + w * 0.22, y0 + h * 0.66)], fill=(52, 92, 78) if i != 1 else (66, 112, 92))
        for i in range(5):
            hx = x0 + w * (0.14 + i * 0.17)
            draw.rectangle([hx, y0 + h * 0.74, hx + w * 0.09, y0 + h * 0.88], fill=(214, 178, 120))
            draw.polygon([(hx - 2, y0 + h * 0.74), (hx + w * 0.045, y0 + h * 0.64),
                          (hx + w * 0.09 + 2, y0 + h * 0.74)], fill=RED)
        draw.ellipse([x1 - 26, y0 + 8, x1 - 8, y0 + 26], fill=YELLOW)
    elif kind == "hormuz":  # tanker, mines, fire
        draw.polygon([(x0 + w * 0.12, y0 + h * 0.66), (x0 + w * 0.88, y0 + h * 0.66),
                      (x0 + w * 0.78, y0 + h * 0.82), (x0 + w * 0.24, y0 + h * 0.82)], fill=(196, 70, 52))
        draw.rectangle([x0 + w * 0.30, y0 + h * 0.50, x0 + w * 0.72, y0 + h * 0.66], fill=(226, 232, 238))
        draw.rectangle([x0 + w * 0.74, y0 + h * 0.38, x0 + w * 0.84, y0 + h * 0.66], fill=(240, 244, 248))
        for fx, fh in ((0.38, 0.34), (0.52, 0.46), (0.64, 0.30)):
            draw.polygon([(x0 + w * fx - 9, y0 + h * 0.52), (x0 + w * fx, y0 + h * (0.52 - fh)),
                          (x0 + w * fx + 9, y0 + h * 0.52)], fill=AMBER)
            draw.polygon([(x0 + w * fx - 5, y0 + h * 0.52), (x0 + w * fx, y0 + h * (0.52 - fh * 0.6)),
                          (x0 + w * fx + 5, y0 + h * 0.52)], fill=YELLOW)
        for mx in (0.18, 0.50, 0.84):
            draw.ellipse([x0 + w * mx - 6, y0 + h * 0.86 - 6, x0 + w * mx + 6, y0 + h * 0.86 + 6], fill=INK, outline=WHITE)
    elif kind == "jobs":  # falling payroll bars
        heights = (0.30, 0.42, 0.55, 0.70, 0.34)
        for i, bh in enumerate(heights):
            bx = x0 + w * (0.12 + i * 0.17)
            draw.rectangle([bx, y1 - h * bh - 8, bx + w * 0.11, y1 - 8],
                           fill=TEAL if i < 4 else RED)
        draw.line([x0 + w * 0.10, y0 + h * 0.30, x0 + w * 0.72, y0 + h * 0.18], fill=YELLOW, width=3)
        draw.line([x0 + w * 0.72, y0 + h * 0.18, x0 + w * 0.90, y0 + h * 0.52], fill=RED, width=4)
        draw.polygon([(x0 + w * 0.90, y0 + h * 0.58), (x0 + w * 0.82, y0 + h * 0.44),
                      (x0 + w * 0.94, y0 + h * 0.42)], fill=RED)
        draw.text((x0 + 8, y0 + 6), "-6,000", font=font("xbold", 15), fill=WHITE)
    elif kind in ("sarov", "ukraine"):  # plant + blast / drone
        for i in range(3):
            bx = x0 + w * (0.14 + i * 0.24)
            draw.rectangle([bx, y0 + h * 0.44, bx + w * 0.18, y0 + h * 0.80], fill=(120, 132, 148))
            draw.rectangle([bx + w * 0.06, y0 + h * 0.24, bx + w * 0.12, y0 + h * 0.44], fill=(150, 162, 178))
        draw.polygon([(cx - 16, y0 + h * 0.42), (cx, y0 + h * 0.08), (cx + 16, y0 + h * 0.42)], fill=AMBER)
        draw.polygon([(cx - 8, y0 + h * 0.42), (cx, y0 + h * 0.20), (cx + 8, y0 + h * 0.42)], fill=YELLOW)
        if kind == "ukraine":
            dx, dy = x1 - w * 0.20, y0 + h * 0.20
            draw.line([dx - 14, dy, dx + 14, dy], fill=WHITE, width=3)
            draw.line([dx, dy - 8, dx, dy + 8], fill=WHITE, width=3)
            for ox, oy in ((-16, -8), (16, -8), (-16, 8), (16, 8)):
                draw.ellipse([dx + ox - 5, dy + oy - 5, dx + ox + 5, dy + oy + 5], outline=TEAL, width=2)
    elif kind == "gaza":  # tents in rain
        for i in range(3):
            tx = x0 + w * (0.10 + i * 0.30)
            draw.polygon([(tx, y0 + h * 0.82), (tx + w * 0.13, y0 + h * 0.42),
                          (tx + w * 0.26, y0 + h * 0.82)], fill=(232, 226, 210))
            draw.polygon([(tx + w * 0.09, y0 + h * 0.82), (tx + w * 0.13, y0 + h * 0.58),
                          (tx + w * 0.17, y0 + h * 0.82)], fill=INK)
        for i in range(9):
            rx = x0 + 10 + i * (w - 20) / 8
            draw.line([rx, y0 + 6, rx - 5, y0 + 20], fill=BLUE, width=2)
        draw.rectangle([x0, y0 + h * 0.84, x1, y1], fill=(38, 84, 120))
    elif kind == "transcript":  # two flags, torn document
        draw.rectangle([cx - w * 0.20, y0 + h * 0.14, cx + w * 0.20, y0 + h * 0.86], fill=CREAM)
        for i in range(5):
            ly = y0 + h * (0.28 + i * 0.11)
            draw.line([cx - w * 0.14, ly, cx + w * 0.14, ly], fill=(120, 120, 120), width=2)
        draw.line([cx - w * 0.20, y0 + h * 0.86, cx + w * 0.20, y0 + h * 0.14], fill=RED, width=4)
        draw.rectangle([x0 + 8, y0 + 10, x0 + 34, y0 + 26], fill=BLUE)
        draw.rectangle([x1 - 34, y0 + 10, x1 - 8, y0 + 26], fill=RED)
    elif kind == "rbi":  # bank + percent
        draw.polygon([(x0 + w * 0.12, y0 + h * 0.34), (cx, y0 + h * 0.12), (x0 + w * 0.88, y0 + h * 0.34)], fill=YELLOW)
        for i in range(4):
            bx = x0 + w * (0.18 + i * 0.19)
            draw.rectangle([bx, y0 + h * 0.40, bx + w * 0.09, y0 + h * 0.78], fill=WHITE)
        draw.rectangle([x0 + w * 0.10, y0 + h * 0.80, x0 + w * 0.90, y0 + h * 0.88], fill=YELLOW)
        draw.text((cx, y0 + h * 0.27), "%", font=font("xbold", 16), fill=INK, anchor="mm")
    elif kind == "bitcoin":
        draw.ellipse([cx - h * 0.30, cy - h * 0.30, cx + h * 0.30, cy + h * 0.30], fill=AMBER, outline=YELLOW, width=3)
        draw.text((cx, cy), "B", font=font("xbold", int(h * 0.38)), fill=WHITE, anchor="mm")
        pts = [(x0 + 8, y0 + h * 0.24), (x0 + w * 0.34, y0 + h * 0.36),
               (x0 + w * 0.62, y0 + h * 0.30), (x1 - 10, y0 + h * 0.66)]
        draw.line(pts, fill=RED, width=3)
    elif kind == "openai":  # chip
        draw.rounded_rectangle([cx - h * 0.30, cy - h * 0.30, cx + h * 0.30, cy + h * 0.30], radius=8, fill=(30, 90, 84), outline=TEAL, width=3)
        draw.text((cx, cy), "AI", font=font("xbold", int(h * 0.30)), fill=WHITE, anchor="mm")
        for i in range(4):
            t = -0.22 + i * 0.15
            draw.line([cx + h * t, cy - h * 0.44, cx + h * t, cy - h * 0.30], fill=TEAL, width=3)
            draw.line([cx + h * t, cy + h * 0.30, cx + h * t, cy + h * 0.44], fill=TEAL, width=3)
            draw.line([cx - h * 0.44, cy + h * t, cx - h * 0.30, cy + h * t], fill=TEAL, width=3)
            draw.line([cx + h * 0.30, cy + h * t, cx + h * 0.44, cy + h * t], fill=TEAL, width=3)
    elif kind == "yoon":  # scales of justice
        draw.line([cx, y0 + h * 0.16, cx, y0 + h * 0.78], fill=YELLOW, width=4)
        draw.line([x0 + w * 0.18, y0 + h * 0.26, x0 + w * 0.82, y0 + h * 0.26], fill=YELLOW, width=4)
        for sx in (x0 + w * 0.18, x0 + w * 0.82):
            draw.line([sx, y0 + h * 0.26, sx - w * 0.10, y0 + h * 0.52], fill=WHITE, width=2)
            draw.line([sx, y0 + h * 0.26, sx + w * 0.10, y0 + h * 0.52], fill=WHITE, width=2)
            draw.arc([sx - w * 0.12, y0 + h * 0.44, sx + w * 0.12, y0 + h * 0.66], 0, 180, fill=AMBER, width=4)
        draw.rectangle([cx - w * 0.16, y0 + h * 0.80, cx + w * 0.16, y0 + h * 0.88], fill=YELLOW)
    elif kind == "sub":  # submarine
        draw.rounded_rectangle([x0 + w * 0.10, cy - h * 0.14, x0 + w * 0.86, cy + h * 0.16], radius=max(2, int(h * 0.09)), fill=(52, 64, 78), outline=(150, 170, 190), width=2)
        draw.rectangle([cx - w * 0.08, cy - h * 0.34, cx + w * 0.08, cy - h * 0.12], fill=(52, 64, 78), outline=(150, 170, 190))
        draw.polygon([(x0 + w * 0.86, cy), (x0 + w * 0.97, cy - h * 0.20), (x0 + w * 0.97, cy + h * 0.20)], fill=(52, 64, 78))
        for i in range(4):
            px = x0 + w * (0.24 + i * 0.15)
            draw.ellipse([px - 4, cy - 4, px + 4, cy + 4], fill=YELLOW)
        for i in range(6):
            wx = x0 + 10 + i * (w - 20) / 5
            draw.arc([wx - 12, y1 - 18, wx + 12, y1 - 2], 180, 360, fill=TEAL, width=2)
    elif kind == "saudi":  # missile + shield arc
        draw.arc([x0 + w * 0.08, y0 + h * 0.10, x0 + w * 0.92, y0 + h * 0.94], 180, 360, fill=TEAL, width=4)
        draw.line([x0 + w * 0.16, y0 + h * 0.84, cx, y0 + h * 0.30], fill=WHITE, width=4)
        draw.polygon([(cx, y0 + h * 0.16), (cx - 10, y0 + h * 0.36), (cx + 10, y0 + h * 0.36)], fill=RED)
        draw.ellipse([cx - 16, y0 + h * 0.14, cx + 16, y0 + h * 0.14 + 32], outline=AMBER, width=3)
        for i in range(3):
            bx = x0 + w * (0.30 + i * 0.20)
            draw.rectangle([bx, y0 + h * 0.66, bx + w * 0.12, y0 + h * 0.88], fill=(214, 196, 150))


LAND = [
    [(0.03, 0.30), (0.10, 0.18), (0.20, 0.12), (0.28, 0.16), (0.30, 0.24), (0.26, 0.34),
     (0.22, 0.42), (0.18, 0.48), (0.14, 0.44), (0.10, 0.38), (0.05, 0.36)],                    # N America
    [(0.20, 0.52), (0.27, 0.55), (0.29, 0.66), (0.26, 0.82), (0.22, 0.92), (0.20, 0.78),
     (0.18, 0.62)],                                                                          # S America
    [(0.45, 0.22), (0.52, 0.15), (0.58, 0.18), (0.57, 0.28), (0.52, 0.33), (0.47, 0.31),
     (0.45, 0.27)],                                                                          # Europe
    [(0.46, 0.38), (0.56, 0.36), (0.60, 0.46), (0.57, 0.66), (0.52, 0.78), (0.48, 0.64),
     (0.45, 0.50)],                                                                          # Africa
    [(0.57, 0.16), (0.72, 0.10), (0.88, 0.14), (0.92, 0.24), (0.86, 0.34), (0.80, 0.40),
     (0.76, 0.52), (0.72, 0.44), (0.66, 0.46), (0.62, 0.36), (0.57, 0.28)],                    # Asia
    [(0.80, 0.66), (0.90, 0.64), (0.93, 0.74), (0.86, 0.82), (0.80, 0.76)],                    # Australia
    [(0.86, 0.52), (0.94, 0.50), (0.96, 0.56), (0.88, 0.59)],                                  # Papua island
]
PINS = {1: (0.905, 0.545), 2: (0.578, 0.232), 3: (0.552, 0.278), 4: (0.562, 0.362),
        5: (0.628, 0.388), 6: (0.482, 0.262), 7: (0.175, 0.320), 8: (0.688, 0.425),
        9: (0.335, 0.600), 10: (0.102, 0.338), 11: (0.796, 0.356), 12: (0.834, 0.298),
        13: (0.588, 0.408)}


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    panel(draw, box, fill=(26, 33, 43))
    draw.text((x0 + 14, y0 + 10), "WORLD MAP", font=font("xbold", 16), fill=YELLOW)
    draw.text((x1 - 14, y0 + 12), "PINS 1-13", font=font("bold", 11), fill=MUTED, anchor="ra")
    mx0, my0, mx1, my1 = x0 + 10, y0 + 38, x1 - 10, y1 - 58
    for i in range(1, 6):
        gx = mx0 + (mx1 - mx0) * i / 6
        draw.line([gx, my0, gx, my1], fill=(42, 54, 68), width=1)
        gy = my0 + (my1 - my0) * i / 6
        draw.line([mx0, gy, mx1, gy], fill=(42, 54, 68), width=1)
    for poly in LAND:
        pts = [(mx0 + (mx1 - mx0) * px, my0 + (my1 - my0) * py) for px, py in poly]
        draw.polygon(pts, fill=(96, 116, 102), outline=(140, 160, 140))
    for num, (px, py) in PINS.items():
        cx, cy = mx0 + (mx1 - mx0) * px, my0 + (my1 - my0) * py
        fill = RED if num in (1, 2, 5) else YELLOW
        fg = WHITE if num in (1, 2, 5) else INK
        badge(draw, cx, cy, num, fill=fill, fg=fg, r=10)
    legend = ("1 Papua  2 Sarov  3 Ukraine  4 Gaza  5 Hormuz CLAIM  6 Paris/Moscow  "
              "7 US jobs  8 India  9 Bitcoin  10 OpenAI  11 Seoul court  12 N Korea sub  13 Saudi")
    block(draw, (x0 + 14, y1 - 50), legend, font("reg", 10), MUTED, x1 - x0 - 28, 14, max_lines=3)


HEROES = [
    (1, "INDONESIA · PAPUA", "OFFICIAL", RED, "papua", "PAPUA TOLL REACHES 64",
     "Police said Friday 62 died in Papua, 2 in Kendari; 69 injured, 11,111 displaced. "
     "Wamena: 39 dead. Main unrest 1-2 Dec.", "Reuters · AP"),
    (5, "IRAN · HORMUZ", "CLAIM — UNVERIFIED", RED, "hormuz", "HORMUZ: 3 TANKERS 'MINED'",
     "IRGC claimed Friday 3 tankers hit mines overnight and burned — 2 north of Khasab, 1 near "
     "Musandam. Unverified; no names.", "AP · Arab News"),
    (7, "UNITED STATES · JOBS", "OFFICIAL", TEAL, "jobs", "US PAYROLLS FALL 6,000",
     "November payrolls fell 6,000 vs +90,000 forecast; unemployment 4.1% to 4.0% as labour "
     "force shrank. Oct revised +144,000.", "Reuters · BLS"),
]

CARDS = [
    (2, "RUSSIA · NUCLEAR SITE", "sarov", RED, "5 DEAD AT SAROV ARMS SITE",
     "Thu night 3 Dec blast, revealed Fri. Powder charge exploded; conventional site, radiation normal.", "Reuters · AP"),
    (3, "UKRAINE · WAR", "ukraine", AMBER, "UKRAINE HITS EXPLOSIVES PLANT",
     "Kyiv said it struck the Sverdlov plant in Dzerzhinsk overnight into Fri; 2 industrial sites damaged.", "Reuters · Ukraine GS"),
    (4, "GAZA · AID", "gaza", BLUE, "GAZA CAMPS 'DISASTER ZONES'",
     "Winter committee Fri urged a move to higher ground. 22,500 flooded tents was Thursday's figure.", "Anadolu · ANTARA"),
    (6, "RUSSIA · UK/FRANCE", "transcript", BLUE, "TRANSCRIPT ROW ESCALATES",
     "UK envoy Nigel Casey told Moscow Fri the Burnham-Macron transcript is fake; France summoned a Russian official.", "Reuters · AP"),
    (8, "INDIA · RATES", "rbi", GREEN, "RBI RAISES RATE TO 6.00%",
     "+50bp from 5.50%, MPC voted 5-1. October retail inflation 6.09%, above the 6% tolerance cap.", "RBI · Reuters"),
    (9, "MARKETS · CRYPTO", "bitcoin", AMBER, "BITCOIN TESTS $50,000",
     "Friday snapshot near $51,100, lowest since Aug 2024. US spot Bitcoin ETFs lost $715.6m on Thu.", "CoinDesk · Reuters"),
    (10, "TECH · OPENAI", "openai", TEAL, "OPENAI REVENUE FLAT ~$50BN",
     "WSJ: annualised revenue to Nov flat ~2 months, ~20% below Q4 target. Nvidia fell ~4% early.", "WSJ · Investopedia"),
    (11, "S KOREA · COURTS", "yoon", YELLOW, "YOON SENTENCE CUT TO 23 YEARS",
     "Seoul appeals court Fri cut 30 to 23 years in the N Korea drone case; Kim 23, Yeo 10 years.", "Reuters · Yonhap"),
    (12, "N KOREA · SUBMARINE", "sub", BLUE, "N KOREA NUCLEAR SUB NEARS END",
     "Seoul intel revealed Fri: 8,700-ton boat's exterior in final construction; reactor readiness unclear.", "Reuters · Yonhap"),
    (13, "SAUDI · HOUTHI", "saudi", TEAL, "SAUDI INTERCEPTS HOUTHI MISSILE",
     "Cruise missile toward Riyadh region stopped Fri, second straight night. Debris injuries were Thu.", "Al Jazeera · SPA"),
]

ALSO = [
    (14, "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28 — OECD · Reuters"),
    (15, "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs — Reuters · MLex"),
    (16, "Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters · CNA"),
    (17, "Abby Choi ex-husband and 2 ex-in-laws jailed for life, Hong Kong — AP · BBC"),
    (18, "Ethiopia parliament brings amended constitution into force 8 Dec — Abay/Fana · EBC"),
    (19, "France-UK Paris talks with ~40 states on Russia 'shadow fleet' — Reuters · Le Monde"),
    (20, "Estonia: would close the Baltic to Russia if EU/NATO attacked — RND · DW"),
    (21, "Kyiv mourning day; power sometimes 700MW of 1,600MW needed — Reuters · SRN"),
    (22, "Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi — SANA · MEE"),
    (23, "Trump: Putin unlikely at Florida G20 14-15 Dec; senior official sent — AP · NYP"),
    (24, "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters · AP"),
    (25, "Japan weighs ¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan — Reuters"),
    (26, "France to back EU authorisation for Tesla assisted driving; vote 15 Dec — Reuters"),
    (27, "Six EU public banks plan at least €500m defence infrastructure funds — Reuters"),
    (28, "Tesla sends assisted-driving upgrade to some China models Fri — Reuters · CNC"),
    (29, "Kioxia files for US listing; buyback up to 25% for ¥2.2tn — Reuters · Morningstar"),
    (30, "AirAsia carbon surcharge RM2-RM15 on intl flights from 15 Jan — Reuters · AFP"),
    (31, "Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — HBL · TradeBrains"),
]


def render(path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # --- yellow masthead ---
    d.rectangle([0, 0, W, 92], fill=YELLOW)
    d.text((18, 10), "T H E   W O R L D   I N   O N E   D A Y", font=font("xbold", 13), fill=INK)
    d.text((16, 30), "FRIDAY 4 DECEMBER 2026", font=font("serif", 44), fill=INK)
    d.rounded_rectangle([806, 12, 1008, 80], radius=8, fill=INK)
    d.text((907, 20), "31 STORIES", font=font("xbold", 21), fill=YELLOW, anchor="ma")
    d.text((907, 48), "13 PINNED · 18 ALSO", font=font("bold", 11), fill=WHITE, anchor="ma")
    d.text((907, 63), "DATE-CHECKED", font=font("bold", 11), fill=TEAL, anchor="ma")
    # --- ticker ---
    d.rectangle([0, 92, W, 118], fill=(12, 13, 16))
    d.text((512, 105), "FRIDAY 4 DECEMBER 2026  •  US PAYROLLS -6,000  •  BITCOIN TESTS $50,000  •  "
           "RBI 6.00%  •  HORMUZ = CLAIM, UNVERIFIED  •  PAPUA TOLL 64",
           font=font("cond", 15), fill=YELLOW, anchor="mm")
    # --- map left, heroes right ---
    draw_map(d, (16, 126, 408, 454))
    for i, (num, tag, status, accent, kind, head, deck, src) in enumerate(HEROES):
        y0 = 126 + i * 112
        panel(d, (420, y0, 1008, y0 + 104))
        scene(d, (430, y0 + 10, 598, y0 + 94), kind, accent)
        badge(d, 622, y0 + 22, num, fill=accent, fg=WHITE if accent == RED else INK)
        d.text((640, y0 + 13), tag, font=font("xbold", 11), fill=accent)
        pill(d, 640 + d.textlength(tag, font=font("xbold", 11)) + 10, y0 + 10, status,
             RED if "CLAIM" in status else PANEL2, WHITE)
        d.text((610, y0 + 34), head, font=font("cond", 25), fill=WHITE)
        block(d, (610, y0 + 64), deck, font("reg", 11.5), MUTED, 388, 14, max_lines=2)
        d.text((998, y0 + 90), src, font=font("bold", 9), fill=YELLOW, anchor="ra")
    # --- cream ALSO band across the middle ---
    d.rounded_rectangle([16, 462, 1008, 634], radius=10, fill=CREAM)
    d.text((30, 472), "ALSO ON FRIDAY", font=font("xbold", 16), fill=INK)
    d.text((994, 475), "14-31 · SOURCES ON EACH LINE", font=font("bold", 10), fill=(120, 90, 40), anchor="ra")
    d.line([30, 496, 994, 496], fill=RED, width=2)
    for idx, (num, text) in enumerate(ALSO):
        col, row = divmod(idx, 6)
        x = 30 + col * 328
        y = 504 + row * 21
        d.text((x, y), str(num), font=font("xbold", 10), fill=RED)
        block(d, (x + 24, y + 1), text, font("reg", 9), (42, 40, 36), 292, 11, max_lines=2)
    # --- ten scene cards below ---
    for idx, (num, tag, kind, accent, head, deck, src) in enumerate(CARDS):
        col, row = idx % 5, idx // 5
        x0 = 16 + col * 200
        y0 = 642 + row * 154
        panel(d, (x0, y0, x0 + 192, y0 + 146))
        scene(d, (x0 + 8, y0 + 8, x0 + 184, y0 + 46), kind, accent)
        badge(d, x0 + 18, y0 + 59, num, fill=accent, fg=WHITE if accent == RED else INK, r=10)
        d.text((x0 + 34, y0 + 52), tag, font=font("xbold", 9), fill=accent)
        hy = block(d, (x0 + 10, y0 + 68), head, font("cond", 14), WHITE, 172, 14, max_lines=2)
        block(d, (x0 + 10, hy + 1), deck, font("reg", 9), MUTED, 172, 11, max_lines=3)
        d.text((x0 + 182, y0 + 134), src, font=font("bold", 8), fill=YELLOW, anchor="ra")
    # --- date check footer ---
    d.rounded_rectangle([16, 950, 1008, 1008], radius=10, fill=(30, 28, 20), outline=YELLOW, width=2)
    d.text((30, 960), "DATE CHECK", font=font("xbold", 15), fill=YELLOW)
    d.text((30, 982), "3 Dec ≠ Friday", font=font("bold", 10), fill=WHITE)
    block(d, (150, 958),
          "NOT FRIDAY NEWS — 3 Dec: one-tanker Hormuz claim · 22,500 Gaza tents figure · Kyiv mall strike · "
          "WMO El Niño warning · Jensen Huang testimony. Earlier events above carry their original dates.",
          font("reg", 11.5), WHITE, 700, 15, max_lines=3)
    d.text((994, 962), "31 STORIES", font=font("xbold", 13), fill=YELLOW, anchor="ra")
    d.text((994, 982), "sources on card", font=font("reg", 10), fill=MUTED, anchor="ra")
    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = render(os.path.join(here, "entry.png"))
    print(out, os.path.getsize(out))
