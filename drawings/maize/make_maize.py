"""Technical drawing of maize (Zea mays L.) on one sheet that fits the plotter (160 x 180 mm).

  maize_sheet.svg   ear with husk (1:2), male spikelet (4:1) and male floret (5:1), kernel, embryo side (4:1),
                    item numbers and a parts list

Same style as drawings/sorghum: single lines only, Hershey text, plot with "Real size from the SVG".
The ear is traced from ref_ear.png (centre lines of its black lines). The spikelet, floret and kernel
are vectorised by hand: smooth curves through points read from ref_spikelet.png and ref_kernel.png.

Run:  python -B drawings/maize/make_maize.py
"""
import math
import random
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))           # drawings/ -> plotkit
from plotkit import (BORDER, Sheet, View, W, balloon, capsule, catmull, centerline, clip_in, clip_out,  # noqa: E402
                     dashed, dim_linear, frame, resample)
from plotkit.trace import length, trace  # noqa: E402

rng = random.Random(3)

# Typical sizes (real mm)
EAR_L = 200.0                 # kernel-bearing part of the ear
SPIKELET_L = 10.0             # male spikelet, base to the tip of the glumes
FLORET_L = 7.5                # male floret, tip of the glume to the receptacle
KERNEL_L = 11.0               # kernel (dent type), tip cap to crown

PARTS = ["GLUME", "PALEA", "LEMMA", "ANTHER", "FILAMENT", "LODICULE", "KERNEL", "HUSK", "SHANK",
         "EMBRYO (GERM)", "TIP CAP", "CROWN"]


# ---------------------------------------------------------------- helpers for this drawing
def hairs(curve, every, size, toward, side_pt, skip_ends=0.06):
    """Short edge hairs along a curve, leaning towards `toward` and pointing away from `side_pt`."""
    out = []
    pts = resample(curve, 2.0)
    total = sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    acc, nxt = 0.0, total * skip_ends
    for p, q in zip(pts, pts[1:]):
        acc += math.dist(p, q)
        if acc < nxt or acc > total * (1 - skip_ends):
            continue
        nxt = acc + every * rng.uniform(0.8, 1.2)
        tx, ty = q[0] - p[0], q[1] - p[1]
        L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L
        if (side_pt[0] - p[0]) * nx + (side_pt[1] - p[1]) * ny > 0:
            nx, ny = -nx, -ny
        dx, dy = toward[0] - p[0], toward[1] - p[1]
        D = math.hypot(dx, dy) or 1
        hx, hy = nx * 0.7 + dx / D * 0.7, ny * 0.7 + dy / D * 0.7
        H = math.hypot(hx, hy) or 1
        s = size * rng.uniform(0.7, 1.2)
        out.append([p, (p[0] + hx / H * s, p[1] + hy / H * s)])
    return out


# ================================================================= ear (traced)
def draw_ear(sh, x_left, y_bottom):
    """Ear with husk, 1:2, traced from ref_ear.png. Returns (view, info) for dimensions and item numbers."""
    g = cv2.imread(str(HERE / "ref_ear.png"), cv2.IMREAD_GRAYSCALE).astype(np.float32)
    x0, y0, x1, y1 = 395, 60, 710, 790
    sub = np.full_like(g, 255)
    sub[y0:y1, x0:x1] = g[y0:y1, x0:x1]
    lines = trace(sub, up=3, spur=2.0, smooth=7, hole_max=3)
    k = EAR_L * 0.5 / (640 - 72)             # mm on paper per px: cob tip y 72 .. kernel base y 640
    xs = [p[0] for l in lines for p in l]
    ys = [p[1] for l in lines for p in l]
    v = View(sh, k, (min(xs), max(ys)), (x_left, y_bottom))
    for l in lines:
        if length(l) * k >= 0.8:             # drop specks shorter than 0.8 mm on paper
            v.add(l)
    return v


# ================================================================= spikelet and floret (by hand)
# Points in px of ref_spikelet.png (x right, y down).
GLUME_L = [(655, 290), (600, 350), (520, 430), (440, 530), (380, 640), (330, 760), (300, 880), (285, 980),
           (278, 1060), (285, 1105), (380, 1108), (440, 1125), (500, 960), (545, 830), (580, 705), (600, 620),
           (625, 500), (645, 380)]
