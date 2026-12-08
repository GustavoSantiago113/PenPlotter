"""Curves and polygons: ellipses, dashes, smooth curves, hatching, offsets and clipping (hidden-line removal)."""
import math


def ellipse(cx, cy, rx, ry, rot=0.0, n=None, a0=0.0):
    n = n or max(12, int(2 * math.pi * max(rx, ry) / 0.4))
    c, s = math.cos(rot), math.sin(rot)
    pts = []
    for i in range(n + 1):
        t = a0 + 2 * math.pi * i / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    return pts


def dashed(pts, pattern):
    """Split a polyline into dashes; pattern = [dash, gap, dash, gap, ...] in mm."""
    out, cur, i, left, on = [], [pts[0]], 0, pattern[0], True
    for a, b in zip(pts, pts[1:]):
        seg = math.dist(a, b)
        pos = 0.0
        while seg - pos > left:
            pos += left
            p = (a[0] + (b[0] - a[0]) * pos / seg, a[1] + (b[1] - a[1]) * pos / seg)
            if on:
                cur.append(p)
                out.append(cur)
            cur = [p]
            i = (i + 1) % len(pattern)
            left, on = pattern[i], not on
        left -= seg - pos
        if on:
            cur.append(b)
        else:
            cur = [b]
    if on and len(cur) > 1:
        out.append(cur)
    return out


def catmull(pts, closed=False, n=12):
    """Smooth Catmull-Rom curve through the points."""
    P = list(pts)
    if closed:
        ext = P + P[:3]
    else:
        ext = [(2 * P[0][0] - P[1][0], 2 * P[0][1] - P[1][1])] + P + [(2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1])]
    out = []
    for i in range(len(ext) - 3):
        p0, p1, p2, p3 = ext[i:i + 4]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * p1[d] + (-p0[d] + p2[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t
                                    + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * t ** 3) for d in (0, 1)))
    out.append(out[0] if closed else ext[-2])
    return out


def hatch_poly(poly, spacing, angle_deg):
    """Zigzag hatch inside a closed polygon (convex enough for one span per line); one polyline."""
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)
    R = [(x * ca + y * sa, -x * sa + y * ca) for x, y in poly]
    ys = [p[1] for p in R]
    pts, row = [], 0
    y = min(ys) + spacing / 2
    while y < max(ys):
        xs = []
        for (x1, y1), (x2, y2) in zip(R, R[1:] + R[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        if len(xs) >= 2:
            seg = [(min(xs), y), (max(xs), y)]
            pts += seg if row % 2 == 0 else seg[::-1]
            row += 1
        y += spacing
    return [(x * ca - y * sa, x * sa + y * ca) for x, y in pts]


def inside(poly, x, y):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c


def offset_closed(pts, d):
    """Closed curve moved inwards by d (for a roughly convex outline)."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:]))
    sgn = 1 if area > 0 else -1
    out = []
    n = len(pts) - 1
    for i in range(n):
        a, b = pts[i - 1], pts[(i + 1) % n]
        tx, ty = b[0] - a[0], b[1] - a[1]
        L = math.hypot(tx, ty) or 1
        out.append((pts[i][0] - sgn * ty / L * d, pts[i][1] + sgn * tx / L * d))
    m = len(out)
    for _ in range(3):      # smooth: removes the small loop an offset makes at a concave notch
        out = [tuple(sum(out[(i + j) % m][c] for j in range(-4, 5)) / 9 for c in (0, 1)) for i in range(m)]
    return out + [out[0]]


def runs_outside(pts, poly):
    """Parts of a polyline outside a polygon."""
    out, cur = [], []
    for p in pts:
        if inside(poly, *p):
            if len(cur) > 1:
                out.append(cur)
            cur = []
        else:
            cur.append(p)
    if len(cur) > 1:
        out.append(cur)
    if len(out) > 1 and pts[0] == pts[-1] and out[0][0] == pts[0] and out[-1][-1] == pts[-1]:
        out[0] = out.pop() + out[0]
    return out


def resample(pts, step):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / step))
        out += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(1, n + 1)]
    return out


def clip_out(pts, polys, step=None):
    """Parts of a polyline outside every polygon in polys (hidden-line removal)."""
    if step:
        pts = resample(pts, step)
    runs, cur = [], []
    for p in pts:
        if any(inside(q, *p) for q in polys):
            if len(cur) > 1:
                runs.append(cur)
            cur = []
        else:
            cur.append(p)
    if len(cur) > 1:
        runs.append(cur)
    return runs


def clip_in(pts, poly, step=None):
    """Parts of a polyline inside a polygon."""
    if step:
        pts = resample(pts, step)
    runs, cur = [], []
    for p in pts:
        if inside(poly, *p):
            cur.append(p)
        else:
            if len(cur) > 1:
                runs.append(cur)
            cur = []
    if len(cur) > 1:
        runs.append(cur)
    return runs


def capsule(a, b, w, taper=0.85, n=16):
    """Anther: a long capsule from a (top) to b (bottom), half-width w at the top, slightly narrower below."""
    ax, ay = a
    bx, by = b
    L = math.dist(a, b)
    ux, uy = (bx - ax) / L, (by - ay) / L
    nx, ny = -uy, ux
    w2 = w * taper
    pts = []
    for i in range(n + 1):                         # top cap
        t = math.pi * i / n
        c, s_ = math.cos(t), math.sin(t)
        pts.append((ax + nx * w * c - ux * w * s_, ay + ny * w * c - uy * w * s_))
    for i in range(n + 1):                         # bottom cap
        t = math.pi * i / n
        c, s_ = math.cos(t), math.sin(t)
        pts.append((bx - nx * w2 * c + ux * w2 * s_, by - ny * w2 * c + uy * w2 * s_))
    return pts + [pts[0]]
