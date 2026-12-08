"""Technical drawing of a sorghum panicle and grain, in two sheets that fit the plotter (160 x 180 mm).

  sorghum_sheet1.svg  front view (1:2) and view B from the top (1:2), notes
  sorghum_sheet2.svg  section A-A of the panicle (1:1) and detail C, the grain (10:1), with dimensions

Everything is drawn with single lines (no fills) and the text uses Hershey Sans, so it plots with one
pen line per stroke. Plot with "Real size from the SVG" so 1 mm in the file is 1 mm on paper.

Run:  python -B drawings/sorghum/make_sorghum.py
"""
import math
import random
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))           # drawings/ -> plotkit
from plotkit import (BORDER, W, Sheet, arrow, balloon, catmull, centerline, dim_linear, ellipse,  # noqa: E402
                     frame, inside, leader, offset_closed, runs_outside)
from plotkit.trace import load_mask, trace  # noqa: E402


# Typical grain-sorghum panicle and grain, real size in mm.
PANICLE_L = 200.0             # panicle length (lowest branch node to the tip)
PANICLE_D = 70.0              # widest diameter (approx.; the drawing measures it)
PEDUNCLE_D = 10.0             # stem below the head
RACHIS_D = 8.0                # central axis inside the head
GRAIN_L, GRAIN_W, GRAIN_T = 4.0, 3.5, 2.5
EMBRYO_L, EMBRYO_W = 2.2, 1.3
CUT_T = 0.55                  # section A-A height, as a fraction of the panicle length


# ---------------------------------------------------------------- traced from the botanical plate
# reference_kaffir.png: the Kaffir panicle and three views of its spikelet, from a plate of the sorghum races.
# The spikelets and the stalk are traced line by line (centre lines). The head's texture of small "o"
# grains is too small in the scan to trace, so the clear "o"s are kept where they are and the rest are
# redrawn as small o/c marks wherever the plate is dark (same clusters and gaps as the plate).

rng = random.Random(7)
REF = HERE / "reference_kaffir.png"
MASK, GRAY = load_mask(REF)
GRAY = GRAY.copy()
GRAY[740:] = 255              # the "Kaffir" caption
MASK[740:] = False
HEAD_TOP, HEAD_BOT, STALK_BOT = 34, 555, 715       # rows in the plate (px)
STALK_X = (70, 140)
GRAIN_BOXES = [(228, 40, 372, 240), (236, 262, 378, 470), (252, 514, 390, 715)]   # x0, y0, x1, y1 (px)