GLUME_R = [(905, 400), (890, 480), (870, 580), (850, 680), (820, 780), (780, 860), (720, 940), (650, 1010),
           (560, 1080), (480, 1130), (432, 1148), (470, 1030), (510, 920), (550, 800), (580, 705), (650, 625),
           (760, 525), (860, 440)]
BASE = [(285, 1108), (330, 1112), (400, 1112), (440, 1140), (440, 1180), (400, 1215), (330, 1240), (300, 1235),
        (322, 1203), (345, 1188), (310, 1172), (290, 1140)]
PALEA = [[(700, 400), (668, 480), (636, 580), (598, 690)], [(700, 400), (690, 490), (662, 590), (620, 690)]]
LEMMA_TOP = [[(790, 380), (755, 450), (700, 560), (630, 680)], [(790, 380), (785, 460), (750, 560), (665, 670)]]
ANTHERS_TOP = [((815, 425), (712, 585), 15), ((852, 432), (772, 555), 13)]
ANTHERS = [((785, 960), (820, 1610), 24), ((650, 1010), (545, 1595), 24), ((708, 1030), (718, 1640), 22),
           ((815, 975), (862, 1605), 20), ((676, 1020), (585, 1600), 20), ((740, 1035), (760, 1630), 18)]
FILAMENTS = [[(583, 705), (640, 760), (690, 840), (715, 905), (722, 958)],
             [(587, 700), (660, 740), (705, 800), (738, 880), (790, 960)],
             [(583, 710), (615, 800), (635, 900), (648, 1005)],
             [(586, 708), (650, 790), (690, 880), (706, 1025)]]
VEINS_L = [[(300, 1090), (380, 800), (500, 560), (620, 360)], [(335, 1095), (430, 820), (545, 590), (640, 400)],
           [(380, 1100), (470, 860), (570, 640)]]
VEINS_R = [[(470, 1128), (620, 980), (760, 780), (870, 480)], [(510, 1105), (680, 920), (800, 700), (890, 450)],
           [(560, 1070), (720, 900), (840, 640)]]

FLORET_OUT = [(1490, 1420), (1488, 1360), (1470, 1320), (1440, 1260), (1428, 1215), (1412, 1180), (1400, 1100),
              (1390, 1000), (1382, 880), (1380, 750), (1388, 620), (1405, 520), (1435, 420), (1470, 330),
              (1500, 260), (1518, 205), (1536, 260), (1568, 330), (1600, 420), (1625, 520), (1640, 620),
              (1648, 750), (1645, 880), (1635, 1000), (1625, 1100), (1612, 1180), (1600, 1215), (1588, 1260),
              (1560, 1320), (1545, 1360), (1543, 1420)]
FLORET_IN = [[(1490, 380), (1440, 470), (1412, 600), (1402, 760), (1405, 920), (1415, 1100), (1430, 1205)],
             [(1548, 380), (1598, 470), (1624, 600), (1632, 760), (1626, 920), (1614, 1100), (1598, 1205)]]
FLORET_GLUME = [(1462, 358), (1490, 346), (1518, 342), (1546, 346), (1575, 358)]
FLORET_VEINS = [[(1518, 345), (1512, 420), (1500, 500)], [(1518, 345), (1526, 420), (1540, 495)],
                [(1488, 366), (1470, 440), (1452, 515)], [(1550, 366), (1568, 440), (1588, 515)]]
# anthers inside the floret, front first: (x centre, top, bottom, half width)
FLORET_ANTHERS = [(1518, 490, 1150, 24), (1468, 505, 1150, 22), (1568, 505, 1150, 22),
                  (1420, 520, 1140, 19), (1615, 520, 1140, 18)]


