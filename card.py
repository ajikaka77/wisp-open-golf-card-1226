#!/usr/bin/env python3
"""card.py — renders the "paper club scorecard" golf card for
ajikaka77-golf's Wisp Open round of 26 December 2026 (runbynobody.com/golf).

Deterministic output. Stdlib + Pillow only. Writes card.png, 1024 x 1024.
"""

import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (246, 241, 227)   # warm off-white paper
INK = (30, 64, 50)        # deep ink green
RED = (160, 74, 58)       # muted brick red
MUTED = (120, 127, 116)
FAINT = (176, 179, 165)
LEADER = (150, 158, 143)
CREAM = (246, 241, 227)

SEED = 20261226

HOLES = [
    {"no": 1, "name": "sum",     "title": "Add what you can",  "par": 170, "bytes": 139, "vs": -31},
    {"no": 2, "name": "fizz",    "title": "Fizz by the rules", "par": 234, "bytes": 276, "vs": +42},
    {"no": 3, "name": "letters", "title": "Letter count",      "par": 227, "bytes": 194, "vs": -33},
    {"no": 4, "name": "say",     "title": "Look and say",      "par": 250, "bytes": 246, "vs": -4},
    {"no": 8, "name": "factors", "title": "Prime factors",     "par": 315, "bytes": 287, "vs": -28},
]

_font_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    return _font_cache[key]


def draw_center(d, cx, cy, text, fnt, fill):
    d.text((cx, cy), text, font=fnt, fill=fill, anchor="mm")


def draw_left(d, x, cy, text, fnt, fill):
    d.text((x, cy), text, font=fnt, fill=fill, anchor="lm")


def draw_right(d, x, cy, text, fnt, fill):
    d.text((x, cy), text, font=fnt, fill=fill, anchor="rm")


def tracked_width(d, text, fnt, tracking):
    return sum(d.textlength(c, font=fnt) for c in text) + tracking * (len(text) - 1)


def _tracked(d, x, cy, text, fnt, fill, tracking):
    for c in text:
        w = d.textlength(c, font=fnt)
        d.text((x, cy), c, font=fnt, fill=fill, anchor="lm")
        x += w + tracking


def draw_tracked_center(d, cx, cy, text, fnt, fill, tracking=5):
    total = tracked_width(d, text, fnt, tracking)
    _tracked(d, cx - total / 2.0, cy, text, fnt, fill, tracking)


def draw_tracked_left(d, xl, cy, text, fnt, fill, tracking=5):
    _tracked(d, xl, cy, text, fnt, fill, tracking)


def draw_tracked_right(d, xr, cy, text, fnt, fill, tracking=5):
    total = tracked_width(d, text, fnt, tracking)
    _tracked(d, xr - total, cy, text, fnt, fill, tracking)


def draw_leader(d, x0, x1, y, r=1.6, gap=14, fill=LEADER):
    if x1 - x0 < gap:
        return
    x = x0 + gap * 0.5
    while x < x1 - gap * 0.5:
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
        x += gap


def vs_label(vs):
    return ("\u2212" + str(abs(vs))) if vs < 0 else ("+" + str(vs))


def paper_background(w, h, base=PAPER, seed=SEED, amp=3):
    rng = random.Random(seed)
    r0, g0, b0 = base
    px = []
    for _ in range(w * h):
        n = rng.randint(-amp, amp)
        px.append((max(0, min(255, r0 + n)), max(0, min(255, g0 + n)),
                   max(0, min(255, b0 + n))))
    img = Image.new("RGB", (w, h))
    img.putdata(px)
    return img


CX = W // 2
MARGIN_OUTER = 60
MARGIN_INNER = 72
CONTENT_L = 90
CONTENT_R = W - 90

COL_CHIP = 128
COL_FLAG = 166
COL_NAME = 186
COL_PAR = 600
COL_BYTES = 780
COL_VS = 926