def head_marks():
    """Grain marks of the head, in plate px: (x, y, r, kind) with kind 'o' (ring) or 'c' (open ring)."""
    ink = MASK[:HEAD_BOT + 5, :225].astype(np.uint8)
    sil = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    ff = sil.copy()
    cv2.floodFill(ff, None, (0, 0), 1)
    sil = sil | (1 - ff)                                   # fill the holes
    sil[HEAD_BOT - 8:, :] &= ink[HEAD_BOT - 8:, :] | sil[HEAD_BOT - 8:, :]
    dens = cv2.GaussianBlur(ink.astype(np.float32), (0, 0), 3.5)
    marks = []
    # 1. the clear "o"s: small white holes fully enclosed by ink
    n, lab, st, cen = cv2.connectedComponentsWithStats((1 - ink) & sil, 4)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 3 <= a <= 40 and w <= 9 and h <= 9 and x > 0 and y > 0:
            ring = lab[max(0, y - 2):y + h + 2, max(0, x - 2):x + w + 2]
            if (ring == 0).sum() > 0:
                marks.append((float(cen[i][0]), float(cen[i][1]), max(2.6, math.sqrt(a / math.pi) + 1.2), "o"))
    # 2. fill: Poisson-disc marks, accepted more where the plate is darker
    ys, xs = np.nonzero(sil)
    grid = {}
    D = 5.8

    def free(x, y):
        k = (int(x // D), int(y // D))
        return all(math.dist((x, y), q[:2]) >= D for i in (-1, 0, 1) for j in (-1, 0, 1)
                   for q in grid.get((k[0] + i, k[1] + j), ()))

    def put(mk):
        grid.setdefault((int(mk[0] // D), int(mk[1] // D)), []).append(mk)

    for mk in marks:
        put(mk)
    for _ in range(40000):
        i = rng.randrange(len(xs))
        x, y = xs[i] + rng.random() - 0.5, ys[i] + rng.random() - 0.5
        p = min(1.0, max(0.0, (dens[int(y), int(x)] - 0.18) / 0.4))
        if rng.random() > p or not free(x, y):
            continue
        mk = (x, y, rng.uniform(2.4, 3.1), "c" if rng.random() < 0.3 else "o")
        marks.append(mk)
        put(mk)
    return marks


def ring_pts(x, y, r, kind):
    n = 14
    a0 = rng.uniform(0, 2 * math.pi)
    span = 2 * math.pi if kind == "o" else rng.uniform(3.6, 4.6)
    m = n if kind == "o" else 10
    return [(x + r * math.cos(a0 + span * i / m), y + r * math.sin(a0 + span * i / m)) for i in range(m + 1)]


def grain_outline(gx, gy, a, b, k=0.12, n=240):
    """Caryopsis seen from the front: broad rounded apex, a little narrower towards the base."""
    return [(gx + a * math.sin(t) * (1 + k * math.cos(t)) / (1 + 0.4 * k), gy + b * math.cos(t))
            for t in (2 * math.pi * i / n for i in range(n + 1))]


# ================================================================= the sheet
# Longitudinal section of the grain through the embryo (plane D-D), points in px of the reference
# diagram (x right, y down): outer surface, germ, floury endosperm, embryonic axis.
SEC_OUTLINE = [(870, 497), (950, 503), (1030, 530), (1100, 575), (1150, 630), (1185, 700), (1200, 770), (1205, 850),
               (1215, 920), (1208, 1000), (1195, 1100), (1185, 1200), (1170, 1280), (1135, 1330), (1095, 1362),
               (1045, 1362), (990, 1325), (900, 1258), (800, 1175), (705, 1080), (648, 975), (620, 870), (620, 760),
               (640, 665), (660, 600), (668, 555), (700, 548), (740, 537), (790, 512)]
SEC_GERM = [(1158, 742), (1183, 800), (1192, 900), (1182, 1000), (1172, 1100), (1162, 1200), (1150, 1272),
            (1110, 1298), (1050, 1300), (995, 1282), (970, 1220), (975, 1140), (992, 1050), (1015, 960), (1045, 890),
            (1085, 830), (1125, 775)]
SEC_FLOURY = [(885, 692), (940, 705), (980, 750), (1010, 790), (1050, 830), (1080, 858), (1050, 900), (1020, 960),
              (1000, 1050), (985, 1140), (975, 1170), (945, 1110), (905, 1040), (865, 960), (835, 880), (812, 800),
              (820, 735), (850, 700)]
PARTS = ["STYLAR AREA", "PERICARP", "TESTA", "ALEURONE LAYER", "CORNEOUS ENDOSPERM", "FLOURY ENDOSPERM",
         "SCUTELLUM", "PLUMULE", "RADICLE", "HILUM"]


def draw_panicle(sh):
    s = 0.5                                   # drawing scale 1:2
    k = PANICLE_L * s / (HEAD_BOT - HEAD_TOP)  # mm on paper per plate px
    xc, X0, Y0 = 112.0, 42.0, 32.0            # stalk axis in the plate -> sheet
    P = lambda x, y: (X0 + (x - xc) * k, Y0 + (STALK_BOT - y) * k)
    marks = head_marks()
    for x, y, r, kind in marks:
        sh.add([P(px, py) for px, py in ring_pts(x, y, r, kind)])
    stalk = trace(np.where(np.arange(GRAY.shape[0])[:, None] >= HEAD_BOT - 25, GRAY, 255)[:, :225],
                  spur=3.0, loop_min=10.0, smooth=9, hole_max=14)
    for l in stalk:
        if all(STALK_X[0] <= x <= STALK_X[1] and y >= HEAD_BOT - 28 for x, y in l):
            sh.add([P(x, y) for x, y in l])
    top, base = P(xc, HEAD_TOP), P(xc, HEAD_BOT)
    dim_linear(sh, base, top, (-31.0, 0), f"{PANICLE_L:g}")
    bands = {}
    for m in marks:                           # widest 12-px band of the head
        b = bands.setdefault(int(m[1] // 12), [1e9, -1e9])
        b[0], b[1] = min(b[0], m[0] - m[2]), max(b[1], m[0] + m[2])
    bw, (xl, xr) = max(bands.items(), key=lambda kv: kv[1][1] - kv[1][0])
    pl, pr_ = P(xl, bw * 12 + 6), P(xr, bw * 12 + 6)
    dim_linear(sh, pl, (pr_[0], pl[1]), (0, top[1] + 6.0 - pl[1]), f"{(xr - xl) * k / s:.0f}")
    sx = np.nonzero(MASK[650, 60:160])[0]
    q = P(60 + sx.max(), 650)
    leader(sh, q, (q[0] + 7, q[1] - 5), f"Ø{(sx.max() - sx.min()) * k / s:.0f}", side="right")
    sh.text("PANICLE, FRONT VIEW (1:2)", X0, 24.5, 2.5, align="center")


def draw_section(sh, cx, cy, s):
    """Grain, longitudinal section D-D through the embryo."""
    k = GRAIN_L * s / (1375 - 497)
    P = lambda p: (cx + (p[0] - 916) * k, cy - (p[1] - 936) * k)
    outline = catmull(SEC_OUTLINE, closed=True)
    germ = catmull(SEC_GERM, closed=True)
    floury = catmull(SEC_FLOURY, closed=True)
    T = lambda pts: [P(p) for p in pts]
    sh.add(T(outline))
    testa = offset_closed(outline, 14)
    aleur = offset_closed(outline, 42)
    for line in (testa, aleur):
        for r in runs_outside(line, germ):
            sh.add(T(r))
    sh.add(T(germ))
    for r in runs_outside(floury, germ):
        sh.add(T(r))
    # floury endosperm: loose starch granules, as small rings
    fl_poly = floury[:-1]
    placed = []
    for _ in range(4000):
        x, y = rng.uniform(800, 1090), rng.uniform(690, 1180)
        if not inside(fl_poly, x, y) or inside(germ, x, y):
            continue
        if any(math.dist((x, y), q) < 40 for q in placed):
            continue
        if min(math.dist((x, y), q) for q in fl_poly + germ) < 16:
            continue
        placed.append((x, y))
        c = P((x, y))
        sh.add(ellipse(c[0], c[1], 0.45, 0.45, n=10))
    # embryonic axis: plumule (leaf sheaths, pointing up) and radicle (pointing down)
    for i in range(3):
        sh.add(T(catmull([(1105 + i * 9, 1045), (1118 + i * 6, 930 + i * 22), (1142, 860 + i * 30),
                          (1162 - i * 5, 920 + i * 25), (1168 - i * 7, 1010)])))
        sh.add(T(catmull([(1030 + i * 10, 1120), (1045 + i * 7, 1220 - i * 18), (1080, 1278 - i * 26),
                          (1112 - i * 6, 1220 - i * 18), (1118 - i * 8, 1125)])))
    # hilum: torn tissue at the base
    sh.add(T([(1045, 1362), (1052, 1378), (1060, 1363), (1068, 1378), (1076, 1363), (1084, 1378), (1092, 1362)]))
    # item numbers
    tgt = {1: (690, 552), 2: (1203, 800), 3: (1190, 700), 4: (1150, 680), 5: (760, 900), 6: (900, 900),
           7: (1005, 1100), 8: (1142, 880), 9: (1080, 1265), 10: (1068, 1372)}
    f = s / 8.0
    xl, xr = cx - 17.5, cx + 17.5
    pos = {1: (xl, cy + 15.0 * f), 5: (xl, cy + 2.0 * f), 6: (xl, cy - 9.0 * f),
           4: (xr, cy + 16.0 * f), 3: (xr, cy + 11.0 * f), 2: (xr, cy + 6.0 * f),
           8: (xr, cy - 1.0 * f), 7: (xr, cy - 6.0 * f), 9: (xr, cy - 11.0 * f), 10: (cx + 11.0, cy - 19.0 * f)}
    for n in tgt:
        balloon(sh, P(tgt[n]), pos[n], n)
    xs = [P(p)[0] for p in outline]
    ytop = max(P(p)[1] for p in outline)
    yl = P(min(outline, key=lambda p: p[0]))[1]
    dim_linear(sh, (min(xs), yl), (max(xs), yl), (0, ytop + 4.0 - yl), f"{(max(xs) - min(xs)) / s:.1f}", h=2.2)
    return min(P(p)[1] for p in outline)


def draw_grain(sh, gx, gy, s):
    """The whole grain, embryo side, with the cutting plane D-D of the section."""
    a, b = GRAIN_W / 2 * s, GRAIN_L / 2 * s
    outline = grain_outline(gx, gy, a, b)
    sh.add(outline)
    wmax = max(abs(p[0] - gx) for p in outline)
    ey = gy - b + EMBRYO_L / 2 * s + 0.8
    sh.add([(gx + EMBRYO_W / 2 * s * math.sin(t) * (1 + 0.18 * math.cos(t)), ey + EMBRYO_L / 2 * s * math.cos(t))
            for t in (2 * math.pi * i / 120 for i in range(121))])
    sh.add(ellipse(gx, ey - EMBRYO_L / 2 * s * 0.45, 1.3, 2.1, n=24))   # embryonic axis
    sh.add(ellipse(gx, gy - b + 0.8, 1.8, 0.6, n=20))                   # hilum
    sh.add([(gx - 0.8, gy + b - 0.3), (gx, gy + b + 1.2), (gx + 0.8, gy + b - 0.3)])
    centerline(sh, (gx, gy - b - 2), (gx, gy + b + 2))
    centerline(sh, (gx - wmax - 3, gy), (gx + wmax + 3, gy))
    # cutting plane D-D: thick ends, arrows looking left (towards the section's embryo side on the right)
    for y0, sgn in ((gy + b + 3.0, 1), (gy - b - 3.0, -1)):
        y1 = y0 + sgn * 3.5
        sh.line((gx, y0), (gx, y1))
        sh.line((gx + 0.3, y0), (gx + 0.3, y1))
        sh.line((gx, y1), (gx - 4.0, y1))
        arrow(sh, (gx - 4.0, y1), (-1, 0), size=1.8)
        sh.text("D", gx - 6.5, y1 - 1.2, 2.5, align="center")
    ywm = max(outline, key=lambda p: p[0])[1]
    dim_linear(sh, (gx - wmax, ywm), (gx + wmax, ywm), (0, gy - b - 12.0 - ywm), f"{GRAIN_W:.1f}", h=2.2, shift=6.5)
    dim_linear(sh, (gx, gy + b), (gx, gy - b), (wmax + 5.0, 0), f"{GRAIN_L:.1f}", h=2.2)
    dim_linear(sh, (gx, ey + EMBRYO_L / 2 * s), (gx, ey - EMBRYO_L / 2 * s), (-wmax - 4.5, 0), f"{EMBRYO_L:.1f}", h=2.2)
    return gy - b - 12.0


def sheet():
    sh = Sheet()
    frame(sh, "SORGHUM - PANICLE AND GRAIN", "SORGHUM BICOLOR (L.) MOENCH, RACE KAFIR", "AS SHOWN", "1/1")
    draw_panicle(sh)
    s = 10.0
    # section D-D (upper right)
    sx, sy = 90.0, 143.0
    draw_section(sh, sx, sy, s)
    sh.text("SECTION D-D (10:1)", sx - 4.0, 110.0, 2.5, align="center")
    # whole grain (lower right)
    gx, gy = 94.0, 68.0
    ybot = draw_grain(sh, gx, gy, s)
    sh.text("GRAIN, EMBRYO SIDE (10:1)", gx, ybot - 6.0, 2.5, align="center")
    # parts list
    lx, ly = 116.0, 170.0
    sh.text("PARTS", lx, ly, 2.5)
    sh.line((lx, ly - 1.2), (W - BORDER - 2, ly - 1.2))
    for i, name in enumerate(PARTS, 1):
        y = ly - 4.6 - (i - 1) * 3.6
        sh.text(f"{i}", lx + 2.6, y, 1.8, align="right")
        sh.text(name, lx + 3.8, y, 1.7)
    y = ly - 4.6 - len(PARTS) * 3.6 - 1.0
    for note in ("7 TO 9: GERM (EMBRYO).", "DIMENSIONS IN mm,", "TYPICAL VALUES.", "PANICLE AFTER A",
                 "BOTANICAL PLATE."):
        sh.text(note, lx, y, 1.8)
        y -= 3.0
    return sh


if __name__ == "__main__":
    sheet().svg(HERE / "sorghum_sheet.svg")
