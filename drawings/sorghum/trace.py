"""Centre-line tracing of black line art into single-stroke polylines (for a pen plotter).

trace(mask) -> list of polylines in pixel coordinates (x right, y down) of the given mask.
Steps: upscale -> threshold -> Zhang-Suen thinning -> walk the skeleton into polylines ->
drop tiny bits, join touching ends -> simplify (Douglas-Peucker) -> smooth (Chaikin).
"""
import math

import cv2
import numpy as np


def load_mask(path, threshold=128):
    im = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    g = im[..., :3].mean(2) if im.ndim == 3 else im.astype(float)
    if im.ndim == 3 and im.shape[2] == 4:
        g = np.where(im[..., 3] < 128, 255, g)
    return g < threshold, g


def thin(img):
    """Zhang-Suen thinning of a boolean image (vectorised)."""
    img = img.astype(np.uint8).copy()
    while True:
        changed = False
        for step in (0, 1):
            P = np.pad(img, 1)
            p2, p3, p4 = P[:-2, 1:-1], P[:-2, 2:], P[1:-1, 2:]
            p5, p6, p7 = P[2:, 2:], P[2:, 1:-1], P[2:, :-2]
            p8, p9 = P[1:-1, :-2], P[:-2, :-2]
            nb = [p2, p3, p4, p5, p6, p7, p8, p9, p2]
            B = sum(n.astype(np.int16) for n in nb[:8])
            A = sum(((nb[i] == 0) & (nb[i + 1] == 1)).astype(np.int16) for i in range(8))
            if step == 0:
                c = ((p2 * p4 * p6) == 0) & ((p4 * p6 * p8) == 0)
            else:
                c = ((p2 * p4 * p8) == 0) & ((p2 * p6 * p8) == 0)
            m = (img == 1) & (B >= 2) & (B <= 6) & (A == 1) & c
            if m.any():
                img[m] = 0
                changed = True
        if not changed:
            return img.astype(bool)


NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def walk(skel):
    """Split a 1-px skeleton into polylines (lists of (row, col)) between end/junction pixels, plus loops."""
    H, W = skel.shape
    pix = set(zip(*np.nonzero(skel)))

    def nbrs(p):
        return [(p[0] + dy, p[1] + dx) for dy, dx in NB if (p[0] + dy, p[1] + dx) in pix]

    deg = {p: len(nbrs(p)) for p in pix}
    nodes = {p for p, d in deg.items() if d != 2}
    used = set()          # undirected pixel edges already walked
    lines = []

    def e(a, b):
        return (a, b) if a < b else (b, a)

    for n in nodes:
        for q in nbrs(n):
            if e(n, q) in used:
                continue
            line = [n, q]
            used.add(e(n, q))
            prev, cur = n, q
            while cur not in nodes:
                nxt = [r for r in nbrs(cur) if r != prev and e(cur, r) not in used]
                if not nxt:
                    break
                # prefer 4-neighbours (avoid cutting the corners of a staircase)
                nxt.sort(key=lambda r: abs(r[0] - cur[0]) + abs(r[1] - cur[1]))
                r = nxt[0]
                used.add(e(cur, r))
                line.append(r)
                prev, cur = cur, r
            lines.append(line)
    # closed loops: pixels of degree 2 never reached from a node
    seen = {p for l in lines for p in l}
    for p in pix:
        if p in seen or deg[p] != 2:
            continue
        line, prev, cur = [p], None, p
        seen.add(p)
        while True:
            nxt = [r for r in nbrs(cur) if r != prev and r not in seen]
            if not nxt:
                line.append(p)   # close
                break
            prev, cur = cur, nxt[0]
            seen.add(cur)
            line.append(cur)
        lines.append(line)
    return lines


def length(l):
    return sum(math.dist(a, b) for a, b in zip(l, l[1:]))


