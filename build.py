#!/usr/bin/env python3
"""Build entry.png for news-image-20261205 v2.

Fresh composition, written for this entry: a one-page newspaper front
page for Saturday 5 December 2026 with 12 verified stories. A giant
cracked bitcoin coin falling from a storm sky leads the page; Cuba,
Bolton and Lebanon get picture panels; the other 8 stories run in an
"ALSO TODAY" strip. ALL text is drawn with real PIL fonts (DejaVu) --
zero AI-generated text anywhere.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")

W, H = 1024, 1024
CREAM = (247, 242, 228)
INK = (24, 24, 24)
RED = (168, 18, 28)
NAVY = (30, 56, 92)
GREY = (96, 90, 78)
RULE = (24, 24, 24)
LIGHT = (203, 195, 174)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def crop_resize(path, tw, th, crop_y=None):
    """Center-crop to target aspect, then resize (Lanczos)."""
    im = Image.open(path).convert("RGB")
    sw, sh = im.size
    target = tw / th
    ch = int(sw / target)
    if ch >= sh:
        ch = sh
        cw = int(sh * target)
        x0 = (sw - cw) // 2
        box = (x0, 0, x0 + cw, sh)
    else:
        y0 = (sh - ch) // 2 if crop_y is None else crop_y
        y0 = max(0, min(y0, sh - ch))
        box = (0, y0, sw, y0 + ch)
    return im.crop(box).resize((tw, th), Image.Resampling.LANCZOS)


BTC = "media-generation-scene-bitcoin-crash-0-df757a82-c43a-4e0a-9ddb-586e2a847b18.webp"
HAVANA = "media-generation-scene-havana-leaflets-0-d8610fdc-39b4-427b-af06-171f63cb96e4.webp"
BOLTON = "media-generation-scene-bolton-court-0-83a8093a-7296-4d3e-a855-293e201a0874.webp"
LEBANON = "media-generation-scene-lebanon-protest-0-c6f61d4e-f27f-4932-a5fb-dcd5411c7747.webp"

# ALSO TODAY: stories 05-12 (01-04 are the picture panels).
ALSO = [
    ("05", "CHINA", "Kim ends first state visit to China",
     "Kim Jong Un wraps up his first state visit, meeting Xi Jinping."),
    ("06", "UNITED STATES", "Fort Hood gunman to be executed today",
     "Nidal Hasan, who killed 13 in the 2009 shooting, faces execution."),
    ("07", "CHESS", "Gukesh\u2013Sindarov draw Game 9",
     "World title match drawn; Sindarov leads by 2 points."),
    ("08", "NORWAY", "Nobel Peace chair not reappointed",
     "A first in the prize's 125-year history, for J\u00f8rgen Watne Frydnes."),
    ("09", "RUSSIA", "Fire at Sarov nuclear centre kills 5",
     "Blaze at the Russian nuclear research centre claims five lives."),
    ("10", "VENEZUELA", "Gonz\u00e1lez returns after 2 years in exile",
     "Opposition leader Edmundo Gonz\u00e1lez is back in Venezuela."),
    ("11", "GAZA", "Winter rain floods refugee camps",
     "Heavy seasonal rain swamps tents in Gaza's displacement camps."),
    ("12", "GERMANY", "Berlin summons Russia's ambassador",
     "After a drone damaged the German embassy in Kyiv."),
]


def panel_caption(d, x, y, w, num, kicker, head, deck, head_size=15):
    """Kicker + headline (<=2 lines) + deck (1-2 lines). Returns end y."""
    d.text((x, y), f"{num}  {kicker}", font=SANS_B(11), fill=RED)
    y += 15
    for line in wrap(d, head, SERIF_B(head_size), w)[:2]:
        d.text((x, y), line, font=SERIF_B(head_size), fill=INK)
        y += head_size + 4
    for line in wrap(d, deck, SANS(11), w)[:2]:
        d.text((x, y), line, font=SANS(11), fill=GREY)
        y += 14
    return y


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 16
    CW = W - 2 * M
    y = 10

    # ---------- masthead ----------
    d.text((W // 2, y), "THE WORLD", font=SERIF_B(60), fill=INK, anchor="ma")
    y += 66
    d.line([(M, y), (W - M, y)], fill=RULE, width=3)
    y += 8
    d.text((W // 2, y), "SATURDAY, 5 DECEMBER 2026", font=SERIF_B(31),
           fill=RED, anchor="ma")
    y += 38
    d.text((W // 2, y),
           "12 VERIFIED STORIES  \u2022  BITCOIN  \u2022  CUBA  \u2022  BOLTON  \u2022  LEBANON",
           font=SANS_B(12), fill=NAVY, anchor="ma")
    y += 18
    d.line([(M, y), (W - M, y)], fill=RULE, width=3)
    d.line([(M, y + 4), (W - M, y + 4)], fill=RULE, width=1)
    y += 12

    # ---------- lead headline + deck ----------
    d.text((W // 2, y), "BITCOIN CRASHES BELOW $50,000",
           font=SERIF_B(42), fill=INK, anchor="ma")
    y += 50
    d.text((W // 2, y),
           "First time under $50,000 since August 2024 \u2014 then under $48,000 \u2014 "
           "as quantum fears shake crypto",
           font=SANS(13), fill=INK, anchor="ma")
    y += 20
    d.line([(M, y), (W - M, y)], fill=LIGHT, width=1)
    y += 8

    # ---------- picture row: BTC lead + Havana/Bolton stack ----------
    img_top = y
    img_h = 210
    lead_w = 620
    side_w = CW - lead_w - 10
    side_h = (img_h - 8) // 2
    btc = crop_resize(os.path.join(SCENES, BTC), lead_w, img_h, crop_y=60)
    img.paste(btc, (M, img_top))
    d.rectangle([M, img_top, M + lead_w, img_top + img_h], outline=INK, width=1)
    hav = crop_resize(os.path.join(SCENES, HAVANA), side_w, side_h, crop_y=120)
    img.paste(hav, (M + lead_w + 10, img_top))
    d.rectangle([M + lead_w + 10, img_top, W - M, img_top + side_h],
                outline=INK, width=1)
    bol = crop_resize(os.path.join(SCENES, BOLTON), side_w, side_h, crop_y=60)
    img.paste(bol, (M + lead_w + 10, img_top + side_h + 8))
    d.rectangle([M + lead_w + 10, img_top + side_h + 8, W - M,
                 img_top + img_h], outline=INK, width=1)
    y = img_top + img_h + 8

    # ---------- captions under the three pictures ----------
    cap_top = y
    end_btc = panel_caption(
        d, M, y, lead_w, "01", "MARKETS \u2022 CRYPTO",
        "The giant coin cracks and falls from the sky",
        "Bear market 400+ days; quantum fears shake crypto.")
    end_hav = panel_caption(
        d, M + lead_w + 10, y, side_w, "02", "CUBA",
        "Leaflets rain on Havana",
        "Small plane drops pro-vote leaflets over Havana.")
    end_bol = panel_caption(
        d, M + lead_w + 10, cap_top + 48, side_w, "03", "UNITED STATES",
        "Bolton gets 6 months",
        "Ex-Trump adviser, 78: 6 months, $2.25m fine.")
    y = max(end_btc, end_hav, end_bol) + 6
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 8
    print("captions end:", end_btc, end_hav, end_bol, "-> y", y)

    # ---------- Lebanon row: picture left, story right ----------
    leb_top = y
    leb_h = 150
    leb_w = 470
    leb = crop_resize(os.path.join(SCENES, LEBANON), leb_w, leb_h, crop_y=40)
    img.paste(leb, (M, leb_top))
    d.rectangle([M, leb_top, M + leb_w, leb_top + leb_h], outline=INK, width=1)
    rx = M + leb_w + 14
    rw = W - M - rx
    d.text((rx, leb_top), "04  LEBANON", font=SANS_B(12), fill=RED)
    ty = leb_top + 18
    for line in wrap(d, "Grenade attack wounds 3 soldiers amid Hezbollah protests",
                     SERIF_B(20), rw)[:3]:
        d.text((rx, ty), line, font=SERIF_B(20), fill=INK)
        ty += 25
    ty += 2
    for line in wrap(d, "The blast hits troops as demonstrators take to the streets; "
                     "tensions rise across the capital.", SANS(12), rw)[:3]:
        d.text((rx, ty), line, font=SANS(12), fill=GREY)
        ty += 16
    y = leb_top + leb_h + 8
    print("lebanon row ends y", y, "text ends", ty)

    # ---------- ALSO TODAY strip ----------
    d.rectangle([M, y, W - M, y + 28], fill=NAVY)
    d.text((M + 10, y + 14), "ALSO TODAY \u2014 THE REST OF THE DAY IN 8 STORIES",
           font=SANS_B(13), fill=(255, 255, 255), anchor="lm")
    y += 28 + 8
    col_w = (CW - 16) // 2
    row_h = 56
    for i, (num, kicker, head, deck) in enumerate(ALSO):
        col = i % 2
        row = i // 2
        x = M + col * (col_w + 16)
        cy = y + row * row_h
        d.text((x, cy), num, font=SERIF_B(20), fill=RED)
        tx = x + 34
        d.text((tx, cy + 1), kicker, font=SANS_B(10), fill=NAVY)
        d.text((tx, cy + 15), head, font=SERIF_B(13), fill=INK)
        d.text((tx, cy + 33), deck, font=SANS(11), fill=GREY)
        if col == 0:
            d.line([(x, cy + row_h - 4), (x + col_w, cy + row_h - 4)],
                   fill=LIGHT, width=1)
    y = y + 4 * row_h + 2
    print("also-today ends y", y)

    # ---------- footer ----------
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 6
    d.text((W // 2, y),
           "Sources: Reuters \u00b7 BBC \u00b7 The Wall Street Journal \u00b7 "
           "Al Jazeera \u00b7 TradingView",
           font=SANS(10), fill=GREY, anchor="ma")
    y += 14
    d.text((W // 2, y),
           "All 12 stories verified from reports published Saturday 5 December 2026. "
           "Illustrations, not news photographs.",
           font=SANS(10), fill=GREY, anchor="ma")
    print("footer ends at", y + 12, "of", H)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True, compress_level=9)
    size = os.path.getsize(out)
    print("saved", out, img.size, size, "bytes")
    if size > 1_000_000:
        # Newspaper engraving style survives palette quantisation well.
        pal = img.convert("P", palette=Image.Palette.ADAPTIVE, colors=256)
        pal.save(out, "PNG", optimize=True, compress_level=9)
        print("quantised to 256 colours:", os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