def draw_spikelet(sh, centre, s):
    k = SPIKELET_L * s / math.dist((432, 1148), (905, 400))
    v = View(sh, k, (590, 965), centre)
    front_anthers = []
    # hanging anthers, front first, each hidden behind the ones in front
    for a, b, w in ANTHERS:
        cap = capsule(a, b, w)
        for r in clip_out(cap, front_anthers, step=3):
            v.add(r)
        groove = [(a[0] + (b[0] - a[0]) * t + w * 0.25, a[1] + (b[1] - a[1]) * t) for t in (0.12, 0.5, 0.9)]
        for r in clip_out(catmull(groove), front_anthers, step=3):
            v.add(r)
        front_anthers.append(cap[:-1])
    glume_r = catmull(GLUME_R, closed=True)
    glume_l = catmull(GLUME_L, closed=True)
    # filaments, behind the right glume where they cross it
    for f in FILAMENTS:
        for r in clip_out(catmull(f), front_anthers, step=3):
            v.add(r)
    # right glume (front), left glume behind it, palea / lemma / small anthers behind both
    v.add(glume_r)
    gr = glume_r[:-1]
    for r in clip_out(glume_l, [gr], step=3):
        v.add(r)
    gl = glume_l[:-1]
    for c in PALEA + LEMMA_TOP:
        for r in clip_out(catmull(c), [gr, gl], step=3):
            v.add(r)
    for a, b, w in ANTHERS_TOP:
        for r in clip_out(capsule(a, b, w), [gr, gl], step=3):
            v.add(r)
    v.add(catmull(BASE, closed=True))
    for c in VEINS_L:
        for r in clip_out(catmull(c), [gr], step=3):
            for q in clip_in(r, gl):
                v.add(q)
    for c in VEINS_R:
        for q in clip_in(catmull(c), gr, step=3):
            v.add(q)
    # edge hairs
    for h in hairs(catmull(GLUME_L[:10]), 34, 22, (655, 290), (560, 800)):
        v.add(h)
    for h in hairs(catmull(GLUME_R[:9]), 34, 22, (905, 400), (600, 800)):
        v.add(h)
    return v


def draw_floret(sh, centre, s):
    k = FLORET_L * s / (1212 - 205)
    v = View(sh, k, (1514, 812), centre)
    front = []
    for x, top, bot, w in FLORET_ANTHERS:
        cap = capsule((x, top), (x, bot), w, taper=1.0)
        for r in clip_out(cap, front, step=3):
            v.add(r)
        for r in clip_out([(x + w * 0.3, top + 60), (x + w * 0.3, bot - 40)], front, step=3):
            v.add(r)
        front.append(cap[:-1])
    v.add(catmull(FLORET_OUT))
    for c in FLORET_IN:
        for r in clip_out(catmull(c), front, step=3):
            v.add(r)
    v.add(catmull(FLORET_GLUME))
    for c in FLORET_VEINS:
        v.add(catmull(c))
    # filaments, lodicules, receptacle
    for x in (1478, 1505, 1532, 1560):
        v.add([(x, 1150), (x + 2, 1198)])
    for cx_ in (1448, 1588):
        v.add([(cx_ + 22 * math.cos(t), 1185 + 20 * math.sin(t)) for t in (math.pi * i / 12 for i in range(13))])
        v.add([(cx_ - 22, 1185), (cx_ + 22, 1185)])
    v.add(catmull([(1428, 1212), (1518, 1218), (1600, 1212)]))
    # pedicel: vascular strands as dashes
    for x0, x1 in ((1508, 1512), (1520, 1520), (1532, 1528)):
        for d in dashed([(x0, 1260), (x1, 1405)], [10, 8]):
            v.add(d)
    # tuft at the tip and hairs on the edges
    for dx, dy in ((-8, -25), (0, -28), (8, -25)):
        v.add([(1518, 205), (1518 + dx, 205 + dy)])
    for side in (FLORET_OUT[4:16], FLORET_OUT[15:28]):
        for h in hairs(catmull(side), 40, 20, (1518, 205), (1518, 800), skip_ends=0.04):
            v.add(h)
    return v


# ================================================================= kernel (by hand)
KERNEL_OUT = [(100, 13), (140, 15), (165, 25), (178, 50), (175, 75), (165, 120), (155, 165), (147, 198),
              (138, 211), (124, 217), (112, 226), (100, 246), (88, 226), (76, 217), (62, 211), (52, 198),
              (40, 165), (26, 112), (13, 62), (16, 38), (32, 24), (60, 15)]
KERNEL_EMB = [(78, 219), (69, 180), (62, 130), (63, 100), (70, 80), (85, 70), (100, 68), (115, 71), (126, 84),
              (131, 108), (131, 150), (127, 190), (121, 219)]


