#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news broadsheet (1024x1024 PNG).

Dev-time renderer only: it needs Pillow, which the grader image does
not have. The shipped entrypoint (main.py, stdlib only) copies the
rendered assets/entry.png; it never imports this module.

Design (planned before any code, see README section "Design plan"):
one newspaper page, no outer border. Masthead + black date bar +
daypart UTC strip, a full-width hero lead, three rows of four drawn
lead cards, a black stat band, a red-outlined DATE CHECK strip, a
four-column text grid of 22 more stories, then a sources footer
with the HOW SURE legend. Every lead carries its own flat drawn
scene, its own source label and one checkable number or name.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")

W, H = 1024, 1024

# --- palette: 6 named hexes -------------------------------------------
PAPER = (247, 243, 232)   # Newsprint
INK = (17, 20, 24)        # near-black
RED = (193, 18, 31)       # Signal Red
NAVY = (15, 42, 74)       # deep navy
OCHRE = (217, 142, 0)     # sun / accent
SLATE = (91, 100, 112)    # secondary text
CREAM = (255, 251, 240)
SKY = (178, 205, 224)
SKY_DARK = (120, 150, 180)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured in pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, fill, width, leading):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, x, y, text, bg, fg=CREAM, size=10):
    """Small caps source/confidence badge; returns its width."""
    fnt = font(SANS_B, size)
    tw = draw.textlength(text, font=fnt)
    pad = 6
    draw.rectangle([x, y, x + tw + pad * 2, y + size + 8], fill=bg)
    draw.text((x + pad, y + 4), text, font=fnt, fill=fg)
    return tw + pad * 2


