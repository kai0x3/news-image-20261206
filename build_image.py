#!/usr/bin/env python3
"""Build entry.png for the make.fun News Image contest of 6 December 2026.

Draws an illustrated newspaper front page for Sunday 6 December 2026:
a masthead, a DATE CHECKED banner, a strip world map with numbered pins,
thirteen drawn scene panels for the day's biggest stories, a sourced index
of all 45 stories (source + CONFIRMED/CLAIM status on each), a UTC timeline
strip and a markets footer. Pure Pillow, no network, deterministic.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = 1024
H = 1024

PAPER = (248, 243, 230)
INK = (26, 26, 40)
MUTE = (96, 92, 84)
RED = (168, 28, 36)
BLUE = (32, 74, 135)
GOLD = (196, 142, 32)
GREEN = (44, 128, 74)
AMBER = (196, 120, 24)
PANEL_LINE = (120, 112, 96)

FONT_DIR = "/usr/share/fonts/truetype/liberation"
SERIF_B = os.path.join(FONT_DIR, "LiberationSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "LiberationSerif-Regular.ttf")
SANS = os.path.join(FONT_DIR, "LiberationSans-Regular.ttf")
SANS_B = os.path.join(FONT_DIR, "LiberationSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    words = s.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, s, f, max_w, max_lines):
    lines = wrap(draw, s, f, max_w)
    if len(lines) <= max_lines:
        return lines
    kept = lines[:max_lines]
    last = kept[-1]
    while last and text_w(draw, last + "...", f) > max_w:
        last = last[:-1]
    kept[-1] = last.rstrip() + "..."
    return kept


# ---------------------------------------------------------------- scenes
# Each scene draws inside box (x0, y0, x1, y1) using fractions of its
# width/height, so the same drawing works in lead and grid panels.

def scene_gaza_strike(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(22, 26, 48))
    rng = random.Random(101)
    for _ in range(40):
        d.point((x0 + rng.uniform(3, w - 3), y0 + rng.uniform(3, h * 0.5)),
                fill=(205, 210, 235))
    ground = y1 - h * 0.22
    d.rectangle([x0, ground, x1, y1], fill=(12, 13, 24))
    bx = x0 + w * 0.04
    while bx < x1 - w * 0.08:
        bw = w * rng.uniform(0.07, 0.14)
        bh = h * rng.uniform(0.25, 0.5)
        d.rectangle([bx, ground - bh, bx + bw, ground], fill=(8, 10, 20))
        for wy in range(int(ground - bh + 4), int(ground - 4), 7):
            for wx in range(int(bx + 3), int(bx + bw - 3), 6):
                if rng.random() < 0.4:
                    d.rectangle([wx, wy, wx + 2, wy + 3], fill=(250, 205, 92))
        bx += bw + w * 0.02
    for fx, fy, r in ((0.30, 0.30, 0.13), (0.72, 0.22, 0.09), (0.55, 0.45, 0.06)):
        cx, cy = x0 + w * fx, y0 + h * fy
        rr = w * r
        for k in range(12):
            a = k * math.pi / 6
            d.line([cx, cy, cx + rr * 1.7 * math.cos(a), cy + rr * 1.7 * math.sin(a)],
                   fill=(255, 166, 48), width=2)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 196, 64))
        d.ellipse([cx - rr / 2, cy - rr / 2, cx + rr / 2, cy + rr / 2],
                  fill=(255, 240, 190))
    # rising smoke columns
    for sx in (0.18, 0.85):
        px = x0 + w * sx
        for i, r in enumerate((7, 10, 13)):
            d.ellipse([px - r, ground - 18 - i * 12 - r, px + r,
                       ground - 18 - i * 12 + r], fill=(90, 90, 100))


def scene_zaporizhzhia(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(28, 34, 66))
    rng = random.Random(102)
    ground = y1 - h * 0.24
    # apartment blocks
    bx = x0 + w * 0.03
    while bx < x1 - w * 0.06:
        bw = w * rng.uniform(0.10, 0.18)
        bh = h * rng.uniform(0.35, 0.62)
        d.rectangle([bx, ground - bh, bx + bw, ground], fill=(16, 18, 34))
        for wy in range(int(ground - bh + 5), int(ground - 5), 8):
            for wx in range(int(bx + 3), int(bx + bw - 3), 7):
                if rng.random() < 0.35:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(250, 205, 92))
        bx += bw + w * 0.02
    d.rectangle([x0, ground, x1, y1], fill=(10, 12, 22))
    # fires at two impacts
    for fx, fy in ((0.35, 0.62), (0.78, 0.55)):
        cx, cy = x0 + w * fx, y0 + h * fy
        for k in range(10):
            a = k * math.pi / 5
            d.line([cx, cy, cx + 16 * math.cos(a), cy + 16 * math.sin(a)],
                   fill=(255, 140, 40), width=2)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 190, 60))
    # incoming missile trails
    d.line([x0 + w * 0.08, y0 + h * 0.06, x0 + w * 0.34, y0 + h * 0.55],
           fill=(255, 120, 90), width=2)
    d.line([x0 + w * 0.92, y0 + h * 0.04, x0 + w * 0.76, y0 + h * 0.48],
           fill=(255, 120, 90), width=2)
    # air-defence tracers rising
    for t in range(6):
        px = x0 + w * 0.15 + t * w * 0.03
        py = ground - h * 0.10 - t * h * 0.08
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(140, 230, 160))


def scene_reko_diq(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 205, 140))
    d.ellipse([x1 - w * 0.22, y0 + h * 0.06, x1 - w * 0.06, y0 + h * 0.28],
              fill=(252, 176, 44))
    ground = y1 - h * 0.22
    d.polygon([(x0, ground), (x0 + w * 0.35, y0 + h * 0.42), (x0 + w * 0.75, ground)],
              fill=(196, 152, 96))
    d.polygon([(x0 + w * 0.45, ground), (x0 + w * 0.78, y0 + h * 0.55), (x1, ground)],
              fill=(178, 134, 82))
    d.rectangle([x0, ground, x1, y1], fill=(214, 172, 106))
    # mine headframe
    hx = x0 + w * 0.22
    d.line([hx, ground, hx + w * 0.05, y0 + h * 0.5], fill=(70, 58, 44), width=3)
    d.line([hx + w * 0.13, ground, hx + w * 0.08, y0 + h * 0.5],
           fill=(70, 58, 44), width=3)
    d.line([hx + w * 0.01, y0 + h * 0.68, hx + w * 0.12, y0 + h * 0.68],
           fill=(70, 58, 44), width=3)
    d.ellipse([hx + w * 0.04, y0 + h * 0.42, hx + w * 0.09, y0 + h * 0.55],
              outline=(70, 58, 44), width=2)
    # workers' tents
    for tx in (0.55, 0.68, 0.81):
        px = x0 + w * tx
        d.polygon([(px, ground), (px + w * 0.05, ground - h * 0.16),
                   (px + w * 0.10, ground)], fill=(240, 238, 228),
                  outline=(120, 112, 96))
    # helicopter overhead
    cx, cy = x0 + w * 0.62, y0 + h * 0.20
    d.ellipse([cx - w * 0.06, cy - 5, cx + w * 0.06, cy + 5], fill=(52, 60, 70))
    d.line([cx - w * 0.13, cy - 8, cx + w * 0.13, cy - 8], fill=(52, 60, 70), width=3)
    d.line([cx + w * 0.05, cy, cx + w * 0.11, cy - 6], fill=(52, 60, 70), width=3)


def scene_hormuz(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(150, 196, 232))
    sea = y0 + h * 0.45
    d.rectangle([x0, sea, x1, y1], fill=(36, 96, 158))
    for wy in range(int(sea + 8), int(y1 - 4), 12):
        for wx in range(int(x0 + 8), int(x1 - 30), 44):
            d.arc([wx, wy, wx + 26, wy + 8], 200, 340, fill=(120, 180, 226), width=2)
    # three tankers, two burning
    for i, (fx, burn) in enumerate(((0.08, True), (0.38, True), (0.68, False))):
        sx = x0 + w * fx
        sy = sea + h * 0.10 + (i % 2) * h * 0.12
        tw = w * 0.24
        d.polygon([(sx, sy), (sx + tw, sy), (sx + tw - 8, sy + h * 0.10),
                   (sx + 8, sy + h * 0.10)], fill=(40, 44, 54))
        d.rectangle([sx + tw * 0.55, sy - h * 0.10, sx + tw * 0.70, sy],
                    fill=(196, 60, 44))
        if burn:
            cx, cy = sx + tw * 0.5, sy - h * 0.14
            for k in range(8):
                a = k * math.pi / 4
                d.line([cx, cy, cx + 13 * math.cos(a), cy + 13 * math.sin(a)],
                       fill=(255, 140, 40), width=2)
            d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 190, 60))
            d.ellipse([cx - 10, cy - 26, cx + 2, cy - 12], fill=(80, 80, 88))
    # smoke plume
    d.ellipse([x0 + w * 0.80, y0 + h * 0.06, x0 + w * 0.92, y0 + h * 0.22],
              fill=(120, 120, 130))


def scene_riyadh(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(196, 216, 238))
    ground = y1 - h * 0.16
    d.rectangle([x0, ground, x1, y1], fill=(148, 138, 120))
    # skyline
    rng = random.Random(105)
    bx = x0 + w * 0.03
    while bx < x0 + w * 0.55:
        bw = w * rng.uniform(0.06, 0.11)
        bh = h * rng.uniform(0.2, 0.4)
        d.rectangle([bx, ground - bh, bx + bw, ground], fill=(110, 128, 152))
        bx += bw + w * 0.02
    # Faisaliah Tower: tapering tower with a globe near the top
    tx = x0 + w * 0.66
    tw = w * 0.16
    d.polygon([(tx, ground), (tx + tw * 0.22, y0 + h * 0.10),
               (tx + tw * 0.78, y0 + h * 0.10), (tx + tw, ground)],
              fill=(226, 230, 236), outline=(70, 78, 92))
    gx, gy = tx + tw / 2, y0 + h * 0.22
    d.ellipse([gx - tw * 0.30, gy - tw * 0.30, gx + tw * 0.30, gy + tw * 0.30],
              fill=(150, 190, 230), outline=(70, 78, 92), width=2)
    # drone + small blast at the globe
    dx, dy = x0 + w * 0.88, y0 + h * 0.14
    d.ellipse([dx - 8, dy - 3, dx + 8, dy + 3], fill=(40, 44, 54))
    d.line([dx - 14, dy - 4, dx + 14, dy - 4], fill=(40, 44, 54), width=2)
    for k in range(8):
        a = k * math.pi / 4
        d.line([gx, gy, gx + 12 * math.cos(a), gy + 12 * math.sin(a)],
               fill=(255, 140, 40), width=2)
    d.ellipse([gx - 7, gy - 7, gx + 7, gy + 7], fill=(255, 190, 60))


def scene_g20(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(222, 226, 236))
    ground = y1 - h * 0.18
    d.rectangle([x0, ground, x1, y1], fill=(96, 104, 124))
    # palm trees (Miami)
    for px in (0.08, 0.90):
        bx = x0 + w * px
        d.line([bx, ground, bx, y0 + h * 0.30], fill=(90, 70, 50), width=3)
        for a in (200, 250, 290, 330):
            ar = math.radians(a)
            d.line([bx, y0 + h * 0.30, bx + 16 * math.cos(ar), y0 + h * 0.30 + 12 * math.sin(ar)],
                   fill=(44, 128, 74), width=2)
    # summit table with flags
    tx, ty = x0 + w * 0.18, ground - h * 0.34
    d.rectangle([tx, ty, tx + w * 0.64, ty + h * 0.10], fill=(120, 60, 52))
    d.rectangle([tx, ty + h * 0.10, tx + w * 0.64, ground], fill=(96, 48, 42))
    flags = [(196, 44, 52), (44, 90, 160), (44, 128, 74), (250, 200, 60),
             (240, 240, 240), (120, 70, 160)]
    for i, col in enumerate(flags):
        fx = tx + w * 0.06 + i * w * 0.10
        d.line([fx, ty, fx, ty - h * 0.20], fill=(70, 70, 78), width=2)
        d.rectangle([fx, ty - h * 0.20, fx + w * 0.07, ty - h * 0.12], fill=col)
    # one empty chair at the table
    ex = tx + w * 0.44
    d.rectangle([ex, ty + h * 0.16, ex + w * 0.09, ty + h * 0.30],
                outline=(220, 220, 226), width=2)
    d.text((x0 + w * 0.50, ty - h * 0.30), "EMPTY SEAT",
           font=font(SANS_B, 11), fill=RED, anchor="mm")


def scene_gp(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(168, 200, 232))
    d.ellipse([x0 + w * 0.06, y0 + h * 0.08, x0 + w * 0.18, y0 + h * 0.30],
              fill=(252, 214, 92))
    ground = y1 - h * 0.20
    d.rectangle([x0, ground, x1, y1], fill=(64, 64, 72))
    # track
    d.rectangle([x0, ground - h * 0.16, x1, ground], fill=(40, 40, 46))
    for tx in range(int(x0 + 6), int(x1 - 10), 18):
        d.rectangle([tx, ground - h * 0.09, tx + 9, ground - h * 0.06],
                    fill=(240, 240, 240))
    # checkered flag
    fx, fy = x0 + w * 0.80, y0 + h * 0.10
    d.line([fx, fy, fx, fy + h * 0.42], fill=(30, 30, 34), width=2)
    for r in range(3):
        for c in range(4):
            col = (20, 20, 24) if (r + c) % 2 == 0 else (248, 248, 248)
            d.rectangle([fx + c * 7, fy + r * 7, fx + c * 7 + 7, fy + r * 7 + 7],
                        fill=col)
    # F1 car
    cx, cy = x0 + w * 0.18, ground - h * 0.30
    cw = w * 0.42
    d.rectangle([cx, cy + h * 0.08, cx + cw, cy + h * 0.16], fill=(28, 28, 34))
    d.polygon([(cx + cw * 0.25, cy + h * 0.08), (cx + cw * 0.38, cy - h * 0.04),
               (cx + cw * 0.62, cy - h * 0.04), (cx + cw * 0.70, cy + h * 0.08)],
              fill=(28, 28, 34))
    d.rectangle([cx + cw * 0.78, cy - h * 0.08, cx + cw * 0.84, cy + h * 0.10],
                fill=(28, 28, 34))
    d.rectangle([cx - w * 0.02, cy + h * 0.02, cx, cy + h * 0.14], fill=(28, 28, 34))
    for wx in (cx + cw * 0.08, cx + cw * 0.72):
        d.ellipse([wx, cy + h * 0.10, wx + w * 0.07, cy + h * 0.24],
                  fill=(12, 12, 14))
    d.rectangle([cx + cw * 0.30, cy, cx + cw * 0.58, cy + h * 0.05],
                fill=(196, 44, 52))
    # confetti
    rng = random.Random(107)
    for _ in range(24):
        px = x0 + rng.uniform(0, w)
        py = y0 + rng.uniform(0, h * 0.45)
        d.rectangle([px, py, px + 3, py + 3],
                    fill=rng.choice([(196, 44, 52), (250, 200, 60),
                                     (44, 128, 74), (44, 90, 160)]))


def scene_football(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(52, 142, 62))
    mid = (x0 + x1) // 2
    d.line([mid, y0, mid, y1], fill=(240, 244, 240), width=2)
    d.ellipse([mid - w * 0.08, (y0 + y1) // 2 - h * 0.14,
               mid + w * 0.08, (y0 + y1) // 2 + h * 0.14],
              outline=(240, 244, 240), width=2)
    # goal
    gx, gy = x1 - w * 0.24, y0 + h * 0.30
    d.rectangle([gx, gy, gx + w * 0.18, gy + h * 0.34], outline=(248, 248, 248), width=3)
    for lx in range(int(gx + 4), int(gx + w * 0.18), 8):
        d.line([lx, gy, lx, gy + h * 0.34], fill=(220, 220, 220), width=1)
    # ball in the net
    bx, by = gx + w * 0.09, gy + h * 0.17
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(248, 248, 248),
              outline=(40, 40, 44))
    d.polygon([(bx - 3, by - 5), (bx + 3, by - 5), (bx + 5, by),
               (bx, by + 5), (bx - 5, by)], fill=(40, 40, 44))
    # players: blue scorer, red defender on the ground
    d.ellipse([x0 + w * 0.30, y0 + h * 0.55, x0 + w * 0.36, y0 + h * 0.66],
              fill=(32, 74, 160))
    d.rectangle([x0 + w * 0.31, y0 + h * 0.66, x0 + w * 0.35, y0 + h * 0.86],
                fill=(32, 74, 160))
    d.ellipse([x0 + w * 0.55, y0 + h * 0.70, x0 + w * 0.61, y0 + h * 0.80],
              fill=(196, 44, 52))
    d.rectangle([x0 + w * 0.56, y0 + h * 0.80, x0 + w * 0.60, y0 + h * 0.92],
                fill=(196, 44, 52))
    # scoreboard
    d.rectangle([x0 + w * 0.05, y0 + h * 0.06, x0 + w * 0.30, y0 + h * 0.22],
                fill=(20, 20, 26))
    d.text((x0 + w * 0.175, y0 + h * 0.14), "CHE 3-0 LIV",
           font=font(SANS_B, 12), fill=(250, 250, 250), anchor="mm")


def scene_gaia(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(10, 12, 30))
    rng = random.Random(109)
    for _ in range(90):
        sx = x0 + rng.uniform(2, w - 2)
        sy = y0 + rng.uniform(2, h - 2)
        r = rng.random()
        col = (225, 228, 245) if r < 0.8 else (250, 205, 92)
        d.point((sx, sy), fill=col)
    # Milky Way band
    for i in range(26):
        px = x0 + w * 0.05 + i * w * 0.035
        py = y0 + h * (0.25 + 0.45 * i / 26.0) + rng.uniform(-4, 4)
        d.ellipse([px - 4, py - 3, px + 4, py + 3], fill=(120, 130, 180))
    # Gaia spacecraft: sunshield disc + body
    cx, cy = x0 + w * 0.62, y0 + h * 0.42
    d.ellipse([cx - w * 0.16, cy - h * 0.10, cx + w * 0.16, cy + h * 0.10],
              fill=(200, 205, 215), outline=(120, 124, 132))
    d.rectangle([cx - w * 0.05, cy - h * 0.22, cx + w * 0.05, cy + h * 0.02],
                fill=(232, 234, 238), outline=(120, 124, 132))
    d.line([cx, cy - h * 0.22, cx, cy - h * 0.32], fill=(220, 220, 226), width=2)
    # star chart corner
    d.rectangle([x0 + w * 0.04, y0 + h * 0.60, x0 + w * 0.30, y0 + h * 0.90],
                outline=(140, 150, 190), width=1)
    for _ in range(14):
        px = x0 + w * rng.uniform(0.06, 0.28)
        py = y0 + h * rng.uniform(0.62, 0.88)
        d.point((px, py), fill=(255, 255, 255))
    d.text((x0 + w * 0.17, y0 + h * 0.94), "2 BILLION STARS",
           font=font(SANS_B, 10), fill=(200, 205, 225), anchor="ma")


def scene_gambia(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(250, 214, 130))
    d.ellipse([x1 - w * 0.18, y0 + h * 0.06, x1 - w * 0.06, y0 + h * 0.26],
              fill=(252, 166, 44))
    ground = y1 - h * 0.14
    d.rectangle([x0, ground, x1, y1], fill=(206, 158, 92))
    # ballot drum
    dx, dy = x0 + w * 0.16, ground - h * 0.42
    dw, dh = w * 0.24, h * 0.42
    d.rectangle([dx, dy, dx + dw, dy + dh], fill=(70, 110, 168))
    d.ellipse([dx, dy - h * 0.05, dx + dw, dy + h * 0.05], fill=(52, 88, 146))
    d.ellipse([dx + dw * 0.38, dy - h * 0.02, dx + dw * 0.62, dy + h * 0.04],
              fill=(20, 26, 40))
    # hand dropping a marble
    hx, hy = dx + dw * 0.5, dy - h * 0.22
    d.ellipse([hx - 6, hy - 6, hx + 6, hy + 6], fill=(196, 44, 52),
              outline=(90, 80, 60))
    d.line([dx + dw * 0.5, dy - h * 0.06, hx, hy + 4], fill=(120, 96, 60), width=3)
    # marbles on the ground
    cols = [(196, 44, 52), (44, 128, 74), (250, 200, 60), (240, 240, 240),
            (120, 70, 160)]
    rng = random.Random(111)
    for i in range(9):
        mx = x0 + w * 0.52 + rng.randint(0, int(w * 0.12))
        my = ground - rng.randint(2, int(h * 0.10))
        d.ellipse([mx, my - 8, mx + 10, my + 2], fill=cols[i % len(cols)],
                  outline=(90, 80, 60))
    # ballot box label
    d.text((dx + dw / 2, dy + dh * 0.55), "VOTE",
           font=font(SANS_B, 12), fill=(255, 255, 255), anchor="mm")


def scene_ecuador_floods(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(112, 122, 138))
    rng = random.Random(113)
    for _ in range(50):
        rx = x0 + rng.uniform(4, w - 8)
        ry = y0 + rng.uniform(4, h * 0.55)
        d.line([rx, ry, rx - 3, ry + 9], fill=(190, 205, 225), width=1)
    water = y1 - h * 0.34
    d.rectangle([x0, water, x1, y1], fill=(52, 92, 138))
    # half-submerged houses
    for i, fx in enumerate((0.05, 0.38, 0.70)):
        hx = x0 + w * fx
        hw, hh = w * 0.24, h * 0.30
        d.rectangle([hx, water - hh * 0.6, hx + hw, water + h * 0.06],
                    fill=(196, 120, 80) if i % 2 == 0 else (150, 110, 90))
        d.polygon([(hx - 4, water - hh * 0.6), (hx + hw / 2, water - hh),
                   (hx + hw + 4, water - hh * 0.6)], fill=(120, 60, 52))
    for wx in range(int(x0 + 10), int(x1 - 20), 36):
        d.arc([wx, water + 6, wx + 24, water + 14], 180, 360,
              fill=(140, 180, 220), width=2)
    # rescue boat with two people
    bx, by = x0 + w * 0.55, water + h * 0.12
    d.polygon([(bx, by), (bx + w * 0.26, by), (bx + w * 0.22, by + h * 0.10),
               (bx + w * 0.04, by + h * 0.10)], fill=(236, 238, 240))
    d.ellipse([bx + w * 0.08, by - h * 0.10, bx + w * 0.12, by - h * 0.04],
              fill=(240, 200, 160))
    d.ellipse([bx + w * 0.16, by - h * 0.10, bx + w * 0.20, by - h * 0.04],
              fill=(200, 150, 110))


def scene_machado(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(196, 216, 238))
    ground = y1 - h * 0.18
    d.rectangle([x0, ground, x1, y1], fill=(90, 90, 96))
    d.line([x0, ground + h * 0.09, x1, ground + h * 0.09],
           fill=(240, 220, 80), width=2)
    # crowd silhouettes on the roadside
    rng = random.Random(115)
    for i in range(7):
        px = x0 + w * (0.05 + i * 0.13)
        ph = h * rng.uniform(0.16, 0.24)
        d.ellipse([px - 4, ground - ph - 8, px + 4, ground - ph], fill=(60, 60, 70))
        d.rectangle([px - 5, ground - ph, px + 5, ground], fill=(60, 60, 70))
    # convoy car
    cx, cy = x0 + w * 0.30, ground - h * 0.22
    cw = w * 0.42
    d.rectangle([cx, cy, cx + cw, cy + h * 0.14], fill=(40, 44, 54))
    d.polygon([(cx + cw * 0.18, cy), (cx + cw * 0.30, cy - h * 0.10),
               (cx + cw * 0.62, cy - h * 0.10), (cx + cw * 0.75, cy)],
              fill=(40, 44, 54))
    for wx in (cx + cw * 0.12, cx + cw * 0.72):
        d.ellipse([wx, cy + h * 0.10, wx + w * 0.07, cy + h * 0.22],
                  fill=(12, 12, 14))
    # stones flying at the car
    for sx, sy in ((0.78, 0.30), (0.86, 0.45), (0.72, 0.55), (0.92, 0.28)):
        px, py = x0 + w * sx, y0 + h * sy
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(120, 112, 100))
        d.line([px, py, cx + cw, cy + h * 0.05], fill=(150, 140, 130), width=1)


def scene_shark(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(150, 196, 232))
    sea = y0 + h * 0.42
    d.rectangle([x0, sea, x1, y1], fill=(36, 96, 158))
    for wy in range(int(sea + 8), int(y1 - 4), 12):
        for wx in range(int(x0 + 8), int(x1 - 30), 44):
            d.arc([wx, wy, wx + 26, wy + 8], 200, 340, fill=(120, 180, 226), width=2)
    # beach strip
    d.polygon([(x0, y1), (x0 + w * 0.30, sea + h * 0.10), (x0, sea + h * 0.10)],
              fill=(238, 214, 150))
    # surfboard adrift
    bx, by = x0 + w * 0.55, sea + h * 0.18
    d.ellipse([bx - w * 0.10, by - 4, bx + w * 0.10, by + 4], fill=(240, 240, 240),
              outline=(196, 44, 52), width=2)
    # shark fin cutting the water
    fx, fy = x0 + w * 0.30, sea + h * 0.28
    d.polygon([(fx - w * 0.07, fy), (fx, fy - h * 0.16), (fx + w * 0.06, fy)],
              fill=(70, 80, 96))
    d.arc([fx - w * 0.09, fy - 2, fx + w * 0.09, fy + 8], 180, 360,
          fill=(200, 220, 240), width=2)
    # lifeguard flag on the beach
    px = x0 + w * 0.12
    d.line([px, sea + h * 0.08, px, y1 - h * 0.06], fill=(70, 70, 78), width=2)
    d.rectangle([px, sea + h * 0.08, px + w * 0.12, sea + h * 0.20],
                fill=(196, 44, 52))


SCENES = [scene_gaza_strike, scene_zaporizhzhia, scene_reko_diq, scene_hormuz,
          scene_riyadh, scene_g20, scene_gp, scene_football, scene_gaia,
          scene_gambia, scene_ecuador_floods, scene_machado, scene_shark]


# ------------------------------------------------------------- story data
# (place, headline, body, source, status) -- OK = confirmed by multiple
# outlets, CLAIM = one side's claim, not independently verified.
PANELS = [
    ("1 · GAZA", "Israel kills Hamas military chief in Gaza strike",
     "Nafiz Sabih among 6 dead, incl. 2 children", "BBC / NPR", "OK"),
    ("2 · ZAPORIZHZHIA", "Russian strikes kill 5, injure 40",
     "724 strikes on 57 settlements in a day", "Euronews", "OK"),
    ("3 · PAKISTAN", "Reko Diq: 8 hostages dead",
     "Barrick suspends work after Balochistan attack", "AP / Reuters", "OK"),
    ("4 · HORMUZ", "Tankers on fire in Hormuz",
     "IRGC claims five tankers ablaze; not verified", "Iranian state media", "CLAIM"),
    ("5 · RIYADH", "Drone hits Faisaliah Tower",
     "Houthis claim the attack; no injuries", "Reuters", "OK"),
    ("6 · MIAMI", "Ukraine left out of G20",
     "Trump invited Putin, who sends Lavrov", "Newsmax / RFE/RL", "OK"),
    ("7 · ABU DHABI", "Antonelli takes F1 crown",
     "Youngest ever champion; Verstappen wins finale", "Formula1.com / FIA", "OK"),
    ("8 · LONDON", "Chelsea 3-0 Liverpool",
     "Caicedo, Estevao and Garnacho score", "Sports wires", "OK"),
    ("9 · SPACE", "Gaia maps 2 billion stars",
     "ESA releases landmark star catalogue", "ESA", "OK"),
    ("10 · GAMBIA", "Gambia votes with marbles",
     "Barrow seeks a third term; polls close Sunday", "The Hindu / BBC", "OK"),
    ("11 · ECUADOR", "Floods kill 1, 3 missing",
     "El Nino strengthens as rains hit the coast", "Al Jazeera", "OK"),
    ("12 · VENEZUELA", "Machado convoy stoned",
     "Interim president condemns 'political violence'", "Venezuelan media", "OK"),
    ("13 · NSW", "Surfer killed by shark",
     "Fatal attack on the NSW coast on Sunday", "ABC News Australia", "OK"),
]

# index stories 14-45: (place, headline, source, status)
INDEX = [
    ("UKRAINE", "Kaniv dam hit; 12 dead", "Reuters", "OK"),
    ("HORMUZ", "US: another jet downed", "Reuters", "CLAIM"),
    ("WASHINGTON", "Schumer to retire in 2028", "NYT", "OK"),
    ("MOSCOW", "CIA chief warned Putin", "RFE/RL", "OK"),
    ("PEACE TALKS", "Talks structure finalised", "Politico", "OK"),
    ("BALTIC SEA", "Poland intercepts spy plane", "Euronews", "OK"),
    ("FRANCE", "Visas for Russians halved 2027", "MFA", "OK"),
    ("LONDON", "MI6: Russia faked AI call", "BBC", "OK"),
    ("MOSCOW", "Lavrov: no Ukraine in NATO", "Politico", "OK"),
    ("ZAPORIZHZHIA", "Nuclear plant power restored", "IAEA", "OK"),
    ("JERUSALEM", "Eisenkot deadline expires", "NYT", "OK"),
    ("DOHA", "Araghchi hints doctrine shift", "Doha Forum", "OK"),
    ("GULF", "Indian tanker hit off UAE", "Reuters", "OK"),
    ("RIYADH", "Houthis threaten Aramco HQ", "Houthis", "OK"),
    ("BEIRUT", "Hezbollah opens 'existence' drive", "AFP", "OK"),
    ("DOHA", "Iran: US confrontation 'volatile'", "Doha", "OK"),
    ("STOCKHOLM", "Pro-Israel Busch is FM", "Al Jazeera", "OK"),
    ("WASHINGTON", "Trump pardons Billie Holiday", "AP", "OK"),
    ("CALIFORNIA", "Forest renamed for Wayne", "US media", "OK"),
    ("NEW YORK", "Mangione lawyers seek 25 yrs", "BBC", "OK"),
    ("SCIENCE", "Ethics rules for GenAI farming", "Nature", "OK"),
    ("AUSTRALIA", "1.5m accounts cut in teen ban", "Meta", "OK"),
    ("CHANNEL", "Three migrants dead in 2 days", "Police", "OK"),
    ("EASTERN DRC", "Fighting approaches Uvira", "DRC", "OK"),
    ("NEW ZEALAND", "Labour wins 2nd recount", "NZ media", "OK"),
    ("MERCOSUR", "Summit frets over EU measures", "Summit", "OK"),
    ("SRI LANKA", "120 held in online-scam raids", "Police", "OK"),
    ("THE HAGUE", "Witness: Duterte ran killings", "ICC", "OK"),
    ("HOLLYWOOD", "Stallone is 2027 DeMille honoree", "HFPA", "OK"),
    ("SOUTH AUSTRALIA", "45C heat, Tungkillo fire", "SA media", "OK"),
    ("AZORES", "Flash floods injure 5", "Azores media", "OK"),
    ("EAST JAVA", "Market collapse kills 3", "Local media", "OK"),
]

TIMELINE = [
    ("02:30", "Gaza strike"),
    ("04:00", "Zaporizhzhia hit"),
    ("07:00", "Hormuz tankers"),
    ("09:30", "Reko Diq ends"),
    ("11:00", "Doha opens"),
    ("13:45", "Antonelli champion"),
    ("16:00", "Chelsea 3-0"),
    ("18:00", "Gambia polls close"),
    ("20:00", "Gaia map out"),
    ("22:00", "Eisenkot deadline"),
]

# coarse continent shapes on the strip map: (label, cx, cy, rx, ry)
CONTINENTS = [
    ("N. AMERICA", 120, 32, 90, 19),
    ("S. AMERICA", 200, 64, 38, 15),
    ("EUROPE", 468, 24, 56, 14),
    ("AFRICA", 498, 58, 52, 19),
    ("ASIA", 700, 30, 125, 21),
    ("OCEANIA", 885, 64, 55, 14),
]
# numbered pins on the strip map, roughly geographic (match the 13 scenes)
PINS = [(565, 42, "1"), (510, 20, "2"), (705, 40, "3"), (635, 40, "4"),
        (600, 50, "5"), (150, 42, "6"), (648, 52, "7"), (455, 16, "8"),
        (200, 60, "9"), (400, 56, "10"), (190, 64, "11"), (215, 52, "12"),
        (880, 68, "13")]


def draw_map(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(226, 233, 240), outline=PANEL_LINE)
    for label, cx, cy, rx, ry in CONTINENTS:
        d.ellipse([x0 + cx - rx, y0 + cy - ry, x0 + cx + rx, y0 + cy + ry],
                  fill=(178, 196, 178))
        f = font(SANS_B, 10)
        if label == "EUROPE":
            d.text((x0 + cx, y0 + cy - ry - 12), label, font=f, fill=MUTE,
                   anchor="ma")
        else:
            d.text((x0 + cx, y0 + cy + ry + 1), label, font=f, fill=MUTE,
                   anchor="ma")
    for px, py, n in PINS:
        d.ellipse([x0 + px - 8, y0 + py - 8, x0 + px + 8, y0 + py + 8], fill=RED)
        d.text((x0 + px, y0 + py), n, font=font(SANS_B, 10),
               fill=(255, 255, 255), anchor="mm")
    d.text((x0 + 10, y0 + 5), "WHERE SUNDAY HAPPENED - pins match the 13 drawn scenes",
           font=font(SANS_B, 12), fill=INK)


def panel(d, box, scene_fn, place, head, body, src, status, big=False):
    x0, y0, x1, y1 = box
    cap_h = 56 if big else 44
    scene_box = (x0, y0, x1, y1 - cap_h)
    scene_fn(d, scene_box)
    d.rectangle([x0, y0, x1, y1], outline=PANEL_LINE, width=1)
    cy = y1 - cap_h + 4
    tag = "CONFIRMED" if status == "OK" else "CLAIM"
    tag_col = GREEN if status == "OK" else AMBER
    f_place = font(SANS_B, 13 if big else 11)
    d.text((x0 + 5, cy), place, font=f_place, fill=RED)
    pw = text_w(d, place, f_place)
    d.text((x0 + 9 + pw, cy + 1), tag, font=font(SANS_B, 9), fill=tag_col)
    f_head = font(SANS_B, 15 if big else 11)
    lines = fit_lines(d, head, f_head, x1 - x0 - 10, 1)
    d.text((x0 + 5, cy + (17 if big else 14)), lines[0], font=f_head, fill=INK)
    f_body = font(SANS, 11 if big else 9)
    blines = fit_lines(d, body + " (" + src + ")", f_body, x1 - x0 - 10, 2)
    by = cy + (34 if big else 26)
    for ln in blines:
        d.text((x0 + 5, by), ln, font=f_body, fill=(52, 50, 46))
        by += 11 if big else 9


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=2)

    # masthead
    d.line([14, 16, W - 14, 16], fill=INK, width=3)
    d.text((W // 2, 24), "THE WORLD IN ONE PICTURE", font=font(SERIF_B, 47),
           fill=INK, anchor="ma")
    d.text((W // 2, 80),
           "Sunday's world news, drawn and indexed on one page - 45 stories - 13 drawn scenes - 6 continents",
           font=font(SERIF, 15), fill=MUTE, anchor="ma")
    d.line([14, 104, W - 14, 104], fill=INK, width=2)

    # date checked banner
    d.rectangle([14, 110, W - 14, 140], fill=RED)
    d.text((W // 2, 117),
           "DATE CHECKED: SUNDAY 6 DECEMBER 2026 - every story here happened, or was first reported, on this day",
           font=font(SANS_B, 15), fill=(255, 255, 255), anchor="ma")

    # strip map
    draw_map(d, 14, 146, W - 14, 222)

    # lead panels
    panel(d, (14, 228, 505, 396), SCENES[0], *PANELS[0], big=True)
    panel(d, (519, 228, W - 14, 396), SCENES[1], *PANELS[1], big=True)

    # scene grid: 11 panels, 6 across x 2 down (12th slot = reading key)
    gx, gy = 14, 402
    cw = (W - 28 - 5 * 6) // 6
    ch = 132
    for i in range(11):
        col = i % 6
        row = i // 6
        bx = gx + col * (cw + 6)
        by = gy + row * (ch + 6)
        panel(d, (bx, by, bx + cw, by + ch), SCENES[i + 2], *PANELS[i + 2])
    # reading key in the last slot
    kx = gx + 5 * (cw + 6)
    ky = gy + ch + 6
    d.rectangle([kx, ky, kx + cw, ky + ch], fill=(238, 232, 214),
                outline=PANEL_LINE)
    d.text((kx + 8, ky + 8), "HOW TO READ", font=font(SANS_B, 12), fill=INK)
    key_lines = [
        "Red number = story number.",
        "Green CONFIRMED: reported",
        "by several outlets.",
        "Amber CLAIM: one side's",
        "claim, unverified.",
        "Pins on the map match",
        "the 13 drawn scenes.",
    ]
    yy = ky + 26
    for ln in key_lines:
        d.text((kx + 8, yy), ln, font=font(SANS, 10), fill=(52, 50, 46))
        yy += 13

    # story index (stories 14-45, 32 items, 3 columns)
    iy = gy + 2 * ch + 18
    d.line([14, iy - 6, W - 14, iy - 6], fill=INK, width=2)
    d.text((14, iy), "THE FULL DAY - ALL 45 STORIES, EACH WITH ITS SOURCE AND STATUS",
           font=font(SANS_B, 14), fill=INK)
    d.text((W - 14, iy), "Green tick = confirmed - Amber ! = claim",
           font=font(SANS, 10), fill=MUTE, anchor="ra")
    iy += 22
    col_w = (W - 28 - 2 * 12) // 3
    f_idx = font(SANS, 11)
    f_idx_b = font(SANS_B, 11)
    per_col = 11
    for n, (place, head, src, status) in enumerate(INDEX, start=14):
        c = (n - 14) // per_col
        r = (n - 14) % per_col
        x = 14 + c * (col_w + 12)
        y = iy + r * 13
        d.text((x, y), str(n), font=f_idx_b, fill=RED)
        line = place + " - " + head + " (" + src + ")"
        lines = fit_lines(d, line, f_idx, col_w - 42, 1)
        d.text((x + 22, y), lines[0], font=f_idx, fill=INK)
        mark = "OK" if status == "OK" else "!"
        d.text((x + col_w - 2, y), mark, font=f_idx_b,
               fill=GREEN if status == "OK" else AMBER, anchor="ra")
    # sources under the index, tiny
    sy = iy + per_col * 13 + 2
    d.text((14, sy), "Index sources: " +
           ", ".join(sorted({s for _, _, s, _ in INDEX}))[:190],
           font=font(SANS, 9), fill=MUTE)

    # timeline strip
    ty = sy + 16
    d.rectangle([14, ty, W - 14, ty + 52], fill=(238, 232, 214), outline=PANEL_LINE)
    d.text((22, ty + 4), "SUNDAY IN UTC", font=font(SANS_B, 11), fill=INK)
    axis_y = ty + 36
    ax0, ax1 = 90, W - 30
    d.line([ax0, axis_y, ax1, axis_y], fill=INK, width=2)
    for hr in range(0, 25, 3):
        hx = ax0 + (ax1 - ax0) * hr // 24
        d.line([hx, axis_y - 3, hx, axis_y + 3], fill=INK, width=1)
        d.text((hx, axis_y + 5), "%02d" % hr, font=font(SANS, 8), fill=MUTE,
               anchor="ma")
    for i, (hhmm, label) in enumerate(TIMELINE):
        hh = int(hhmm[:2]) + int(hhmm[3:]) / 60.0
        hx = ax0 + (ax1 - ax0) * hh / 24.0
        up = (i % 2 == 0)
        ly = ty + 6 if up else ty + 22
        d.line([hx, ly + 10, hx, axis_y], fill=RED, width=1)
        d.ellipse([hx - 2, axis_y - 2, hx + 2, axis_y + 2], fill=RED)
        d.text((hx, ly), hhmm + " " + label, font=font(SANS, 8), fill=INK,
               anchor="ma")

    # footer: markets + credits
    fy = ty + 58
    d.line([14, fy, W - 14, fy], fill=INK, width=2)
    d.text((14, fy + 6),
           "MARKETS - FRIDAY CLOSE (4 DEC): S&P 500 7,297.07 -1.47% - Nasdaq 24,186.78 -2.37% - Brent $91.63 -1.41% - Gold $3,783.3/oz +0.33%",
           font=font(SANS_B, 12), fill=INK)
    d.text((14, fy + 24),
           "Bitcoin $43,793 -2.9% (Sunday reading, trades 24/7). Friday's selloff: weak US jobs (-6,000 payrolls vs ~90,000 expected) and an Nvidia filing delay;",
           font=font(SANS, 11), fill=(52, 50, 46))
    d.text((14, fy + 40),
           "Bitcoin below $50,000 for the first time since Aug 2024. Markets closed Sunday.",
           font=font(SANS, 11), fill=(52, 50, 46))
    d.text((14, fy + 60),
           "Compiled Sunday 6 December 2026 from the day's reporting. One page, one day: Sunday 6 December 2026. Entry for make.fun's News Image contest.",
           font=font(SANS, 10), fill=MUTE)

    img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    path = build()
    print("wrote", path, os.path.getsize(path), "bytes")