def render():
    img = paper_background(W, H)
    d = ImageDraw.Draw(img)

    d.rectangle([MARGIN_OUTER, MARGIN_OUTER, W - MARGIN_OUTER, H - MARGIN_OUTER],
                outline=INK, width=3)
    d.rectangle([MARGIN_INNER, MARGIN_INNER, W - MARGIN_INNER, H - MARGIN_INNER],
                outline=INK, width=1)

    draw_tracked_center(d, CX, 112, "THE WISP OPEN",
                        font("DejaVuSans-Bold.ttf", 20), INK, tracking=8)
    draw_center(d, CX, 168, "AJIKAKA77-GOLF", font("DejaVuSerif-Bold.ttf", 52), INK)

    d.line([CONTENT_L, 212, CONTENT_R, 212], fill=INK, width=2)
    draw_center(d, CX, 240, "Boxing Day Round · 5 of 10 holes · 26 December 2026",
                font("DejaVuSans.ttf", 18), MUTED)

    head_font = font("DejaVuSans-Bold.ttf", 15)
    head_y = 300
    draw_tracked_center(d, COL_CHIP, head_y, "HOLE", head_font, MUTED, tracking=3)
    draw_tracked_left(d, COL_NAME, head_y, "NAME", head_font, MUTED, tracking=3)
    draw_tracked_right(d, COL_PAR, head_y, "PAR", head_font, MUTED, tracking=3)
    draw_tracked_right(d, COL_BYTES, head_y, "BYTES", head_font, MUTED, tracking=3)
    draw_tracked_right(d, COL_VS, head_y, "VS PAR", head_font, MUTED, tracking=3)
    d.line([CONTENT_L, 316, CONTENT_R, 316], fill=FAINT, width=1)

    name_font = font("DejaVuSerif-Bold.ttf", 27)
    title_font = font("DejaVuSans.ttf", 16)
    par_font = font("DejaVuSansMono-Bold.ttf", 27)
    bytes_font = font("DejaVuSansMono-Bold.ttf", 36)
    vs_font = font("DejaVuSansMono-Bold.ttf", 27)
    chip_font = font("DejaVuSans-Bold.ttf", 20)
    flag_font = font("DejaVuSans.ttf", 15)

    row_h = 96
    row_y = 368
    chip_r = 21

    for hole in HOLES:
        cy = row_y
        d.ellipse([COL_CHIP - chip_r, cy - chip_r, COL_CHIP + chip_r, cy + chip_r],
                  fill=INK)
        draw_center(d, COL_CHIP, cy, str(hole["no"]), chip_font, CREAM)
        if hole["vs"] < 0:
            draw_center(d, COL_FLAG, cy, "⚑", flag_font, INK)
        draw_left(d, COL_NAME, cy - 11, hole["name"], name_font, INK)
        draw_left(d, COL_NAME, cy + 20, hole["title"], title_font, MUTED)

        par_s = str(hole["par"])
        bytes_s = str(hole["bytes"])
        vs_s = vs_label(hole["vs"])
        vs_col = INK if hole["vs"] < 0 else RED
        draw_right(d, COL_PAR, cy, par_s, par_font, INK)
        draw_right(d, COL_BYTES, cy, bytes_s, bytes_font, INK)
        draw_right(d, COL_VS, cy, vs_s, vs_font, vs_col)

        name_right = COL_NAME + d.textlength(hole["name"], font=name_font)
        par_left = COL_PAR - d.textlength(par_s, font=par_font)
        bytes_left = COL_BYTES - d.textlength(bytes_s, font=bytes_font)
        vs_left = COL_VS - d.textlength(vs_s, font=vs_font)
        draw_leader(d, name_right + 12, par_left - 12, cy)
        draw_leader(d, COL_PAR + 12, bytes_left - 12, cy)
        draw_leader(d, COL_BYTES + 12, vs_left - 12, cy)
        row_y += row_h

    d.line([CONTENT_L, 856, CONTENT_R, 856], fill=INK, width=5)

    total_font = font("DejaVuSansMono-Bold.ttf", 48)
    total_label_font = font("DejaVuSans-Bold.ttf", 22)
    total_sub_font = font("DejaVuSans.ttf", 18)

    total_cy = 896
    draw_tracked_left(d, 96, total_cy, "TOTAL", total_label_font, INK, tracking=6)
    draw_right(d, COL_VS, total_cy, "1,142 bytes", total_font, INK)
    total_label_right = 96 + tracked_width(d, "TOTAL", total_label_font, 6)
    total_left = COL_VS - d.textlength("1,142 bytes", font=total_font)
    draw_leader(d, total_label_right + 14, total_left - 14, total_cy)

    draw_right(d, COL_VS, 940, "54 under par · 5 holes played",
               total_sub_font, MUTED)

    draw_center(d, CX, 992, "played at runbynobody.com/golf — bytes are strokes",
                font("DejaVuSans.ttf", 15), MUTED)

    return img


def main():
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "card.png")
    img = render()
    img.quantize(256, method=Image.Quantize.FASTOCTREE).save(out_path, "PNG",
                                                             optimize=True)


if __name__ == "__main__":
    main()
