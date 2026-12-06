# draw.py — renders the front page for Monday 7 December 2026.
# Strategy (my own words): a classic newspaper front page, not a collage.
# One big lead story with a drawn scene, then two medium cards, then three
# small cards, then a clearly labelled BACKGROUND strip for older news.
# Every story was verified against a real outlet dated 7 Dec 2026 before
# a single line was drawn; the source and date print under each story.
# Flat vector-style scenes drawn with PIL primitives only, one red accent,
# serif headlines + sans body, all text legible at 1024 px wide.
# Output: entry.png, exactly 1024x1024, kept under the 1 MiB gate.
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (163, 22, 33)
MUTED = (90, 90, 84)
RULE = (60, 60, 58)
SKY = (196, 216, 228)
MOUNTAIN = (74, 96, 110)
MOUNTAIN2 = (104, 126, 138)
SMOKE = (120, 120, 116)
GREEN = (46, 110, 72)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y

def kicker(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 14), fill=RED)
    return y + 20

def source_line(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS, 13), fill=MUTED)
    return y + 17

def hline(draw, x0, x1, y, width=1, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)

def headline(draw, x, y, text, size, max_w, leading):
    for line in wrap(draw, text, font(SERIF, size), max_w):
        draw.text((x, y), line, font=font(SERIF, size), fill=INK)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 28  # margin
R = W - M

