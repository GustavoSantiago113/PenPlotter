"""The sheet: plotter area, Hershey text, SVG output, title block, and the mapping from a reference picture.

Drawing coordinates are mm with y up; (0, 0) is the lower-left corner of the plotter area.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "software"))
from build_fonts import FONTS, load  # noqa: E402  (Hershey font loader shared with the converter)

W, H = 160.0, 180.0           # sheet = plotter area, mm
BORDER = 5.0                  # frame inset
TB_TOP = 21.0                 # top of the title block

# ---------------------------------------------------------------- font
_font = load(FONTS["sans"][0])
GLYPHS = {}
for ch, (adv, data) in _font["glyphs"].items():
    strokes = []
    for s in data.split(";") if data else []:
        v = [float(t) for t in s.split()]
        strokes.append(list(zip(v[0::2], v[1::2])))
    GLYPHS[ch] = (adv, strokes)
CAP = 662.0  # cap height of Hershey Sans in font units


def text_width(s, h):
    return sum(GLYPHS.get(c, (_font["adv"], []))[0] for c in s) * h / CAP


class Sheet:
    def __init__(self):
        self.strokes = []

    def add(self, pts):
        pts = [tuple(p) for p in pts]
        if len(pts) > 1:
            self.strokes.append(pts)

    def line(self, a, b):
        self.add([a, b])

    def text(self, s, x, y, h, angle=0.0, align="left"):
        """Hershey text, baseline at (x, y), cap height h; angle in degrees (90 = reads upwards)."""
        w = text_width(s, h)
        k = h / CAP
        dx = {"left": 0, "center": -w / 2, "right": -w}[align]
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        cur = 0.0
        for c in s:
            adv, strokes = GLYPHS.get(c, (_font["adv"], []))
            for st in strokes:
                pts = []
                for gx, gy in st:
                    u, v = dx + cur + gx * k, gy * k
                    pts.append((x + u * ca - v * sa, y + u * sa + v * ca))
                self.add(pts)
            cur += adv * k

    def wrap(self, s, x, y, h, max_w, lead=1.7):
        line_ = ""
        for word in s.split():
            test = line_ + " " + word if line_ else word
            if line_ and text_width(test, h) > max_w:
                self.text(line_, x, y, h)
                y -= h * lead
                line_ = "   " + word
            else:
                line_ = test
        if line_:
            self.text(line_, x, y, h)
        return y - h * lead

    def svg(self, path):
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}">',
               '<g fill="none" stroke="#000" stroke-width="0.3" stroke-linecap="round" stroke-linejoin="round">']
        for s in self.strokes:
            for x, y in s:
                assert -0.01 <= x <= W + 0.01 and -0.01 <= y <= H + 0.01, f"outside the sheet: {x:.1f}, {y:.1f}"
            out.append('<path d="M' + " L".join(f"{x:.2f} {H - y:.2f}" for x, y in s) + '"/>')
        out.append("</g></svg>")
        path.write_text("\n".join(out) + "\n", encoding="utf-8")
        length = sum(math.dist(a, b) for s in self.strokes for a, b in zip(s, s[1:]))
        lifts = len(self.strokes)
        minutes = (length / 4000 + lifts * 1.0 / 60)  # F4000 + ~1 s per pen up/down
        print(f"{path.name}: {lifts} lines, {length / 1000:.1f} m of ink, roughly {minutes:.0f} min to plot")


def frame(sh, title, subtitle, scale, sheet_no):
    x0, y0, x1, y1 = BORDER, BORDER, W - BORDER, H - BORDER
    sh.add([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
    sh.line((x0, TB_TOP), (x1, TB_TOP))
    cells = [x0, 88.0, 112.0, 134.0, x1]
    for x in cells[1:-1]:
        sh.line((x, y0), (x, TB_TOP))
    fit = lambda t, h, room: min(h, h * room / text_width(t, h))
    sh.text(title, x0 + 2, 13.5, fit(title, 3.5, cells[1] - x0 - 4))
    sh.text(subtitle, x0 + 2, 8.0, fit(subtitle, 2.2, cells[1] - x0 - 4))
    for (xa, xb), (head, value) in zip(zip(cells[1:], cells[2:]), (("SCALE", scale), ("UNITS", "mm"), ("SHEET", sheet_no))):
        sh.text(head, xa + 1.5, 16.8, 1.8)
        sh.text(value, (xa + xb) / 2, 8.5, fit(value, 3.5, xb - xa - 3), align="center")


class View:
    """Maps drawing points (px of a reference picture, y down) to the sheet (mm, y up)."""

    def __init__(self, sh, k, ref_centre, sheet_centre):
        self.sh, self.k = sh, k
        self.mx, self.my = ref_centre
        self.cx, self.cy = sheet_centre

    def P(self, p):
        return (self.cx + (p[0] - self.mx) * self.k, self.cy - (p[1] - self.my) * self.k)

    def add(self, pts):
        self.sh.add([self.P(p) for p in pts])