# --- flat drawn scenes (one per lead) ---------------------------------
def scene(draw, box, kind):
    """Draw a simple flat scene inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "missile":
        draw.rectangle(box, fill=NAVY)
        draw.ellipse([x1 - 46, y0 + 6, x1 - 14, y0 + 38], fill=OCHRE)
        draw.rectangle([x0, y1 - 16, x1, y1], fill=(30, 60, 90))
        for bx in (x0 + 18, x0 + 70, x0 + 122):
            draw.rectangle([bx, y1 - 44, bx + 34, y1 - 16], fill=INK)
            draw.rectangle([bx + 12, y1 - 56, bx + 22, y1 - 44], fill=INK)
        draw.line([x0 + 30, y0 + 52, x1 - 60, y0 + 14], fill=CREAM, width=5)
        draw.polygon([(x1 - 62, y0 + 8), (x1 - 38, y0 + 16), (x1 - 62, y0 + 26)],
                     fill=RED)
        for sx, sy in ((x1 - 44, y0 + 22), (x1 - 30, y0 + 30), (x1 - 52, y0 + 34)):
            draw.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=OCHRE)
        draw.line([x0 + 30, y0 + 52, x0 + 8, y0 + 58], fill=OCHRE, width=3)
    elif kind == "school":
        draw.rectangle(box, fill=SKY)
        draw.ellipse([x1 - 44, y0 + 6, x1 - 12, y0 + 38], fill=OCHRE)
        draw.rectangle([x0, y1 - 10, x1, y1], fill=(110, 140, 90))
        draw.rectangle([x0 + 20, y1 - 46, x1 - 20, y1 - 10], fill=CREAM)
        draw.rectangle([x0 + 20, y1 - 52, x1 - 20, y1 - 46], fill=RED)
        for wx in (x0 + 34, x0 + 66, x0 + 98, x0 + 130):
            draw.rectangle([wx, y1 - 38, wx + 18, y1 - 22], fill=NAVY)
        draw.polygon([(cx - 26, y0 + 14), (cx + 26, y0 + 14), (cx, y0 + 38)],
                     fill=(240, 120, 40))
        draw.ellipse([cx - 8, y0 + 30, cx + 8, y0 + 46], fill=RED)
    elif kind == "blast":
        draw.rectangle(box, fill=(60, 50, 44))
        draw.ellipse([cx - 30, y0 + 6, cx + 30, y0 + 44], fill=OCHRE)
        draw.ellipse([cx - 18, y0 + 14, cx + 18, y0 + 40], fill=RED)
        draw.ellipse([cx - 7, y0 + 22, cx + 7, y0 + 36], fill=CREAM)
        for sx, sy in ((x0 + 16, y0 + 10), (x1 - 26, y0 + 14), (x0 + 30, y1 - 20)):
            draw.ellipse([sx, sy, sx + 10, sy + 10], fill=(200, 200, 200))
        draw.rectangle([x0, y1 - 10, x1, y1], fill=INK)
    elif kind == "ballot":
        draw.rectangle(box, fill=NAVY)
        draw.rectangle([x0 + 24, y0 + 30, x1 - 24, y1 - 10], fill=CREAM)
        draw.rectangle([x0 + 24, y0 + 30, x1 - 24, y0 + 46], fill=RED)
        draw.text((x0 + 30, y0 + 33), "VOTE", font=font(SANS_B, 11), fill=CREAM)
        draw.rectangle([cx - 22, y0 + 18, cx + 22, y0 + 30], fill=INK)
        draw.line([cx - 14, y0 + 38, cx + 2, y0 + 48, cx + 20, y0 + 30],
                  fill=RED, width=5)
        draw.ellipse([x1 - 40, y0 + 8, x1 - 14, y0 + 34], fill=OCHRE)
    elif kind == "vote":
        draw.rectangle(box, fill=SKY)
        draw.ellipse([x1 - 42, y0 + 6, x1 - 12, y0 + 36], fill=OCHRE)
        draw.rectangle([x0, y1 - 14, x1, y1], fill=(110, 140, 90))
        for i, col in enumerate((RED, NAVY, (40, 110, 70))):
            bx = x0 + 16 + i * 52
            draw.rectangle([bx, y1 - 30 - i * 12, bx + 34, y1 - 14], fill=col)
        draw.rectangle([x0 + 14, y0 + 12, x0 + 94, y0 + 30], fill=CREAM)
        draw.text((x0 + 18, y0 + 14), "LANDSLIDE", font=font(SANS_B, 9),
                  fill=RED)
    elif kind == "protest":
        draw.rectangle(box, fill=(210, 190, 160))
        draw.rectangle([x0, y1 - 10, x1, y1], fill=(90, 80, 70))
        for i, col in enumerate((RED, NAVY, INK, OCHRE)):
            px = x0 + 22 + i * 42
            draw.ellipse([px, y0 + 20, px + 16, y0 + 34], fill=col)
            draw.rectangle([px + 4, y0 + 34, px + 12, y1 - 10], fill=col)
            draw.line([px + 8, y0 + 34, px + 26, y0 + 20], fill=col, width=3)
        draw.ellipse([cx - 30, y0 + 4, cx + 30, y0 + 18], fill=(230, 230, 220))
        draw.ellipse([cx - 18, y0 + 8, cx + 18, y0 + 16], fill=(200, 200, 190))
    elif kind == "drones":
        draw.rectangle(box, fill=(40, 50, 70))
        for i in range(5):
            dx = x0 + 20 + i * 34
            dy = y0 + 12 + (i % 2) * 16
            draw.ellipse([dx, dy, dx + 12, dy + 12], fill=CREAM)
            draw.line([dx - 8, dy + 6, dx + 20, dy + 6], fill=SLATE, width=2)
        draw.line([x0 + 10, y1 - 30, x1 - 10, y1 - 30], fill=OCHRE, width=3)
        draw.polygon([(x0 + 30, y1 - 30), (x0 + 52, y1 - 30), (x0 + 41, y1 - 48)],
                     fill=RED)
        draw.ellipse([x1 - 40, y0 + 8, x1 - 14, y0 + 34], fill=OCHRE)
    elif kind == "quake":
        draw.rectangle(box, fill=SKY_DARK)
        draw.polygon([(x0, y1), (x0 + 40, y0 + 26), (x0 + 80, y1)], fill=NAVY)
        draw.polygon([(x0 + 70, y1), (x0 + 120, y0 + 14), (x0 + 170, y1)],
                     fill=INK)
        draw.line([x0 + 20, y0 + 40, x0 + 60, y0 + 52, x0 + 100, y0 + 38,
                   x0 + 140, y0 + 54, x0 + 180, y0 + 42], fill=RED, width=4)
        draw.ellipse([x1 - 44, y0 + 6, x1 - 14, y0 + 36], fill=OCHRE)
    elif kind == "court":
        draw.rectangle(box, fill=NAVY)
        draw.rectangle([x0 + 30, y0 + 34, x1 - 30, y1 - 12], fill=CREAM)
        draw.rectangle([x0 + 30, y0 + 34, x1 - 30, y0 + 44], fill=OCHRE)
        draw.line([cx, y0 + 44, cx, y0 + 50], fill=INK, width=4)
        draw.line([cx - 26, y0 + 50, cx + 26, y0 + 50], fill=INK, width=4)
        draw.polygon([(cx - 26, y0 + 50), (cx - 14, y0 + 40), (cx - 2, y0 + 50)],
                     fill=RED)
        draw.polygon([(cx + 26, y0 + 50), (cx + 14, y0 + 40), (cx + 2, y0 + 50)],
                     fill=RED)
        draw.ellipse([x1 - 38, y0 + 6, x1 - 14, y0 + 30], fill=OCHRE)
    elif kind == "ship":
        draw.rectangle(box, fill=SKY)
        draw.rectangle([x0, y1 - 16, x1, y1], fill=NAVY)
        for wy in (y1 - 12, y1 - 7):
            draw.line([x0 + 8, wy, x1 - 8, wy], fill=CREAM, width=2)
        draw.rectangle([x0 + 30, y1 - 38, x1 - 30, y1 - 16], fill=INK)
        draw.rectangle([x0 + 44, y1 - 52, x0 + 80, y1 - 38], fill=CREAM)
        draw.rectangle([x0 + 110, y1 - 52, x0 + 146, y1 - 38], fill=RED)
        draw.line([x0 + 30, y1 - 38, x0 + 10, y1 - 16], fill=INK, width=3)
    elif kind == "parade":
        draw.rectangle(box, fill=SKY)
        draw.ellipse([x1 - 44, y0 + 6, x1 - 12, y0 + 38], fill=OCHRE)
        draw.ellipse([cx - 52, y0 + 8, cx + 52, y0 + 48], fill=RED)
        draw.ellipse([cx - 34, y0 + 16, cx + 34, y0 + 44], fill=CREAM)
        draw.ellipse([cx - 26, y0 + 6, cx - 6, y0 + 20], fill=NAVY)
        draw.ellipse([cx + 6, y0 + 6, cx + 26, y0 + 20], fill=NAVY)
        draw.rectangle([x0, y1 - 12, x1, y1], fill=(110, 140, 90))
        for i in range(6):
            draw.rectangle([x0 + 12 + i * 30, y1 - 26, x0 + 24 + i * 30, y1 - 12],
                           fill=INK if i % 2 else RED)
    elif kind == "cyber":
        draw.rectangle(box, fill=INK)
        for r in range(3):
            for c in range(5):
                col = OCHRE if (r + c) % 3 == 0 else (CREAM if (r + c) % 3 == 1 else RED)
                draw.rectangle([x0 + 14 + c * 34, y0 + 8 + r * 13,
                                x0 + 40 + c * 34, y0 + 19 + r * 13], fill=col)
        draw.line([x0 + 20, y1 - 14, x1 - 20, y1 - 14], fill=RED, width=4)
        draw.ellipse([cx - 10, y1 - 30, cx + 10, y1 - 10], fill=OCHRE)
    else:  # gavel / court fallback
        draw.rectangle(box, fill=NAVY)
        draw.rectangle([x0 + 34, y0 + 30, x1 - 34, y1 - 14], fill=CREAM)
        draw.line([cx - 30, y0 + 44, cx + 30, y0 + 44], fill=INK, width=5)
        draw.rectangle([cx - 8, y0 + 44, cx + 8, y0 + 52], fill=RED)
        draw.ellipse([x1 - 38, y0 + 6, x1 - 14, y0 + 30], fill=OCHRE)

# --- stories ------------------------------------------------------------
# 13 drawn leads: (region, tag, tag_colour, scene, headline, deck, source)
LEADS = [
    ("MIDDLE EAST", "CONFIRMED", RED, "missile",
     "HOUTHI MISSILE AT RIYADH SHOT DOWN",
     "Saudi defences intercept a cruise missile aimed at the capital, "
     "the third weapon fired at the kingdom in 72 hours, as Saudi jets "
     "strike Sanaa. Pakistan and Turkey pledge support.",
     "REUTERS / SPA"),
    ("ASIA", "REPORTED", NAVY, "school",
     "MYANMAR JET HITS SCHOOL, 30 DEAD",
     "Airstrike on a school in rebel-held Magway kills at least 30, "
     "including an infant and children, the opposition says.",
     "REUTERS"),
    ("ASIA", "REPORTED", NAVY, "blast",
     "BLAST BESIDE SCHOOL KILLS 7 IN KUNAR",
     "Blast at a mining-explosives depot beside a school in Asadabad, "
     "Afghanistan; 90+ wounded, mostly children.",
     "AP"),
    ("ASIA", "OFFICIAL", INK, "ballot",
     "TAIWAN VOTES; NUCLEAR RESTART BACKED",
     "DPP gains in local races, KMT keeps Taipei; voters back scrapping "
     "the nuclear-free policy, 7.2m yes to 4.4m no.",
     "TAIWAN CEC"),
    ("OCEANIA", "OFFICIAL", INK, "vote",
     "VICTORIA SWEEPS LABOR OUT AFTER 12 YEARS",
     "Liberal-National landslide ends 12 years of Labor rule; Jess "
     "Wilson to be the first popularly elected female premier.",
     "ABC / AAP"),
    ("EUROPE", "REPORTED", NAVY, "protest",
     "TIRANA PROTEST TURNS VIOLENT",
     "Independence Day rally demanding PM Rama resign; stones and "
     "petrol bombs met with tear gas and water cannon.",
     "REUTERS"),
    ("EUROPE", "CLAIM", RED, "drones",
     "RUSSIA CLAIMS RECORD 1,246 DRONES DOWNED",
     "Moscow claims a record overnight tally, 400+ bound for the "
     "capital; Kyiv says 9 killed across Ukraine.",
     "REUTERS"),
    ("ASIA", "CONFIRMED", RED, "quake",
     "M6.7 QUAKE SHAKES KAMCHATKA",
     "Deep quake 188 km down, 62 km from Yelizovo; no tsunami warning "
     "and no damage reported.",
     "USGS"),
    ("S. ATLANTIC", "OFFICIAL", INK, "court",
     "COURT REJECTS ARGENTINA FALKLANDS BID",
     "Sea tribunal votes 18-3 against halting British-backed Sea Lion "
     "oil drilling off the Falkland Islands.",
     "ITLOS"),
    ("MIDDLE EAST", "REPORTED", NAVY, "ship",
     "US DISABLES SECOND BLOCKADE-RUNNER",
     "US military disables another ship in the Gulf of Oman trying to "
     "breach the blockade of Iranian ports.",
     "AP"),
    ("N. AMERICA", "CONFIRMED", RED, "parade",
     "MACY'S 100TH PARADE MARCHES — AT LAST",
     "Storm-postponed for the first time ever, the centenary parade "
     "steps off in Manhattan: 100 balloons, 1,000 clowns.",
     "AP"),
    ("WEST", "REPORTED", NAVY, "cyber",
     "CYBER HITS UK BENEFITS AND USAF CLOUD",
     "Britain's biggest-spending department confirms a cyberattack; "
     "hackers got into the Air Force's Cloud One, Pentagon says.",
     "AP"),
    ("AFRICA", "OFFICIAL", INK, "gavel",
     "CULT PASTOR GUILTY OVER 123 DEATHS",
     "Paul Mackenzie found guilty of the manslaughter of 123 followers "
     "starved in the Shakahola cult near Mombasa.",
     "KENYA COURT"),
]

# 22 more stories for the text grid: (region, headline, source)
GRID = [
    ("GAZA", "MSF: 2 staff killed in Gaza; charity toll 17", "REUTERS"),
    ("UKRAINE", "Ukraine 'sank Russian warship at Libyan base'", "AP"),
    ("SPAIN", "Spain votes Sunday; 14 dead on migrant boat", "REUTERS"),
    ("GREECE", "2 migrants dead, 41 rescued off Gavdos", "REUTERS"),
    ("HONDURAS", "Bus plunges into a ravine: 9 dead, 28 hurt", "REUTERS"),
    ("PERU", "Peru helicopter crash: 8 dead in rescue mission", "AP"),
    ("IRAN", "Iran urges Iraq to reject US interference", "REUTERS"),
    ("SAUDI", "Pakistan, Turkey pledge support to Saudi Arabia", "AP"),
    ("COSTA RICA", "UN expert Albanese denied entry to Costa Rica", "AP"),
    ("USA", "Black Friday online sales hit record $13.1bn", "REUTERS"),
    ("USA", "Wall Street's best week in over a year", "AP"),
    ("USA", "M5.0 quake shakes Los Angeles coast", "USGS"),
    ("USA", "EPA: Iowa tests show no lead contamination rise", "AP"),
    ("USA", "Shiffrin 2nd in giant slalom at Killington", "AP"),
    ("USA", "Utah completes perfect 12-0 season", "AP"),
    ("USA", "Supreme Court to rule on assault-weapons bans", "AP"),
    ("PAKISTAN", "Pakistan PM calls astronaut in orbit", "AP"),
    ("MEXICO", "Zapatistas begin 'Tour for Life' in Mexico", "AP"),
    ("USA", "Colorado certifies 2026 vote; Boebert unseated", "AP"),
    ("YEMEN", "Armed group boards cargo ship off Yemen", "REUTERS"),
    ("TAIWAN", "China sends 33 warplanes around Taiwan", "AP"),
    ("USA", "Ohio State routs Michigan 45-0 in rivalry", "FREEP"),
]

STATS = [
    ("1,246", "DRONES CLAIMED DOWNED"),
    ("30", "KILLED IN MYANMAR SCHOOL STRIKE"),
    ("M6.7", "KAMCHATKA QUAKE"),
    ("$13.1BN", "BLACK FRIDAY ONLINE RECORD"),
    ("7.2M", "VOTES TO RESTART TAIWAN NUCLEAR"),
    ("100", "BALLOONS AT MACY'S 100TH"),
]

UTC_STRIP = ("THE DAY IN UTC  —  DAWN: KUNAR BLAST REPORTED  ·  MORNING: TAIWAN "
             "POLLS OPEN  ·  MIDDAY: KAMCHATKA M6.7, 13:15  ·  AFTERNOON: RIYADH "
             "INTERCEPT; ALBANIA CLASHES  ·  EVENING: VICTORIA LANDSLIDE CALLED")

DATE_CHECK = ("DATE CHECK — What we left out, and why: United Fidelity Bank, "
              "closed Fri 27 Nov ($5.9bn, biggest US failure since Apr 2024); "
              "NZ final count, Fri 27 Nov, Luxon loses majority; US trade "
              "deficit $149.5bn, reported Fri 27 Nov; Kuwait drone attack, 2 "
              "Italians killed, Thu 26 Nov; Trump's call to probe GDP figures, "
              "26 Nov; Stewart-Cousins died Fri 27 Nov; WWE star Bronson "
              "Reed died Fri 27 Nov. All first reported before Saturday "
              "28 November 2026.")


def draw_card(draw, x, y, w, h, lead):
    region, tag, tag_bg, kind, head, deck, source = lead
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    scene_h = 54
    scene(draw, (x + 1, y + 1, x + w - 1, y + scene_h), kind)
    badge(draw, x + w - 80, y + 5, tag, tag_bg, size=9)
    ty = y + scene_h + 5
    draw.text((x + 8, ty), region + " — " + source,
              font=font(SANS_B, 9), fill=RED)
    ty += 14
    ty = para(draw, x + 8, ty, head, font(SANS_B, 12), INK, w - 16, 14)
    ty += 1
    para(draw, x + 8, ty, deck, font(SANS, 9), (40, 44, 50), w - 16, 11)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 16  # side margin

    # Masthead
    d.text((mx, 8), "THE WORLD IN ONE DAY", font=font(SERIF, 42), fill=INK)
    d.text((W - mx - 168, 22), "SATURDAY EDITION", font=font(SANS_B, 13),
           fill=RED)
    d.line([mx, 58, W - mx, 58], fill=RED, width=3)

    # Black date bar
    y = 62
    d.rectangle([mx, y, W - mx, y + 42], fill=INK)
    d.text((mx + 10, y + 7), "SATURDAY 28 NOVEMBER 2026",
           font=font(SANS_B, 26), fill=CREAM)
    right = "35 STORIES  ·  27 COUNTRIES  ·  8 REGIONS"
    tw = d.textlength(right, font=font(SANS_B, 13))
    d.text((W - mx - 10 - tw, y + 14), right, font=font(SANS_B, 13),
           fill=OCHRE)

    # UTC strip (two lines, red caps)
    y = 110
    para(d, mx, y, UTC_STRIP, font(SANS_B, 11), RED, W - 2 * mx, 15)

    # Hero lead (full width)
    y = 142
    hero_h = 150
    d.rectangle([mx, y, W - mx, y + hero_h], outline=INK, width=2)
    scene(d, (mx + 2, y + 2, mx + 430, y + hero_h - 2), "missile")
    hx = mx + 446
    d.text((hx, y + 10), "MIDDLE EAST  ·  LEAD STORY  ·  REUTERS / SPA",
           font=font(SANS_B, 11), fill=RED)
    badge(d, W - mx - 92, y + 8, "CONFIRMED", RED)
    hy = para(d, hx, y + 30, "HOUTHI MISSILE AT RIYADH SHOT DOWN",
              font(SERIF, 23), INK, W - mx - hx - 10, 27)
    hy = para(d, hx, hy + 4,
              "Saudi defences intercept a cruise missile aimed at Riyadh — "
              "the third weapon fired at the kingdom in 72 hours.",
              font(SANS, 13), (40, 44, 50), W - mx - hx - 10, 17)
    d.text((hx, y + hero_h - 24),
           "WHY IT MATTERS: two capitals now trade strikes; Pakistan and Turkey back Saudi.",
           font=font(SANS_B, 11), fill=RED)

    # Lead cards: 3 rows x 4, first lead already used as hero
    rest = LEADS[1:]
    y = 296
    card_w = (W - 2 * mx - 3 * 10) // 4
    card_h = 138
    for row in range(3):
        for col in range(4):
            lead = rest[row * 4 + col]
            draw_card(d, mx + col * (card_w + 10), y, card_w, card_h, lead)
        y += card_h + 8

    # Stat band
    y += 2
    d.rectangle([mx, y, W - mx, y + 46], fill=INK)
    seg_w = (W - 2 * mx) // 6
    for i, (num, label) in enumerate(STATS):
        sx = mx + i * seg_w
        if i:
            d.line([sx, y + 7, sx, y + 39], fill=(70, 76, 84), width=1)
        nw = d.textlength(num, font=font(SANS_B, 19))
        d.text((sx + (seg_w - nw) / 2, y + 4), num, font=font(SANS_B, 19),
               fill=CREAM)
        lw = d.textlength(label, font=font(SANS, 8))
        d.text((sx + (seg_w - lw) / 2, y + 28), label, font=font(SANS, 8),
               fill=OCHRE)

    # DATE CHECK strip
    y += 52
    d.rectangle([mx, y, W - mx, y + 50], outline=RED, width=2)
    para(d, mx + 10, y + 5, DATE_CHECK, font(SANS_B, 11), INK,
         W - 2 * mx - 20, 14)

    # Text grid: 22 stories, 4 columns x 6 rows
    y += 58
    d.text((mx, y), "THE REST OF THE DAY", font=font(SANS_B, 12), fill=INK)
    d.line([mx + 150, y + 7, W - mx, y + 7], fill=SLATE, width=1)
    y += 16
    col_w = (W - 2 * mx - 3 * 12) // 4
    row_h = 24
    for i, (region, head, source) in enumerate(GRID):
        r, c = divmod(i, 4)
        gx = mx + c * (col_w + 12)
        gy = y + r * row_h
        d.text((gx, gy), region, font=font(SANS_B, 9), fill=RED)
        lines = wrap(d, head, font(SANS_B, 10), col_w)
        ly = gy + 11
        for line in lines[:1]:
            d.text((gx, ly), line, font=font(SANS_B, 10), fill=INK)

    # Footer with HOW SURE legend
    fy = H - 16
    d.line([mx, fy - 6, W - mx, fy - 6], fill=INK, width=1)
    d.text((mx, fy), "Sources: Reuters, AP, ABC/AAP, USGS, ITLOS, Taiwan CEC, "
                     "Kenya court.  HOW SURE: CONFIRMED = officially confirmed  ·  "
                     "REPORTED = reported, not yet confirmed  ·  CLAIM = one side's "
                     "claim  ·  OFFICIAL = official result.",
           font=font(SANS, 8), fill=SLATE)

    img.save(OUT, "PNG", optimize=True)
    print("wrote %s %dx%d" % (OUT, W, H))


if __name__ == "__main__":
    main()
