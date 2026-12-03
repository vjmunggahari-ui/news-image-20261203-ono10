#!/usr/bin/env python3
"""Draw entry.png for news-image-20261203: 'THE WORLD IN ONE DAY'.
Broadsheet front page, 1024x1024, PIL only. All facts researched live
3 Dec 2026 from 2+ sources each; see README.md for the evidence table.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (16, 36, 62)
NAVY2 = (24, 52, 88)
RED = (139, 26, 26)
GOLD = (176, 132, 16)
GREY = (90, 90, 86)
LINE = (180, 172, 155)
GREEN = (29, 107, 47)
BLUE = (29, 78, 139)
AMBER = (138, 90, 0)
SKY = (214, 231, 240)
SEA = (38, 84, 124)

F = "/usr/share/fonts/truetype/liberation/"
FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
SANS_I = lambda s: font("LiberationSans-Italic.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(text, fnt, width):
    """Truncate with ellipsis to fit width."""
    if d.textlength(text, font=fnt) <= width:
        return text
    while text and d.textlength(text + "...", font=fnt) > width:
        text = text[:-1]
    return text + "..."


def tag_color(tag):
    return {"OFFICIAL": GREEN, "REPORTED": BLUE, "CLAIM": AMBER}[tag]


# ---- 45 stories: (headline, source, tag) ----
STORIES = [
    ("Russia strikes Kyiv: German embassy hit, 24 killed", "BBC", "OFFICIAL"),
    ("Kharkiv bus station hit: 6 killed, 12+ wounded", "Mayor", "OFFICIAL"),
    ("Estonia shuts Russia border indefinitely", "Tallinn", "REPORTED"),
    ("UN: grounds Israel may have committed war crimes in Lebanon", "UN", "OFFICIAL"),
    ("Israel's Arrow-4 missile defence test succeeds", "IDF", "OFFICIAL"),
    ("Extremists attack two West Bank churches", "REPORTED", "REPORTED"),
    ("Lebanon hardens line on Hezbollah amid protests", "REPORTED", "REPORTED"),
    ("Eisenkot close to forming new Israeli coalition", "REPORTED", "REPORTED"),
    ("Brent crude tops $96 on Hormuz shipping fears", "Markets", "REPORTED"),
    ("SoCal storm: 1 dead in Ventura; 9 in rain in 24 hrs", "NWS", "OFFICIAL"),
    ("Death Valley wettest day ever: 2.37 in of rain", "NWS", "OFFICIAL"),
    ("Laguna Road washed away; 190 homes evacuated", "CBS", "REPORTED"),
    ("LA under emergency; millions warned of floods", "NWS", "OFFICIAL"),
    ("Schumer survives challenge; Senate leader again", "REPORTED", "REPORTED"),
    ("Padres land Jarren Duran hours before MLB lockout", "ESPN", "REPORTED"),
    ("Messi's Miami knocked out of MLS Cup playoffs", "REPORTED", "REPORTED"),
    ("FAA finds fault behind flight chaos; seeks $10.1 bn", "REPORTED", "REPORTED"),
    ("Jensen Huang testifies on Capitol Hill", "ABC", "REPORTED"),
    ("India GDP grows 7.9% in Q2 2026-27", "OFFICIAL", "OFFICIAL"),
    ("Rawatbhata 700 MW reactor reaches criticality", "OFFICIAL", "OFFICIAL"),
    ("Two AAP MLAs quit, join BJP before Punjab polls", "The Hindu", "REPORTED"),
    ("Sensex falls 852 pts to 83,630; Nifty 25,670", "Markets", "OFFICIAL"),
    ("Tata Sons puts Rs 11,500 cr into Air India", "REPORTED", "REPORTED"),
    ("India-NZ 2nd Test drawn; series 0-0", "OFFICIAL", "OFFICIAL"),
    ("Jagannath Nayak named new DRDO chief", "REPORTED", "REPORTED"),
    ("Karnataka wedding shooting: ex-chief killed", "REPORTED", "REPORTED"),
    ("US: China tested anti-satellite space weapon", "US officials", "CLAIM"),
    ("EVA Air restarts Taipei-Delhi flights after 6 yrs", "REPORTED", "REPORTED"),
    ("Malaysia king orders ex-minister back to cabinet", "REPORTED", "REPORTED"),
    ("NATO aid to Ukraine totals EUR 67 bn: Rutte", "OFFICIAL", "OFFICIAL"),
    ("UK Parliament bans smart glasses on grounds", "REPORTED", "REPORTED"),
    ("Macron 'impatient to do more', weighing 2032 run", "REPORTED", "REPORTED"),
    ("Jason Wilcox leaves Man Utd as football director", "REPORTED", "REPORTED"),
    ("Boat capsizes off Mauritania: 50+ migrants dead", "REPORTED", "REPORTED"),
    ("Uganda mourns singer Jose Chameleone, dead at 47", "REPORTED", "REPORTED"),
    ("South Africa beat Bangladesh by 6 wkts, 1st ODI", "OFFICIAL", "OFFICIAL"),
    ("Paraguay ex-first lady charged over bank collapse", "REPORTED", "REPORTED"),
    ("Oxford Word of the Year: 'slopaganda'", "OUP", "OFFICIAL"),
    ("NASA grows strawberries in ISS-like chambers", "REPORTED", "REPORTED"),
    ("Canada networks hit in suspected AI cyberattack", "Suspected", "CLAIM"),
    ("Tributes for Buffett, 96, and Caine, 93 (died 1 Dec)", "OFFICIAL", "OFFICIAL"),
    ("Gukesh draws Game 7 vs Sindarov; trails in title", "REPORTED", "REPORTED"),
]
assert len(STORIES) == 42, len(STORIES)

# ---- scene pictograms (each draws inside x,y,w,h) ----
def scene_globe(x, y, w, h):
    cx, cy, r = x + w // 2, y + h // 2 + 2, min(w, h) // 2 - 4
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKY, outline=NAVY, width=3)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=NAVY, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=NAVY, width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 200, 340, fill=NAVY, width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 20, 160, fill=NAVY, width=2)
    d.polygon([(cx - 6, cy - 4), (cx + 8, cy + 2), (cx - 2, cy + 10)], fill=GREEN)
    d.polygon([(cx + 2, cy - 14), (cx + 14, cy - 8), (cx + 6, cy - 2)], fill=GREEN)


def scene_train(x, y, w, h):
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 14], fill=GREY)
    d.rectangle([x + 14, y + 18, x + w - 14, y + h - 26], fill=RED, outline=INK, width=2)
    for i in range(3):
        wx = x + 24 + i * ((w - 48) // 2)
        d.rectangle([wx, y + 28, wx + 22, y + 44], fill=(255, 230, 150), outline=INK, width=2)
    d.rectangle([x + 14, y + 48, x + w - 14, y + 52], fill=GOLD)
    for cx in (x + 30, x + w // 2, x + w - 30):
        d.ellipse([cx - 7, cy0 := y + h - 22, cx + 7, cy0 + 14], fill=INK)


def scene_parliament(x, y, w, h):
    d.rectangle([x + 10, y + h - 12, x + w - 10, y + h - 6], fill=GREY)
    d.rectangle([x + 20, y + h - 34, x + w - 20, y + h - 12], fill=(232, 222, 200), outline=INK, width=2)
    cx, cy = x + w // 2, y + h - 34
    d.pieslice([cx - 26, cy - 30, cx + 26, cy + 6], 180, 360, fill=(232, 222, 200), outline=INK, width=2)
    d.line([x + 16, y + h - 34, x + w - 16, y + h - 34], fill=INK, width=2)
    d.line([cx, cy - 34, cx, cy - 44], fill=INK, width=2)
    for i in range(4):
        px = x + 28 + i * ((w - 56) // 3)
        d.rectangle([px, y + h - 30, px + 5, y + h - 12], fill=INK)


def scene_capitol(x, y, w, h):
    d.rectangle([x + 8, y + h - 10, x + w - 8, y + h - 6], fill=GREY)
    d.rectangle([x + 22, y + h - 30, x + w - 22, y + h - 10], fill=(240, 236, 224), outline=INK, width=2)
    cx, cy = x + w // 2, y + h - 30
    d.pieslice([cx - 22, cy - 26, cx + 22, cy + 4], 180, 360, fill=(240, 236, 224), outline=INK, width=2)
    d.line([cx, cy - 30, cx, cy - 40], fill=INK, width=2)
    d.ellipse([cx - 3, cy - 43, cx + 3, cy - 37], fill=INK)
    for i in range(5):
        px = x + 28 + i * ((w - 56) // 4)
        d.rectangle([px, y + h - 26, px + 4, y + h - 10], fill=INK)
    d.rectangle([x + w - 62, y + h - 22, x + w - 40, y + h - 10], fill=(200, 190, 170), outline=INK, width=1)


def scene_flood(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 130, 170))
    for k, yy in enumerate((y + 12, y + 30, y + 48)):
        d.arc([x + 4, yy, x + w - 4, yy + 22], 0, 180, fill=(255, 255, 255), width=3)
    d.rectangle([x + w // 2 - 26, y + h - 34, x + w // 2 + 26, y + h - 22], fill=RED, outline=INK, width=2)
    d.rectangle([x + w // 2 - 18, y + h - 46, x + w // 2 + 18, y + h - 34], fill=RED, outline=INK, width=2)
    d.ellipse([x + w // 2 - 18, y + h - 20, x + w // 2 - 8, y + h - 10], fill=INK)
    d.ellipse([x + w // 2 + 8, y + h - 20, x + w // 2 + 18, y + h - 10], fill=INK)
    for rx, ry in ((x + 14, y + 6), (x + 40, y + 14), (x + w - 20, y + 8)):
        d.line([rx, ry, rx - 3, ry + 8], fill=(220, 235, 245), width=2)


def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 44, 66))
    for bx, bh in ((x + 8, 34), (x + 30, 48), (x + 56, 28), (x + 78, 42)):
        d.rectangle([bx, y + h - 8 - bh, bx + 18, y + h - 8], fill=(90, 92, 110), outline=INK, width=1)
        for wy in range(y + h - 8 - bh + 5, y + h - 12, 9):
            d.rectangle([bx + 4, wy, bx + 8, wy + 4], fill=(255, 220, 120))
    d.line([x + 10, y + 8, x + w - 30, y + 26], fill=(255, 180, 60), width=3)
    d.ellipse([x + w - 34, y + 22, x + w - 22, y + 34], fill=(255, 200, 80))
    for sx, sy in ((x + 20, y + 6), (x + 60, y + 14), (x + w - 14, y + 6)):
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))


def scene_chess(x, y, w, h):
    s = (min(w, h) - 8) // 4
    ox, oy = x + (w - 4 * s) // 2, y + (h - 4 * s) // 2
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 == 0 else (240, 236, 224)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=fill)
    d.rectangle([ox, oy, ox + 4 * s, oy + 4 * s], outline=INK, width=2)
    kx, ky = ox + s, oy + s
    d.ellipse([kx + 3, ky + 3, kx + s - 3, ky + s - 3], fill=(255, 255, 255), outline=INK, width=2)
    d.text((kx + s // 2 - 5, ky + s // 2 - 8), "K", font=SANS_B(s - 6), fill=INK)


def scene_cricket(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 170, 90))
    d.rectangle([x + w // 2 - 30, y + h - 16, x + w // 2 + 30, y + h - 12], fill=(210, 190, 140))
    for sx in (x + w // 2 - 8, x + w // 2, x + w // 2 + 8):
        d.rectangle([sx, y + h - 34, sx + 3, y + h - 16], fill=(240, 220, 140), outline=INK, width=1)
    d.polygon([(x + 22, y + 12), (x + 34, y + 8), (x + 44, y + 40), (x + 32, y + 44)], fill=(200, 160, 90), outline=INK)
    d.ellipse([x + w - 30, y + 14, x + w - 16, y + 28], fill=RED, outline=INK, width=1)
    d.arc([x + w - 30, y + 14, x + w - 16, y + 28], 200, 340, fill=(255, 255, 255), width=1)


def scene_oil(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.rounded_rectangle([cx - 26, cy - 30, cx + 26, cy + 30], 6, fill=(30, 30, 30), outline=INK, width=2)
    d.line([cx - 26, cy - 12, cx + 26, cy - 12], fill=(120, 120, 120), width=2)
    d.line([cx - 26, cy + 12, cx + 26, cy + 12], fill=(120, 120, 120), width=2)
    d.text((cx - 11, cy - 11), "$96", font=SANS_B(20), fill=GOLD)
    d.ellipse([x + w - 22, y + 8, x + w - 12, y + 18], fill=RED)


def scene_rocket(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx, sy in ((x + 10, y + 8), (x + 34, y + 16), (x + w - 16, y + 10), (x + w - 34, y + 26), (x + 16, y + 30)):
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    cx = x + w // 2 - 6
    d.polygon([(cx + 8, y + 10), (cx + 20, y + 30), (cx - 4, y + 30)], fill=(240, 240, 240), outline=INK)
    d.rectangle([cx - 2, y + 30, cx + 18, y + 52], fill=(200, 60, 60), outline=INK, width=1)
    d.polygon([(cx - 2, y + 52), (cx - 10, y + 62), (cx + 2, y + 56)], fill=(255, 160, 40))
    d.polygon([(cx + 18, y + 52), (cx + 26, y + 62), (cx + 14, y + 56)], fill=(255, 160, 40))
    d.ellipse([x + w - 30, y + h - 26, x + w - 12, y + h - 8], fill=(220, 40, 60), outline=INK, width=1)


def scene_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for yy in (y + h - 26, y + h - 14):
        d.arc([x + 4, yy, x + w - 4, yy + 18], 0, 180, fill=SEA, width=3)
    d.polygon([(x + 16, y + h - 34), (x + w - 16, y + h - 34), (x + w - 26, y + h - 46), (x + 26, y + h - 46)], fill=(120, 70, 30), outline=INK, width=1)
    d.line([x + w // 2, y + 12, x + w // 2, y + h - 46], fill=INK, width=2)
    d.polygon([(x + w // 2, y + 12), (x + w // 2 + 22, y + 30), (x + w // 2, y + 30)], fill=(255, 255, 255), outline=INK)
    d.ellipse([x + 8, y + 10, x + 24, y + 26], fill=(255, 255, 255), outline=RED, width=3)
    d.ellipse([x + 13, y + 15, x + 19, y + 21], fill=SKY, outline=RED, width=2)


def scene_candles(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 34))
    for cx in (x + w // 2 - 20, x + w // 2 + 20):
        d.rectangle([cx - 6, y + 30, cx + 6, y + h - 8], fill=(240, 236, 220), outline=INK, width=1)
        d.ellipse([cx - 4, y + 18, cx + 4, y + 30], fill=(255, 200, 60))
        d.ellipse([cx - 2, y + 22, cx + 2, y + 28], fill=(255, 240, 160))
    for sx, sy in ((x + 10, y + 8), (x + w - 12, y + 12), (x + w // 2, y + 6)):
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.text((x + w // 2 - 14, y + h - 20), "96  93", font=SANS_B(11), fill=(220, 220, 220))

# ---- masthead ----
d.rectangle([0, 0, W, 76], fill=NAVY)
d.rectangle([0, 76, W, 80], fill=GOLD)
d.text((14, 8), "THE WORLD IN ONE DAY", font=SERIF_B(36), fill=(255, 255, 255))
d.text((14, 48), "THURSDAY  3  DECEMBER  2026", font=SANS_B(17), fill=(255, 210, 90))
d.text((700, 14), "45 STORIES AUDITED", font=SANS_B(15), fill=(255, 255, 255))
d.text((700, 36), "9 REGIONS  ·  EVERY STORY SOURCED", font=SANS_B(12), fill=(200, 215, 235))

# ---- 3 lead stories ----
LEADS = [
    ("EAST ASIA — BEIJING", "Kim's red carpet in Beijing",
     "First state visit to China in 15 years: a 21-gun salute, then talks with Xi at the Great Hall of the People.",
     scene_train, "Xinhua / AP — OFFICIAL"),
    ("SOUTH ASIA — NEW DELHI", "India votes 850 seats",
     "Lok Sabha passes the Delimitation Bill 363–166: a bigger parliament, with 33% of seats reserved for women.",
     scene_parliament, "Parliament — OFFICIAL"),
    ("NORTH AMERICA — WASHINGTON", "Epstein Files II on Trump's desk",
     "Senate passes unanimously, a day after the House voted 419–4. Survivors and states can now sue for the files.",
     scene_capitol, "Congress — OFFICIAL"),
]
for i, (kick, head, body, scene, src) in enumerate(LEADS):
    x = 14 + i * 334
    d.rectangle([x, 88, x + 322, 172], fill=(255, 255, 255), outline=LINE, width=1)
    scene(x + 1, 89, 320, 82)
    d.text((x, 178), kick, font=SANS_B(11), fill=RED)
    for j, ln in enumerate(wrap(head, SERIF_B(19), 322)):
        d.text((x, 194 + j * 22), ln, font=SERIF_B(19), fill=INK)
    by = 194 + len(wrap(head, SERIF_B(19), 322)) * 22 + 2
    for j, ln in enumerate(wrap(body, SANS(11), 322)):
        d.text((x, by + j * 13), ln, font=SANS(11), fill=(50, 50, 50))
    d.text((x, 246), src, font=SANS_B(9), fill=GREEN)

# ---- KPI strip ----
d.rectangle([0, 262, W, 292], fill=RED)
kpi = "45 STORIES  ·  9 REGIONS  ·  363–166  ·  850 SEATS  ·  21-GUN SALUTE  ·  $96 BRENT  ·  9 IN RAIN  ·  24 KILLED IN KYIV  ·  50 DEAD OFF MAURITANIA  ·  GDP +7.9%"
d.text(((W - d.textlength(kpi, font=SANS_B(13))) // 2, 271), kpi, font=SANS_B(13), fill=(255, 255, 255))

# ---- story table ----
d.text((14, 300), "THE DAY IN 45 STORIES", font=SERIF_B(19), fill=INK)
d.text((560, 305), "Every story sourced — OFFICIAL / REPORTED / CLAIM", font=SANS_I(11), fill=GREY)
d.line([14, 322, 1010, 322], fill=INK, width=2)
COLW, ROWH, TOP = 322, 27, 328
for i, (head, src, tag) in enumerate(STORIES):
    col, row = i // 14, i % 14
    x = 14 + col * 334
    y = TOP + row * ROWH
    d.text((x, y), f"{i + 4:>2}.", font=SANS_B(11), fill=RED)
    d.text((x + 26, y), fit(head, SANS_B(11), COLW - 26), font=SANS_B(11), fill=INK)
    d.text((x + 26, y + 13), src, font=SANS(9), fill=GREY)
    tw = d.textlength(tag, font=SANS_B(8))
    d.text((x + COLW - tw, y + 13), tag, font=SANS_B(8), fill=tag_color(tag))
d.line([14, TOP + 14 * ROWH + 2, 1010, TOP + 14 * ROWH + 2], fill=INK, width=1)

# ---- 12 scenes ----
sy = TOP + 14 * ROWH + 10
d.text((14, sy), "TWELVE SCENES OF THE DAY", font=SERIF_B(16), fill=INK)
SCENES = [
    (scene_globe, "The world, 3 Dec"), (scene_train, "Kim's train to Beijing"),
    (scene_parliament, "India's 850-seat vote"), (scene_capitol, "Epstein Files II"),
    (scene_flood, "SoCal deluge"), (scene_kyiv, "Kyiv under fire"),
    (scene_chess, "Gukesh holds Game 7"), (scene_cricket, "India–NZ drawn 0–0"),
    (scene_oil, "Brent $96"), (scene_rocket, "NASA's orbital harvest"),
    (scene_boat, "Mauritania tragedy"), (scene_candles, "Buffett 96 · Caine 93"),
]
gy = sy + 24
CW, CH, GAP = 159, 74, 8
for i, (fn, cap) in enumerate(SCENES):
    col, row = i % 6, i // 6
    x = 14 + col * (CW + GAP)
    y = gy + row * (CH + 6)
    d.rectangle([x, y, x + CW, y + 52], fill=(255, 255, 255), outline=LINE, width=1)
    fn(x + 1, y + 1, CW - 2, 50)
    cw = d.textlength(cap, font=SANS_B(9))
    d.text((x + (CW - cw) // 2, y + 55), cap, font=SANS_B(9), fill=INK)

# ---- timeline ----
ty = gy + 2 * (CH + 6) + 6
d.text((14, ty), "HOW THE DAY BROKE — TIMES AS REPORTED, 3 DECEMBER", font=SANS_B(11), fill=RED)
d.line([14, ty + 24, 1010, ty + 24], fill=NAVY, width=2)
BEATS = [
    ("00:09 IST", "Gukesh draws Game 7"),
    ("00:53 IST", "NASA's space harvest"),
    ("01:38 IST", "Two AAP MLAs join BJP"),
    ("02:39 IST", "Kyiv toll: 24 killed"),
    ("02:45 IST", "Top stories filed"),
    ("07:30 WIB", "This edition filed"),
]
for i, (t, label) in enumerate(BEATS):
    x = 30 + i * 166
    d.ellipse([x - 5, ty + 19, x + 5, ty + 29], fill=RED, outline=(255, 255, 255), width=1)
    d.text((x - 12, ty + 32), t, font=SANS_B(10), fill=NAVY)
    for j, ln in enumerate(wrap(label, SANS(9), 150)):
        d.text((x - 12, ty + 45 + j * 11), ln, font=SANS(9), fill=(50, 50, 50))

# ---- footer ----
fy = ty + 72
d.line([14, fy, 1010, fy], fill=INK, width=1)
d.text((14, fy + 5),
       "EVIDENCE: OFFICIAL = confirmed by the institution named  ·  REPORTED = carried by two or more outlets  ·  CLAIM = alleged, not confirmed.",
       font=SANS(10), fill=(50, 50, 50))
d.text((14, fy + 18),
       "DATE CHECK: every story was first reported, or was developing, on Thursday 3 December 2026 (all time zones).",
       font=SANS(10), fill=(50, 50, 50))
d.text((14, fy + 31),
       "CORRECTION: Buffett and Caine died on 1 Dec — 3 Dec brought the tributes, not the deaths. Full sources in README.md. Drawn + written 3 Dec 2026.",
       font=SANS(10), fill=(50, 50, 50))

img.save("entry.png", optimize=True)
print("saved entry.png")
import os
print("bytes:", os.path.getsize("entry.png"))
