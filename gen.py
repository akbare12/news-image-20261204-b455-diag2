#!/usr/bin/env python3
"""Render the Friday 4 December 2026 world-news front page (1024x1024).

Geometry: black page, red diagonal bands, map pinned bottom-left.
Facts are the two-source verified pool for 4 Dec 2026; earlier events
keep their real dates on the page.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (10, 10, 12); PANEL = (24, 24, 28); PANEL2 = (34, 33, 38)
INK = (242, 237, 228); MUT = (178, 172, 162); DIM = (128, 124, 118)
RED = (230, 51, 41); REDD = (150, 26, 22); LINE = (74, 72, 78)
CREAM = (250, 246, 236)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def f(path, size): return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, width, fill=INK, lh=None, max_lines=9):
    lh = lh or int(font.size * 1.22)
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def tag(x, y, text, fill=RED):
    tw = d.textlength(text, font=f(FB, 12)) + 14
    d.polygon([(x, y), (x + tw, y), (x + tw - 7, y + 19), (x, y + 19)], fill=fill)
    d.text((x + 7, y + 3), text, font=f(FB, 12), fill=CREAM)
    return x + tw

# ---------- masthead with diagonal slash ----------
d.polygon([(742, 0), (1024, 0), (1024, 96), (838, 118)], fill=RED)
d.polygon([(716, 0), (738, 0), (834, 118), (812, 118)], fill=CREAM)
d.text((26, 14), "FRIDAY 4 DECEMBER 2026", font=f(FS, 44), fill=INK)
d.text((28, 72), "THE WORLD IN ONE DAY", font=f(FB, 24), fill=RED)
d.text((392, 80), "41 STORIES · 6 CONTINENTS · ALL DATED", font=f(FB, 14), fill=MUT)
d.text((846, 26), "ONE", font=f(FB, 30), fill=CREAM)
d.text((846, 58), "DAY", font=f(FB, 30), fill=CREAM)
d.rectangle([0, 118, W, 122], fill=RED)

# ---------- hero scenes (simple pictograms) ----------
def scene_jobs(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 36, 42))
    for i, bh in enumerate([52, 44, 58, 30, 12]):
        bx = x + 26 + i * 52
        d.rectangle([bx, y + h - 16 - bh, bx + 34, y + h - 16], fill=MUT if i < 4 else RED)
    d.line([(x + 20, y + 22), (x + 120, y + 38), (x + 210, y + 30), (x + w - 24, y + h - 34)], fill=RED, width=5)
    d.polygon([(x + w - 24, y + h - 34), (x + w - 48, y + h - 38), (x + w - 30, y + h - 56)], fill=RED)
    d.text((x + w - 118, y + 10), "-6,000", font=f(FB, 30), fill=CREAM)

def scene_papua(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 28, 34))
    d.polygon([(x, y + h), (x + 90, y + 26), (x + 170, y + h)], fill=(70, 68, 76))
    d.polygon([(x + 110, y + h), (x + 215, y + 14), (x + w, y + h)], fill=(52, 50, 58))
    d.polygon([(x + 196, y + 34), (x + 215, y + 14), (x + 236, y + 36), (x + 222, y + 44), (x + 208, y + 44)], fill=CREAM)
    for i in range(7):
        cx, cy = x + 34 + i * 42, y + h - 20 - (i % 3) * 7
        d.ellipse([cx, cy, cx + 13, cy + 13], fill=RED)
        d.line([(cx + 6, cy + 13), (cx + 6, cy + 26)], fill=CREAM, width=3)
    d.text((x + 16, y + 10), "64 DEAD", font=f(FB, 30), fill=CREAM)

def scene_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 30, 40))
    for i in range(4):
        yy = y + h - 26 + i * 7
        d.line([(x + 8, yy), (x + w - 8, yy - 8)], fill=(90, 110, 140), width=3)
    for sx, sc in [(x + 30, 1.0), (x + 150, 0.8), (x + 248, 0.62)]:
        sw, sy = int(96 * sc), y + h - 52
        d.polygon([(sx, sy), (sx + sw, sy), (sx + sw - 14, sy + 20), (sx + 12, sy + 20)], fill=(16, 16, 20), outline=MUT)
        d.rectangle([sx + sw - 30, sy - 18, sx + sw - 10, sy], fill=MUT)
        for k in range(3):
            fx = sx + 16 + k * 22
            d.polygon([(fx, sy - 2), (fx + 8, sy - 30 - k * 6), (fx + 16, sy - 2)], fill=RED if k != 1 else (245, 150, 40))
    d.text((x + 16, y + 10), "3 TANKERS?", font=f(FB, 28), fill=CREAM)

HEROES = [
    ("7 · UNITED STATES · JOBS", scene_jobs, "Payrolls fall 6,000 as hiring stalls",
     "November payrolls fell 6,000 vs +90,000 forecast; jobless rate 4.1% to 4.0% as workforce shrank. Oct revised +144,000. Reuters · BLS"),
    ("1 · INDONESIA · PAPUA", scene_papua, "Police: 62 dead in Papua, 2 in Kendari",
     "Announced Friday on 1–2 Dec unrest: 64 dead, 69 injured, 11,111 displaced; Wamena lost 39. Reuters · AP — OFFICIAL"),
    ("5 · IRAN · HORMUZ", scene_hormuz, "IRGC claims 3 tankers mined, ablaze",
     "Claimed overnight: two north of Khasab, one near Musandam. No ships/casualties named; unverified. AP · Arab News — CLAIM"),
]
hx = 14
for tg, scene, head, deck in HEROES:
    d.rectangle([hx, 130, hx + 324, 340], fill=PANEL, outline=LINE)
    scene(hx + 8, 138, 308, 86)
    tag(hx + 10, 230, tg)
    y = para(hx + 10, 254, head, f(FB, 19), 304, lh=22, max_lines=2)
    para(hx + 10, y + 1, deck, f(FR, 12), 304, fill=MUT, lh=14, max_lines=3)
    hx += 336

# diagonal ticker band
d.polygon([(0, 356), (W, 336), (W, 364), (0, 384)], fill=RED)
d.text((18, 350), "FRIDAY:  RBI +50BP TO 6.00%   ·   BITCOIN TESTS $50,000   ·   SAROV BLAST KILLS 5   ·   YOON: 23 YEARS",
       font=f(FB, 16), fill=CREAM)

CARDS = [
    ("2 · RUSSIA · NUCLEAR", "5 dead at Sarov arms centre",
     "Thu-night blast disclosed Friday: gunpowder charge self-detonated in a conventional, non-nuclear store. Fire out, radiation normal, no public threat. Reuters · AP"),
    ("3 · UKRAINE · WAR", "Kyiv says it hit explosives plant",
     "Sverdlov plant in Dzerzhinsk struck overnight into Friday; GRAU Arsenal 53 also targeted, two industrial sites damaged by drones. Reuters · Ukraine General Staff"),
    ("4 · GAZA · AID", "Camps called 'disaster zones'",
     "Winter committee Friday urged moving displaced families to higher ground. 22,500 flooded/damaged tents was Thursday's count. Anadolu · ANTARA"),
    ("6 · RUSSIA · UK/FRANCE", "Transcript row escalates",
     "UK envoy Nigel Casey told Moscow the Burnham–Macron transcript is fake; Paris summoned a senior Russian official in protest. Reuters · AP"),
    ("8 · INDIA · RATES", "RBI hikes 50bp to 6.00%",
     "MPC voted 5–1 Friday; October retail inflation 6.09% sat above the 6% tolerance ceiling. Stance stays 'calibrated tightening'. RBI · Reuters"),
    ("9 · MARKETS · CRYPTO", "Bitcoin tests $50,000",
     "Friday snapshot near $51,100, lowest since Aug 2024; US spot bitcoin ETFs lost $715.6m on Thursday. CoinDesk · Reuters"),
    ("10 · TECH · OPENAI", "Revenue flat near $50bn",
     "WSJ: annualised revenue to end-November about $50bn, flat two months, nearly 20% under the Q4 internal target. Nvidia fell ~4% early. WSJ · Investopedia"),
    ("11 · S. KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
     "Seoul appeals court Friday, in the drone-to-the-North martial-law pretext case; Kim Yong-hyun 23 years, Yeo In-hyung 10. Reuters · Yonhap"),
    ("12 · N. KOREA · SUBMARINE", "Nuclear sub 'final stage'",
     "S. Korean military assessment disclosed Friday: exterior of the first 8,700-ton nuclear-powered boat nearing completion; reactor unclear. Reuters · Yonhap"),
    ("13 · SAUDI · HOUTHI", "Cruise missile intercepted",
     "Air defences downed a Houthi cruise missile toward Riyadh, second straight night. Four hurt by debris was Thursday. Al Jazeera · SPA"),
]
cx, cy = 14, 392
for i, (tg, head, deck) in enumerate(CARDS):
    x = cx + (i % 5) * 200; y = cy + (i // 5) * 156
    d.rectangle([x, y, x + 192, y + 148], fill=PANEL if i % 2 == 0 else PANEL2, outline=LINE)
    d.polygon([(x, y), (x + 46, y), (x + 34, y + 12), (x, y + 12)], fill=RED)
    d.text((x + 8, y + 14), tg, font=f(FB, 11), fill=RED)
    yy = para(x + 8, y + 30, head, f(FB, 16), 176, lh=19, max_lines=2)
    para(x + 8, yy + 2, deck, f(FR, 11), 176, fill=MUT, lh=13, max_lines=6)

# ---------- world map, bottom-left, numbered pins ----------
MX, MY, MW, MH = 14, 712, 358, 258
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(18, 22, 30), outline=LINE)
d.text((MX + 10, MY + 7), "WHERE IT HAPPENED", font=f(FB, 14), fill=CREAM)
def mp(lon, lat):  # equirectangular into the map box
    return (MX + 12 + (lon + 170) / 340 * (MW - 24), MY + 34 + (78 - lat) / 138 * (MH - 46))
LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-75, 62), (-65, 50), (-70, 44), (-74, 39), (-76, 35), (-81, 31), (-81, 25), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-87, 21), (-83, 9), (-79, 9), (-83, 15), (-92, 15), (-97, 16), (-105, 20), (-110, 24), (-114, 30), (-117, 33), (-122, 37), (-124, 46), (-130, 55), (-150, 60), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -15), (-41, -23), (-48, -28), (-52, -33), (-58, -39), (-62, -41), (-65, -45), (-67, -50), (-68, -55), (-71, -54), (-74, -50), (-73, -44), (-72, -37), (-70, -30), (-70, -20), (-75, -15), (-77, -12), (-80, -5), (-80, 1), (-77, 4)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28), (38, 22), (43, 12), (51, 12), (48, 5), (42, -2), (40, -10), (36, -20), (33, -27), (28, -33), (20, -35), (17, -30), (14, -22), (12, -15), (13, -8), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    [(-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55), (12, 56), (18, 56), (21, 60), (25, 60), (30, 62), (28, 71), (40, 68), (55, 69), (70, 72), (90, 75), (110, 74), (130, 72), (150, 70), (170, 67), (178, 65), (162, 60), (156, 51), (142, 50), (141, 45), (135, 35), (129, 33), (122, 31), (120, 25), (110, 20), (108, 12), (104, 8), (100, 6), (98, 10), (94, 17), (91, 22), (88, 22), (80, 15), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (52, 26), (50, 24), (55, 24), (59, 22), (55, 17), (48, 14), (43, 12), (39, 21), (35, 29), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38), (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37), (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (135, -35), (138, -36), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25), (151, -20), (149, -15), (146, -11), (142, -11), (142, -14), (141, -17), (136, -15), (136, -12), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9), (142, -8), (137, -7), (132, -4)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 59), (-1, 57), (1, 52), (-5, 50)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 42), (139, 38), (136, 34), (132, 33)],
]
for poly in LAND:
    d.polygon([mp(lon, lat) for lon, lat in poly], fill=(96, 92, 88), outline=(150, 145, 138))
PINS = [(7, -98, 39), (1, 138, -4), (5, 56, 26), (2, 43, 55), (3, 31, 49), (4, 34, 31),
        (6, 2, 50), (8, 78, 21), (10, -122, 37), (11, 127, 37), (12, 129, 40), (13, 45, 24)]
for n, lon, lat in PINS:
    px, py = mp(lon, lat)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=CREAM, width=2)
    t = str(n); d.text((px - d.textlength(t, font=f(FB, 11)) / 2, py - 7), t, font=f(FB, 11), fill=CREAM)
d.text((MX + 10, MY + MH - 20), "Pins = story numbers above", font=f(FR, 11), fill=MUT)

# ---------- also today, 14-41 ----------
ALSO = [
    "14 OECD: 2026 world growth 3.2% · OECD/Reuters",
    "15 EU China-tyre duties 23.89–24.01% · Reuters",
    "16 Mercosur leaders in Montevideo · Reuters/CNA",
    "17 Abby Choi ex, in-laws jailed for life · AP/BBC",
    "18 Ethiopia constitution effective 8 Dec · Fana",
    "19 Paris 'shadow fleet' talks, ~40 states · Reuters",
    "20 Estonia may close Baltic to Russia · RND/DW",
    "21 Kyiv mourning; 700/1,600MW power · Reuters",
    "22 4 Syrian officers' bodies in Damascus · SANA",
    "23 Trump: Putin unlikely at G20 · AP/NY Post",
    "24 Bolton sentencing, 5 yrs sought · Reuters",
    "25 Japan weighs ¥70tn defence budget · Reuters",
    "26 France backs Tesla driving OK · Reuters",
    "27 EU banks: €500m+ defence fund · Reuters",
    "28 Tesla driving upgrade rolls out China · Reuters",
    "29 Kioxia US listing, ¥2.2tn buyback · Reuters",
    "30 AirAsia carbon fee RM2–RM15 · Reuters/AFP",
    "31 Sensex +429.57 to 83,796.94 · BusinessLine",
    "32 STOXX 600 -0.25% to 654.91 open · Reuters",
    "33 Brent ~$93, gold ~$3,735 Fri · Moneycontrol",
    "34 Verstappen tops Abu Dhabi FP1 · BBC",
    "35 Valverde at Real Madrid to 2031 · Reuters",
    "36 Andhra chase 204/5 into SMAT final · IANS",
    "37 KL Rahul India ODI vice-captain · Reuters",
    "38 Amarinder quits BJP for Congress · PTI",
    "39 Kenyan mother home, sentence void · People Daily",
    "40 M5.3 quake NW Lata, Solomons · USGS",
    "41 Baroda beat Vidarbha by 7 wkts · IANS",
]
d.text((386, 712), "ALSO ON FRIDAY 4 DECEMBER", font=f(FB, 16), fill=RED)
d.polygon([(386, 736), (1010, 736), (1010, 739), (386, 739)], fill=LINE)
for i, s in enumerate(ALSO):
    x = 386 + (i // 14) * 316; y = 746 + (i % 14) * 16
    d.text((x, y), s, font=f(FR, 11), fill=INK)

# ---------- footer: date check + sources ----------
d.rectangle([0, 978, W, 1024], fill=RED)
d.text((16, 984), "DATE CHECK — NOT Friday news, kept out: Kyiv mall strike, Nepal 3,915, WMO El Niño, Kim Jong Un China trip (all Thu 3 Dec).",
       font=f(FB, 12), fill=CREAM)
d.text((16, 1003), "Two-source verified for 4 Dec 2026. Earlier events keep their real dates. Sources named on every story.",
       font=f(FR, 12), fill=CREAM)

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
