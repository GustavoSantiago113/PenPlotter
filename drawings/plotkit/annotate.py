"""Technical-drawing annotation: centre lines, arrows, dimensions, leaders and item balloons."""
import math

from .geometry import dashed, ellipse
from .sheet import text_width

CENTER = [6, 1.2, 0.8, 1.2]   # long dash - dot (centre lines)


def centerline(sh, a, b):
    for d in dashed([a, b], CENTER):
        sh.add(d)


def arrow(sh, tip, direction, size=2.2):
    """Closed arrowhead (outline) at tip, pointing along direction."""
    dx, dy = direction
    L = math.hypot(dx, dy)
    dx, dy = dx / L, dy / L
    bx, by = tip[0] - dx * size, tip[1] - dy * size
    w = size * 0.18
    sh.add([tip, (bx - dy * w, by + dx * w), (bx + dy * w, by - dx * w), tip])


def dim_linear(sh, p1, p2, offset, label, h=2.5, shift=0.0):
    """Dimension between p1 and p2, with the dimension line moved by `offset` (vector, mm)."""
    ox, oy = offset
    on = math.hypot(ox, oy)
    ux, uy = ox / on, oy / on
    gap, over = 1.0, 1.5
    q1 = (p1[0] + ox, p1[1] + oy)
    q2 = (p2[0] + ox, p2[1] + oy)
    for p, q in ((p1, q1), (p2, q2)):
        sh.line((p[0] + ux * gap, p[1] + uy * gap), (q[0] + ux * over, q[1] + uy * over))
    sh.line(q1, q2)
    arrow(sh, q1, (q1[0] - q2[0], q1[1] - q2[1]))
    arrow(sh, q2, (q2[0] - q1[0], q2[1] - q1[1]))
    ang = math.degrees(math.atan2(q2[1] - q1[1], q2[0] - q1[0]))
    if ang > 90 or ang <= -90:
        ang += 180
    mx, my = (q1[0] + q2[0]) / 2, (q1[1] + q2[1]) / 2
    mx += shift * math.cos(math.radians(ang))
    my += shift * math.sin(math.radians(ang))
    # text sits on the side of the line facing away from the object ("above" the line when read)
    nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
    sh.text(label, mx + nx * 1.0, my + ny * 1.0, h, angle=ang, align="center")


def leader(sh, target, elbow, label, h=2.5, side="right"):
    """Leader line with an arrow on the feature and a short shoulder under the label."""
    sh.line(elbow, target)
    arrow(sh, target, (target[0] - elbow[0], target[1] - elbow[1]), size=1.8)
    w = text_width(label, h)
    if side == "right":
        sh.line(elbow, (elbow[0] + w + 1, elbow[1]))
        sh.text(label, elbow[0] + 0.5, elbow[1] + 0.8, h)
    else:
        sh.line(elbow, (elbow[0] - w - 1, elbow[1]))
        sh.text(label, elbow[0] - 0.5, elbow[1] + 0.8, h, align="right")


def balloon(sh, target, centre, num, r=2.0):
    """Item number in a circle, with a leader ending in a dot on the part."""
    cx, cy = centre
    d = math.dist(target, centre)
    e = (cx + (target[0] - cx) * r / d, cy + (target[1] - cy) * r / d)
    sh.line(e, target)
    sh.add(ellipse(target[0], target[1], 0.3, 0.3, n=8))
    sh.add(ellipse(cx, cy, r, r, n=36))
    sh.text(str(num), cx, cy - 1.0, 2.0, align="center")