def draw_kernel(sh, centre, s):
    k = KERNEL_L * s / (246 - 13)
    v = View(sh, k, (95.5, 129.5), centre)
    out = catmull(KERNEL_OUT, closed=True)
    emb = catmull(KERNEL_EMB)
    v.add(out)
    v.add(emb)
    P = v.P
    xs = [P(p)[0] for p in out]
    ys = [P(p)[1] for p in out]
    gx = P((100, 0))[0]
    centerline(sh, (gx, min(ys) - 3), (gx, max(ys) + 3))
    # dimensions: width at the crown, length, embryo
    wl, wr = min(out, key=lambda p: p[0]), max(out, key=lambda p: p[0])
    yw = P(wl)[1]
    dim_linear(sh, (min(xs), yw), (max(xs), yw), (0, max(ys) + 5.0 - yw), f"{(max(xs) - min(xs)) / s:.1f}", h=2.2)
    dim_linear(sh, (gx, max(ys)), (gx, min(ys)), (max(xs) - gx + 5.0, 0), f"{(max(ys) - min(ys)) / s:.1f}", h=2.2)
    et, eb = P((100, 68)), P((100, 219))
    dim_linear(sh, et, eb, (min(xs) - gx - 5.0, 0), f"{(et[1] - eb[1]) / s:.1f}", h=2.2)
    return v, min(ys)


# ================================================================= the sheet
def sheet():
    sh = Sheet()
    frame(sh, "MAIZE - EAR, SPIKELET AND KERNEL", "ZEA MAYS L.", "AS SHOWN", "1/1")

    # --- ear with husk, 1:2 (left)
    ev = draw_ear(sh, 14.0, 30.0)
    P = ev.P
    top, base = P((540, 72)), P((540, 640))
    dim_linear(sh, (P((470, 640))[0], base[1]), (P((470, 640))[0], top[1]), (8.5 - P((470, 640))[0], 0), f"{EAR_L:g}")
    cl, cr = P((462, 330)), P((612, 330))
    dim_linear(sh, cl, cr, (0, top[1] + 8.0 - cl[1]), f"Ø{(cr[0] - cl[0]) * 2:.0f}", h=2.5)
    sh.text("EAR WITH HUSK (1:2)", P((550, 0))[0], 23.5, 2.5, align="center")

    # --- male spikelet and male floret, 5:1 (upper right)
    sv = draw_spikelet(sh, (90.0, 141.5), 4.0)
    fv = draw_floret(sh, (135.0, 140.0), 5.0)
    sh.text("MALE SPIKELET (4:1)", 90.0, 106.5, 2.5, align="center")
    sh.text("MALE FLORET (5:1)", 135.0, 113.0, 2.2, align="center")

    # --- kernel, embryo side, 4:1 (lower right)
    kv, kbot = draw_kernel(sh, (88.0, 62.0), 4.0)
    sh.text("KERNEL, EMBRYO SIDE (4:1)", 88.0, 25.0, 2.5, align="center")

    # --- item numbers
    items = [
        (1, sv.P((420, 600)), (68.0, 156.0)), (1, fv.P((1518, 300)), (146.0, 166.0)),
        (2, sv.P((672, 520)), (100.0, 172.0)), (4, sv.P((560, 1400)), (70.0, 118.0)),
        (5, sv.P((690, 840)), (110.0, 132.0)), (3, fv.P((1610, 450)), (150.0, 158.0)),
        (4, fv.P((1518, 800)), (150.0, 146.0)), (6, fv.P((1588, 1190)), (150.0, 128.0)),
        (7, ev.P((560, 330)), (ev.P((560, 330))[0] + 12, ev.P((560, 330))[1] + 22)),
        (8, ev.P((675, 420)), (ev.P((675, 420))[0] + 5, ev.P((675, 420))[1] + 8)),
        (9, ev.P((570, 740)), (ev.P((570, 740))[0] + 9, ev.P((570, 740))[1] - 2)),
        (10, kv.P((100, 150)), (114.0, 72.0)), (11, kv.P((100, 240)), (98.0, 33.0)),
        (12, kv.P((140, 25)), (112.0, 97.0)),
    ]
    for n, tgt, pos in items:
        balloon(sh, tgt, pos, n)

    # --- parts list
    lx, ly = 118.0, 100.0
    sh.text("PARTS", lx, ly, 2.5)
    sh.line((lx, ly - 1.2), (W - BORDER - 2, ly - 1.2))
    for i, name in enumerate(PARTS, 1):
        y = ly - 4.6 - (i - 1) * 3.4
        sh.text(f"{i}", lx + 2.6, y, 1.8, align="right")
        sh.text(name, lx + 3.8, y, 1.7)
    y = ly - 4.6 - len(PARTS) * 3.4 - 0.8
    for note in ("DIMENSIONS IN mm,", "TYPICAL VALUES."):
        sh.text(note, lx, y, 1.8)
        y -= 3.0
    return sh


if __name__ == "__main__":
    sheet().svg(HERE / "maize_sheet.svg")
