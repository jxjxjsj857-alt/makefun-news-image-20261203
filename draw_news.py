#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

A newspaper front page: masthead with the date, one lead story, six story
cards in two rows, and a bottom ticker of further headlines. All strings are
hard-coded below; nothing is fetched from the network. Run it, then check
entry.png is a whole PNG under 1 MiB.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 238)
INK = (18, 18, 18)
RED = (172, 32, 32)
NAVY = (16, 34, 64)
GREY = (96, 92, 84)
GOLD = (176, 132, 30)
CARD = (255, 255, 255)
LINE = (205, 200, 188)
TEAL = (13, 92, 84)
BROWN = (120, 72, 20)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def put_lines(d, lines, x, y, font, fill, leading):
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def card(d, x, y, w, h, kicker, colour, headline, body, head_size=25, max_body=2):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + w, y + 9], fill=colour)
    tx = x + 16
    d.text((tx, y + 20), kicker, font=fnt(SANS_B, 17), fill=colour)
    hl = wrap_text(d, headline, fnt(SANS_B, head_size), w - 32)[:2]
    y = put_lines(d, hl, tx, y + 46, fnt(SANS_B, head_size), INK, head_size + 6)
    bl = wrap_text(d, body, fnt(SANS, 18), w - 32)[:max_body]
    put_lines(d, bl, tx, y + 8, fnt(SANS, 18), (60, 58, 52), 24)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((32, 16), "THE WORLD IN ONE DAY", font=fnt(SERIF_B, 58), fill=(255, 255, 255))
    d.text((32, 84), "THURSDAY, 3 DECEMBER 2026  ·  THE DAY'S WORLD NEWS IN ONE IMAGE",
           font=fnt(SANS_B, 19), fill=(196, 205, 226))
    d.rectangle([0, 118, W, 122], fill=GOLD)

    # ---- lead story ----
    lx, ly, lw = 32, 140, 620
    d.text((lx, ly), "LEAD STORY", font=fnt(SANS_B, 18), fill=RED)
    hl = wrap_text(d, "Buffett, the Oracle of Omaha, dies at 96",
                   fnt(SERIF_B, 44), lw)
    y = put_lines(d, hl, lx, ly + 28, fnt(SERIF_B, 44), INK, 52)
    body = ("Warren Buffett, the legendary investor who built Berkshire "
            "Hathaway into an empire, has died aged 96. Tributes poured in "
            "from world leaders and investors.")
    bl = wrap_text(d, body, fnt(SANS, 20), lw)[:3]
    y = put_lines(d, bl, lx, y + 10, fnt(SANS, 20), (52, 50, 46), 27)
    # small motif: rising bars under a gold coin
    bx, by = lx, y + 14
    d.ellipse([bx, by, bx + 62, by + 62], fill=GOLD, outline=(140, 102, 18), width=3)
    d.text((bx + 21, by + 13), "B", font=fnt(SERIF_B, 34), fill=(255, 255, 255))
    bars = [22, 36, 30, 50, 62]
    for i, bh in enumerate(bars):
        x0 = bx + 82 + i * 30
        d.rectangle([x0, by + 62 - bh, x0 + 20, by + 62], fill=TEAL)

    # ---- right column: two stacked cards ----
    rx, rw = 676, 316
    card(d, rx, 140, rw, 168, "ASIA · DIPLOMACY", RED,
         "Xi meets Kim in Beijing", "Kim's first state visit to China in 15 years.", 24)
    card(d, rx, 324, rw, 168, "INDIA · PARLIAMENT", NAVY,
         "India votes to expand parliament", "Lok Sabha passes bills for 850 seats, 33% for women.", 24)

    # ---- middle row: three cards ----
    my = 512
    cw, gap = 316, 20
    card(d, 32, my, cw, 210, "SPACE · SECURITY", BROWN,
         "Pentagon: China tested a space weapon",
         "Reuters reports an October test in low Earth orbit, citing four sources.", 24, 3)
    card(d, 32 + cw + gap, my, cw, 210, "MIGRATION · TRAGEDY", TEAL,
         "224 migrants dead off Mauritania",
         "At least 224 people die after their boat capsizes off the West African coast.", 24, 3)
    card(d, 32 + 2 * (cw + gap), my, cw, 210, "USA · CONGRESS", RED,
         "House backs Epstein files bill",
         "The US House votes to force the release of more Epstein files.", 24, 3)

    # ---- lower row: two cards ----
    ly2 = 742
    card(d, 32, ly2, 486, 150, "USA · WEATHER", NAVY,
         "California braces for flash floods",
         "Life-threatening floods and mudslides as a powerful winter storm hits Southern California.", 24)
    card(d, 538, ly2, 454, 150, "CULTURE · OBITUARY", BROWN,
         "Michael Caine dies at 93",
         "The acclaimed British actor and two-time Oscar winner leaves a celebrated legacy.", 24)

    # ---- ticker ----
    d.rectangle([0, 912, W, H], fill=INK)
    d.text((32, 928), "ALSO TODAY", font=fnt(SANS_B, 18), fill=GOLD)
    ticker = ("Brent crude tops $96  •  Nvidia chief faces Congress over China chips  •  "
              "Trump approves US military aid to Syria  •  PNG rejects Bougainville "
              "independence  •  Sindarov beats Gukesh in world chess  •  Oxford word of "
              "the year: \u201cslopaganda\u201d  •  Haiti opens new hospital")
    tl = wrap_text(d, ticker, fnt(SANS, 18), W - 64)
    put_lines(d, tl, 32, 956, fnt(SANS, 18), (235, 233, 226), 24)

    img.save("entry.png", "PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
