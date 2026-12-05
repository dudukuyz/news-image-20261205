#!/usr/bin/env python3
"""Draw the front page for Saturday 5 December 2026 (make.fun news-image-20261205).

Modern magazine front page, 1024x1024 PNG. All stories are real events first
reported on 5 December 2026 (WSJ/Decrypt, Al Jazeera, BBC, The Hindu, UN, RBI).
Run: python3 draw_frontpage.py  -> writes entry.png next to this script.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 245, 233)
INK = (20, 20, 20)
RED = (200, 16, 46)
NAVY = (14, 42, 71)
TEAL = (14, 124, 123)
GOLD = (232, 161, 0)
ORANGE = (232, 93, 4)
BLUE = (43, 94, 167)
GREEN = (46, 125, 50)
DARKGOLD = (176, 124, 0)
WHITE = (255, 255, 255)
GREY = (90, 86, 76)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_burst(d, cx, cy, r, color):
    import math
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def draw_coin(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(150, 100, 0), width=4)
    d.ellipse([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], outline=(150, 100, 0), width=2)
    d.text((cx, cy), "B", font=font(FB, r), fill=(120, 78, 0), anchor="mm")


def draw_chart(d, x0, y0, x1, y1):
    # dark panel with a falling red line chart and candlesticks
    d.rectangle([x0, y0, x1, y1], fill=NAVY)
    d.rectangle([x0, y0, x1, y1], outline=INK, width=3)
    for gy in range(4):
        yy = y0 + 20 + gy * ((y1 - y0 - 40) // 3)
        d.line([(x0 + 14, yy), (x1 - 14, yy)], fill=(60, 90, 130), width=1)
    pts = [(x0 + 24, y0 + 42), (x0 + 90, y0 + 66), (x0 + 150, y0 + 60),
           (x0 + 210, y0 + 108), (x0 + 268, y0 + 96), (x0 + 330, y0 + 150),
           (x0 + 386, y0 + 168)]
    d.line(pts, fill=RED, width=7, joint="curve")
    for (px, py) in pts[1:]:
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=WHITE)
    d.text((x0 + 18, y1 - 34), "BTC / USD  ·  5 DEC", font=font(FB, 22), fill=WHITE)
    d.text((x1 - 18, y1 - 34), "DOWN", font=font(FB, 22), fill=(255, 90, 90), anchor="ra")


def make_icon(kind, color):
    """Small 56x56 icon drawn on a transparent tile, pasted into the header band."""
    im = Image.new("RGBA", (56, 56), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ix, iy = 2, 2
    if kind == "burst":
        draw_burst(d, ix + 26, iy + 26, 26, color)
        d.ellipse([ix + 18, iy + 18, ix + 34, iy + 34], fill=WHITE)
    elif kind == "gavel":
        d.rectangle([ix + 6, iy + 34, ix + 46, iy + 42], fill=color)
        d.rectangle([ix + 24, iy + 8, ix + 30, iy + 46], fill=color)
        d.rectangle([ix + 2, iy + 46, ix + 50, iy + 52], fill=color)
    elif kind == "board":
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([ix + c * 13, iy + r * 13, ix + c * 13 + 13, iy + r * 13 + 13], fill=color)
        d.ellipse([ix + 34, iy + 4, ix + 48, iy + 18], fill=INK)
    elif kind == "globe":
        d.ellipse([ix, iy, ix + 52, iy + 52], outline=color, width=4)
        d.arc([ix + 8, iy + 10, ix + 44, iy + 42], 200, 340, fill=color, width=3)
        d.line([(ix, iy + 26), (ix + 52, iy + 26)], fill=color, width=3)
    elif kind == "crack":
        d.rectangle([ix + 4, iy + 6, ix + 48, iy + 46], fill=(240, 220, 120), outline=color, width=3)
        d.line([(ix + 12, iy + 6), (ix + 20, iy + 20), (ix + 14, iy + 30), (ix + 26, iy + 46)],
               fill=INK, width=3)
    elif kind == "bank":
        d.polygon([(ix, iy + 14), (ix + 26, iy), (ix + 52, iy + 14)], fill=color)
        for c in range(4):
            d.rectangle([ix + 4 + c * 13, iy + 18, ix + 12 + c * 13, iy + 44], fill=color)
        d.rectangle([ix, iy + 46, ix + 52, iy + 52], fill=color)
    return im


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 92], fill=INK)
    d.text((28, 46), "THE WORLD IN ONE PAGE", font=font(FS, 47), fill=WHITE, anchor="lm")
    d.text((W - 28, 46), "No. 339", font=font(FB, 22), fill=GOLD, anchor="rm")

    # ---- date bar ----
    d.rectangle([0, 92, W, 140], fill=RED)
    d.text((28, 116), "SATURDAY 5 DECEMBER 2026", font=font(FB, 34), fill=WHITE, anchor="lm")
    d.text((W - 28, 116), "6 STORIES  ·  ONE DAY", font=font(FB, 24), fill=WHITE, anchor="rm")

    # ---- hero: Bitcoin ----
    hy0, hy1 = 140, 528
    d.rectangle([0, hy0, W, hy1], fill=PAPER)
    d.rectangle([0, hy0, 10, hy1], fill=RED)
    d.text((30, hy0 + 26), "MARKETS  ·  HERO STORY", font=font(FB, 24), fill=RED)
    head = wrap(d, "BITCOIN SLIDES BELOW $50,000", font(FB, 54), 520)
    y = hy0 + 62
    for ln in head:
        d.text((30, y), ln, font=font(FB, 54), fill=INK)
        y += 62
    sub = "Crypto fear hits a record low as the sell-off deepens."
    for ln in wrap(d, sub, font(FR, 26), 520):
        d.text((30, y + 8), ln, font=font(FR, 26), fill=(40, 40, 40))
        y += 35
    y += 14
    for ln in wrap(d, "First reported 5 Dec — Wall Street Journal · Decrypt",
                   font(FB, 20), 520):
        d.text((30, y), ln, font=font(FB, 20), fill=GREY)
        y += 26
    # hero chart panel, right side
    draw_chart(d, 580, hy0 + 24, 996, hy1 - 24)
    draw_coin(d, 916, hy0 + 78, 44)

    # ---- divider ----
    d.rectangle([0, 528, W, 536], fill=INK)

    # ---- story grid: 3 cols x 2 rows ----
    tiles = [
        ("LEBANON", ORANGE, "Grenade blast wounds 3 soldiers",
         "Attack amid Hezbollah protests in Beirut.", "burst"),
        ("UNITED STATES", NAVY, "Bolton jailed for 6 months",
         "Ex-Trump adviser sentenced over classified material.", "gavel"),
        ("CHESS", TEAL, "Game 9 ends in a draw",
         "Sindarov holds a two-point lead over Gukesh.", "board"),
        ("AFRICA", DARKGOLD, "UN seeks $2.8bn to fight famine",
         "Aid appeal for the Horn of Africa.", "globe"),
        ("UKRAINE", BLUE, "Strikes kill 25 in Kyiv",
         "German embassy damaged; Berlin summons envoy.", "crack"),
        ("INDIA", GREEN, "RBI lifts repo rate to 6%",
         "A 50-point hike to tame inflation.", "bank"),
    ]
    gx, gy = 24, 552
    tw, th, gap = 318, 192, 14
    for i, (tag, color, head, summ, icon) in enumerate(tiles):
        col, row = i % 3, i // 3
        x0 = gx + col * (tw + gap)
        y0 = gy + row * (th + gap)
        x1, y1 = x0 + tw, y0 + th
        d.rectangle([x0, y0, x1, y1], fill=WHITE, outline=(200, 194, 178), width=2)
        d.rectangle([x0, y0, x1, y0 + 34], fill=color)
        d.text((x0 + 12, y0 + 17), tag, font=font(FB, 20), fill=WHITE, anchor="lm")
        _ic = make_icon(icon, WHITE).resize((26, 26))
        img.paste(_ic, (x1 - 34, y0 + 4), _ic)
        # headline (2 lines max) + summary
        hl = wrap(d, head, font(FB, 29), tw - 24)
        yy = y0 + 46
        for ln in hl[:2]:
            d.text((x0 + 12, yy), ln, font=font(FB, 28), fill=INK)
            yy += 34
        for ln in wrap(d, summ, font(FR, 20), tw - 24):
            d.text((x0 + 12, yy + 4), ln, font=font(FR, 20), fill=(60, 58, 50))
            yy += 26

    # ---- footer ticker ----
    fy0 = 952
    d.rectangle([0, fy0, W, H], fill=INK)
    d.text((28, fy0 + 34),
           "ALSO TODAY:  World Soil Day  ·  5.5 quake in Turkey  ·  4 cheetah cubs born at Kuno",
           font=font(FB, 19), fill=WHITE, anchor="lm")
    d.text((28, fy0 + 60),
           "Gagan Narang to head the Indian Olympic body  ·  Heavy rains flood camps in Gaza",
           font=font(FR, 19), fill=(200, 200, 200), anchor="lm")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