def join(lines, tol=1.6):
    """Chain polylines whose ends touch, preferring the straightest continuation."""
    lines = [list(l) for l in lines]
    changed = True
    while changed:
        changed = False
        ends = {}
        for i, l in enumerate(lines):
            if l[0] == l[-1] and len(l) > 2:
                continue
            for k, p in ((0, l[0]), (1, l[-1])):
                ends.setdefault((round(p[0] / tol), round(p[1] / tol)), []).append((i, k))
        dead = set()
        for i, l in enumerate(lines):
            if i in dead or (l[0] == l[-1] and len(l) > 2):
                continue
            p, d = l[-1], (l[-1][0] - l[-min(4, len(l))][0], l[-1][1] - l[-min(4, len(l))][1])
            best, best_cos = None, -0.2
            key = (round(p[0] / tol), round(p[1] / tol))
            for dk0 in (-1, 0, 1):
                for dk1 in (-1, 0, 1):
                    for j, k in ends.get((key[0] + dk0, key[1] + dk1), ()):
                        if j == i or j in dead:
                            continue
                        m = lines[j] if k == 0 else lines[j][::-1]
                        if math.dist(m[0], p) > tol:
                            continue
                        q = m[min(3, len(m) - 1)]
                        v = (q[0] - m[0][0], q[1] - m[0][1])
                        nd, nv = math.hypot(*d), math.hypot(*v)
                        cos = (d[0] * v[0] + d[1] * v[1]) / (nd * nv) if nd and nv else 0
                        if cos > best_cos:
                            best, best_cos = (j, m), cos
            if best:
                j, m = best
                lines[i] = l + m[1:]
                dead.add(j)
                changed = True
        lines = [l for i, l in enumerate(lines) if i not in dead]
    return lines


def chaikin(pts, it=2):
    closed = pts[0] == pts[-1] and len(pts) > 3
    for _ in range(it):
        out = [] if closed else [pts[0]]
        rng = range(len(pts) - 1)
        for i in rng:
            a, b = pts[i], pts[i + 1]
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]),
                    (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        out = out + [out[0]] if closed else out + [pts[-1]]
        pts = out
    return pts


def smooth_chain(l, w):
    """Moving average along a pixel chain (ends fixed; closed chains wrap) to remove staircase wobble."""
    n = len(l)
    if n < 5 or w < 2:
        return l
    closed = l[0] == l[-1]
    h = w // 2
    out = []
    for i in range(n):
        if not closed and (i < 1 or i > n - 2):
            out.append(l[i])
            continue
        lo, hi = i - min(h, i if not closed else h), i + min(h, n - 1 - i if not closed else h)
        idx = [(j % (n - 1)) if closed else j for j in range(lo, hi + 1)]
        out.append((sum(l[j][0] for j in idx) / len(idx), sum(l[j][1] for j in idx) / len(idx)))
    if closed:
        out[-1] = out[0]
    return out


def trace(gray, up=3, threshold=128, min_len=2.5, spur=2.0, eps=0.25, loop_min=0.0, smooth=7, hole_max=0):
    """gray: image (0 = black ink, 255 = paper), or a boolean mask (True = ink).
    Returns polylines as lists of (x, y) in image pixels."""
    if gray.dtype == bool:
        gray = np.where(gray, 0, 255).astype(np.float32)
    big = cv2.resize(gray.astype(np.float32), None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC) < threshold
    big = cv2.morphologyEx(big.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool)
    if hole_max > 0:     # fill small white specks inside thick strokes (they make knots in the skeleton)
        n, lab, st, _ = cv2.connectedComponentsWithStats((~big).astype(np.uint8), 4)
        small = np.zeros(n, bool)
        small[1:] = st[1:, 4] <= hole_max * up * up
        big |= small[lab]
    skel = thin(big)
    pix = set(zip(*np.nonzero(skel)))
    deg = lambda p: sum((p[0] + dy, p[1] + dx) in pix for dy, dx in NB)
    keep = []
    for l in walk(skel):
        if l[0] == l[-1] and len(l) > 2:
            if length(l) >= loop_min * up:
                keep.append(l)
            continue
        free = (deg(l[0]) == 1) + (deg(l[-1]) == 1)
        L = length(l)
        if free == 2 and L < min_len * up:      # isolated speck
            continue
        if free == 1 and L < spur * up:         # short spur hanging off a line
            continue
        keep.append(l)
    lines = join(keep, tol=1.6)
    out = []
    for l in lines:
        if l[0] == l[-1] and len(l) > 2 and length(l) < loop_min * up:
            continue
        l = smooth_chain(l, smooth)
        a = np.array([[p[1], p[0]] for p in l], np.float32).reshape(-1, 1, 2)
        s_ = cv2.approxPolyDP(a, eps * up, False).reshape(-1, 2)
        pts = [(float(x) / up, float(y) / up) for x, y in s_]
        if l[0] == l[-1] and pts[0] != pts[-1]:
            pts.append(pts[0])
        if len(pts) >= 2:
            out.append(chaikin(pts, 2) if len(pts) > 2 else pts)
    return out


def dots(mask, max_area=12):
    """Small solid specks (stipple): returns (x, y, r) in mask pixels."""
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    return [(float(cen[i][0]), float(cen[i][1]), math.sqrt(st[i][4] / math.pi))
            for i in range(1, n) if st[i][4] <= max_area]
