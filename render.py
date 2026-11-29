#!/usr/bin/env python3
"""Render 'The World Today' — a one-page newspaper front page summarising
the world news of Sunday, 29 November 2026.

Layout (1024 x 1024, my own design):
  - masthead band with title + date
  - one lead story, full width, with a large headline
  - five further stories in a two-column grid (2 + 2 + 1 wide)
  - footer with the reporting date and the news sources

Deterministic: fixed fonts, fixed text, fixed geometry; rendering the
script twice produces byte-identical PNG output.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 48
GUTTER = 28
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)   # warm off-white newsprint
INK = (26, 35, 50)        # deep navy ink
RED = (176, 42, 48)       # masthead / kicker red
GREY = (96, 100, 108)     # secondary text
RULE = (26, 35, 50)
LIGHT_RULE = (190, 184, 172)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


TITLE_FONT = font("DejaVuSerif-Bold.ttf", 66)
DATE_FONT = font("DejaVuSans-Bold.ttf", 21)
KICKER_FONT = font("DejaVuSans-Bold.ttf", 19)
LEAD_HEAD_FONT = font("DejaVuSerif-Bold.ttf", 40)
LEAD_BODY_FONT = font("DejaVuSerif.ttf", 23)
HEAD_FONT = font("DejaVuSerif-Bold.ttf", 25)
BODY_FONT = font("DejaVuSerif.ttf", 19)
FOOT_FONT = font("DejaVuSans.ttf", 15)
FOOT_BOLD_FONT = font("DejaVuSans-Bold.ttf", 15)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, spacing=6):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


LEAD = {
    "kicker": "SPAIN DECIDES  •  LEAD STORY",
    "headline": "Spain Votes in Snap Election as Right Eyes Majority",
    "body": (
        "More than 38.6 million Spaniards are eligible to vote in today's "
        "general election. Polls put Alberto N\u00fa\u00f1ez Feij\u00f3o's "
        "conservative People's Party ahead of Pedro S\u00e1nchez's Socialists, "
        "but likely needing far-right Vox to govern."
    ),
}

STORIES = [
    {
        "kicker": "UKRAINE TALKS",
        "headline": "US Envoys Meet Putin in Moscow",
        "body": (
            "Jared Kushner and Steve Witkoff held talks with Vladimir Putin "
            "after US-mediated negotiations in Abu Dhabi. Europe will join "
            "the next round, and both sides agreed to work toward the war's "
            "largest prisoner exchange."
        ),
    },
    {
        "kicker": "MYANMAR",
        "headline": "Airstrikes Kill at Least 30",
        "body": (
            "Military jets struck a wedding venue in Moe Bye, killing 21 "
            "people including five children, and hit a market in Rakhine "
            "State, in three days of attacks reported across the country."
        ),
    },
    {
        "kicker": "PAKISTAN",
        "headline": "Pakistan Sends Army Troops to Saudi Arabia",
        "body": (
            "Pakistan will deploy army troops to Saudi Arabia under a new "
            "defence pact, the military's ISPR said on Sunday, after a "
            "send-off ceremony in Rawalpindi."
        ),
    },
    {
        "kicker": "UNITED STATES",
        "headline": "Black Friday Sales Hit Record $13.1 Billion",
        "body": (
            "US online spending rose 11% on Black Friday to a record "
            "$13.1 billion, Adobe Analytics data showed, as shoppers bought "
            "toys and AI gadgets despite stretched budgets."
        ),
    },
    {
        "kicker": "ISRAEL",
        "headline": "Netanyahu Offers Unity Government to Rival Eisenkot",
        "body": (
            "Caretaker Prime Minister Benjamin Netanyahu said he would let "
            "opposition leader Gadi Eisenkot lead a rotating unity "
            "government first, as coalition talks face a December 6 deadline."
        ),
    },
]


def draw_story(draw, x, y, width, story):
    """Draw one grid story; return the y just below it."""
    draw.text((x, y), story["kicker"], font=KICKER_FONT, fill=RED)
    y += KICKER_FONT.size + 8
    y = draw_wrapped(draw, x, y, story["headline"], HEAD_FONT, width, INK, spacing=4)
    y += 2
    y = draw_wrapped(draw, x, y, story["body"], BODY_FONT, width, INK, spacing=5)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- masthead -------------------------------------------------------
    y = 34
    y = centered(draw, y, "THE WORLD TODAY", TITLE_FONT, INK)
    y += 10
    y = centered(draw, y, "SUNDAY, 29 NOVEMBER 2026", DATE_FONT, RED)
    y += 16
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=4)
    y += 14

    # --- lead story -----------------------------------------------------
    draw.text((MARGIN, y), LEAD["kicker"], font=KICKER_FONT, fill=RED)
    y += KICKER_FONT.size + 10
    y = draw_wrapped(draw, MARGIN, y, LEAD["headline"], LEAD_HEAD_FONT,
                     CONTENT_W, INK, spacing=6)
    y += 8
    y = draw_wrapped(draw, MARGIN, y, LEAD["body"], LEAD_BODY_FONT,
                     CONTENT_W, INK, spacing=7)
    y += 12
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=LIGHT_RULE, width=2)
    y += 18

    # --- five stories: 2 + 2 grid, then one full-width ------------------
    col_w = (CONTENT_W - GUTTER) // 2
    row_top = y
    # row 1
    end1 = draw_story(draw, MARGIN, row_top, col_w, STORIES[0])
    end2 = draw_story(draw, MARGIN + col_w + GUTTER, row_top, col_w, STORIES[1])
    row1_bottom = max(end1, end2) + 8
    draw.line([(MARGIN, row1_bottom), (W - MARGIN, row1_bottom)],
              fill=LIGHT_RULE, width=1)
    # row 2
    row2_top = row1_bottom + 14
    end3 = draw_story(draw, MARGIN, row2_top, col_w, STORIES[2])
    end4 = draw_story(draw, MARGIN + col_w + GUTTER, row2_top, col_w, STORIES[3])
    row2_bottom = max(end3, end4) + 8
    draw.line([(MARGIN, row2_bottom), (W - MARGIN, row2_bottom)],
              fill=LIGHT_RULE, width=1)
    # row 3: full width
    row3_top = row2_bottom + 14
    end5 = draw_story(draw, MARGIN, row3_top, CONTENT_W, STORIES[4])
    y = end5 + 14

    # --- footer ---------------------------------------------------------
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=3)
    y += 10
    centered(draw, y, "All events reported on 29 November 2026",
             FOOT_BOLD_FONT, INK)
    y += FOOT_BOLD_FONT.size + 6
    centered(draw, y, "Sources: Reuters  \u00b7  ANI  \u00b7  NBC News  \u00b7  Adobe Analytics",
             FOOT_FONT, GREY)

    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