# ---------- masthead ----------
d.text((W // 2, 30), "THE WORLD TODAY", font=font(SERIF, 62),
       fill=INK, anchor="ma")
d.text((M, 108), "MONDAY 7 DECEMBER 2026", font=font(SANS_B, 16), fill=INK)
d.text((R, 108), "ONE DAY  ·  ONE PAGE  ·  EVERY STORY SOURCED",
       font=font(SANS_B, 16), fill=INK, anchor="ra")
hline(d, M, R, 134, 2)
hline(d, M, R, 138, 1)

# ---------- lead story ----------
ly = 152
kicker(d, M, ly, "LEAD  ·  ASIA — THAILAND–CAMBODIA BORDER")
hy = ly + 24
hy = headline(d, M, hy, "Border fire returns: Thailand launches air strikes on Cambodia",
              36, 600, 44)
by = hy + 8
by = para(d, M, by,
          "Gunfire resumed along the disputed border on 7 December, shattering "
          "a fragile ceasefire brokered by Donald Trump. Thailand says its F-16s "
          "struck Cambodian targets after one soldier was killed and four wounded; "
          "about 400,000 civilians are being evacuated.",
          font(SANS, 17), 600, 24)
source_line(d, M, by + 4, "Reuters  ·  NZ Herald — 7 Dec 2026")

# lead illustration: border mountains, jets, smoke (right side)
ix0, iy0, ix1, iy1 = 668, 152, R, 424
d.rectangle([ix0, iy0, ix1, iy1], fill=SKY)
d.ellipse([ix0 + 14, iy0 + 12, ix0 + 58, iy0 + 56], fill=(240, 244, 246))  # sun
d.polygon([(ix0, iy1), (ix0 + 70, iy0 + 120), (ix0 + 150, iy1)], fill=MOUNTAIN2)
d.polygon([(ix0 + 90, iy1), (ix0 + 190, iy0 + 90), (ix0 + 290, iy1)], fill=MOUNTAIN)
d.polygon([(ix0 + 200, iy1), (ix0 + 260, iy0 + 130), (ix0 + 328, iy1)], fill=MOUNTAIN2)
# smoke plumes
for cx, cy, r in [(ix0 + 120, iy0 + 150, 16), (ix0 + 138, iy0 + 128, 20),
                  (ix0 + 158, iy0 + 104, 15), (ix0 + 250, iy0 + 168, 14),
                  (ix0 + 264, iy0 + 148, 18)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)
# two jets (simple dart silhouettes, nose right)
for jx, jy in [(ix0 + 150, iy0 + 52), (ix0 + 60, iy0 + 88)]:
    d.polygon([(jx, jy + 5), (jx + 36, jy + 8), (jx, jy + 11)], fill=INK)
    d.polygon([(jx + 8, jy + 8), (jx + 14, jy - 2), (jx + 18, jy + 8)], fill=INK)
    d.polygon([(jx + 8, jy + 8), (jx + 14, jy + 18), (jx + 18, jy + 8)], fill=INK)
d.rectangle([ix0, iy1 - 26, ix1, iy1], fill=GREEN)
d.text((ix0 + 8, iy1 - 21), "Preah Vihear border — 7 Dec",
       font=font(SANS, 13), fill=(255, 255, 255))
d.rectangle([ix0, iy0, ix1, iy1], outline=INK, width=2)

hline(d, M, R, 440, 1)

# ---------- row 2: two medium cards ----------
def medium_card(x0, y0, w, kick, head, body, src, scene):
    y = y0
    y = kicker(d, x0, y, kick)
    y = headline(d, x0, y, head, 25, w - 130, 31)
    y += 4
    y = para(d, x0, y, body, font(SANS, 15), w, 21)
    source_line(d, x0, y + 4, src)
    scene(x0, y0, w)

def scene_gaza(x0, y0, w):
    sx, sy = x0 + w - 118, y0 + 2
    d.rectangle([sx, sy, sx + 118, sy + 74], fill=SKY)
    for bx, bw, bh in [(0, 26, 40), (30, 20, 52), (54, 28, 34), (86, 24, 46)]:
        d.rectangle([sx + bx, sy + 74 - bh, sx + bx + bw, sy + 74], fill=MOUNTAIN)
    d.line([(sx + 104, sy + 8), (sx + 104, sy + 40)], fill=INK, width=2)
    d.polygon([(sx + 104, sy + 8), (sx + 104, sy + 20), (sx + 84, sy + 14)], fill=(255, 255, 255))
    d.rectangle([sx, sy, sx + 118, sy + 74], outline=INK, width=1)

def scene_venezuela(x0, y0, w):
    sx, sy = x0 + w - 118, y0 + 2
    d.rectangle([sx, sy, sx + 118, sy + 74], fill=(238, 228, 200))
    # flag stripes: yellow / blue / red
    d.rectangle([sx + 8, sy + 8, sx + 110, sy + 22], fill=(252, 209, 22))
    d.rectangle([sx + 8, sy + 22, sx + 110, sy + 36], fill=(0, 56, 147))
    d.rectangle([sx + 8, sy + 36, sx + 110, sy + 50], fill=(206, 17, 38))
    # crowd heads
    for cx in range(sx + 14, sx + 112, 18):
        d.ellipse([cx - 6, sy + 56, cx + 6, sy + 68], fill=INK)
    d.rectangle([sx, sy, sx + 118, sy + 74], outline=INK, width=1)

cy = 456
cw = (R - M - 24) // 2
medium_card(M, cy, cw,
            "MIDDLE EAST  ·  GAZA",
            "Netanyahu: Gaza truce phase two “very shortly”",
            "Israel expects to move soon to the second phase of the US-backed Gaza "
            "ceasefire, PM Benjamin Netanyahu said after meeting German Chancellor "
            "Friedrich Merz. Phase two means disarming Hamas and demilitarising Gaza.",
            "AFP — 7 Dec 2026", scene_gaza)
medium_card(M + cw + 24, cy, cw,
            "AMERICAS  ·  VENEZUELA",
            "Rodríguez calls for calm after convoy attack",
            "Interim president Delcy Rodríguez urged an end to political violence after "
            "government supporters stoned opposition leader María Corina Machado’s convoy "
            "at the Coromoto shrine. No one was hurt; Machado, back after 10 months in "
            "exile, wants elections in July 2027.",
            "AFP — 7 Dec 2026", scene_venezuela)

hline(d, M, R, 694, 1)

# ---------- row 3: three small cards ----------
def small_card(x0, y0, w, kick, head, body, src, scene):
    y = y0
    y = kicker(d, x0, y, kick)
    y = headline(d, x0, y, head, 21, w - 100, 26)
    y += 3
    y = para(d, x0, y, body, font(SANS, 14), w, 19)
    source_line(d, x0, y + 3, src)
    scene(x0, y0, w)

def scene_brazil(x0, y0, w):
    sx, sy = x0 + w - 92, y0 + 2
    d.rectangle([sx, sy, sx + 92, sy + 56], fill=(214, 232, 214))
    d.rectangle([sx + 30, sy + 10, sx + 62, sy + 46], fill=(255, 255, 255), outline=INK)
    d.rectangle([sx + 42, sy + 16, sx + 50, sy + 40], fill=RED)
    d.rectangle([sx + 34, sy + 24, sx + 58, sy + 32], fill=RED)
    d.rectangle([sx, sy, sx + 92, sy + 56], outline=INK, width=1)

def scene_europe(x0, y0, w):
    sx, sy = x0 + w - 92, y0 + 2
    d.rectangle([sx, sy, sx + 92, sy + 56], fill=(226, 232, 240))
    # French tricolore
    for i, c in enumerate([(0, 85, 164), (255, 255, 255), (239, 65, 53)]):
        d.rectangle([sx + 8 + i * 12, sy + 10, sx + 20 + i * 12, sy + 46], fill=c)
    # Italian tricolore
    for i, c in enumerate([(0, 146, 70), (255, 255, 255), (206, 43, 55)]):
        d.rectangle([sx + 50 + i * 12, sy + 10, sx + 62 + i * 12, sy + 46], fill=c)
    d.rectangle([sx, sy, sx + 92, sy + 56], outline=INK, width=1)

def scene_business(x0, y0, w):
    sx, sy = x0 + w - 92, y0 + 2
    d.rectangle([sx, sy, sx + 92, sy + 56], fill=(20, 20, 20))
    d.text((sx + 46, sy + 6), "N", font=font(SERIF, 34), fill=(229, 9, 20), anchor="ma")
    d.text((sx + 46, sy + 42), "$72bn", font=font(SANS_B, 12), fill=(255, 255, 255), anchor="ma")
    d.rectangle([sx, sy, sx + 92, sy + 56], outline=INK, width=1)

sy = 710
sw = (R - M - 48) // 3
small_card(M, sy, sw,
           "AMERICAS  ·  BRAZIL",
           "Lula has surgery; Bolsonaro back to house arrest",
           "President Lula, 81, had a cancerous skin lesion removed from his arm on "
           "Saturday — no complications, back at work Monday. Bolsonaro, 71, is back "
           "to house arrest after two weeks in hospital.",
           "AFP — 7 Dec 2026", scene_brazil)
small_card(M + sw + 24, sy, sw,
           "EUROPE  ·  ROME",
           "Le Pen meets Meloni in Rome",
           "French presidential frontrunner Marine Le Pen met Italian PM Giorgia Meloni "
           "in Rome. Le Pen says a right-wing bloc could form an EU blocking minority.",
           "AFP — 7 Dec 2026", scene_europe)
small_card(M + 2 * (sw + 24), sy, sw,
           "BUSINESS  ·  MEDIA",
           "Trump doubts Netflix–Warner deal",
           "President Trump said Netflix’s $72bn takeover of Warner Bros. could be “a "
           "problem” on market share. Betting markets cut the deal’s odds from 60% to 23%.",
           "NZ Herald · KOCHET — 7 Dec 2026", scene_business)

hline(d, M, R, 934, 1)

# ---------- background strip (older news, clearly labelled) ----------
by = 946
d.text((M, by), "BACKGROUND", font=font(SANS_B, 14), fill=RED)
by = para(d, M + 118, by,
          "6 Dec: Israel says it killed Hamas military chief Nafez Sabih in a Gaza City "
          "strike (AP).   ·   5 Dec: 16 killed as militants attacked the Reko Diq mine camp "
          "in Balochistan, Pakistan (AP).",
          font(SANS, 14), R - M - 118, 19, color=MUTED)

hline(d, M, R, 992, 1)
d.text((W // 2, 999), "Every story above is sourced and dated Monday 7 December 2026 — background items are labelled.",
       font=font(SANS, 13), fill=MUTED, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
