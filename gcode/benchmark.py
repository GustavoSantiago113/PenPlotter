"""Generate the P7 benchmark plots (one sheet each, 160 x 180 mm area):

  bench_1_line_art.nc    curves, spiral, sharp corners, nested squares (backlash)
  bench_2_text.nc        Hershey Sans 1-stroke text from 3 to 12 mm
  bench_3_hatch.nc       hatched fills: line spacing 0.4-2 mm, angles, cross-hatch
  bench_4_pens_speeds.nc the same test pattern at F500 ... F4000 (run once per pen)
  pen_height_test.nc     cross + circle at the four corners and the centre (pen height check)

Run:  python gcode/benchmark.py      -> files go to gcode/benchmark/
The Hershey font is read from Inkscape's install folder (HersheySans1.svg).
"""
import math
import re
from pathlib import Path

AREA_W, AREA_H = 160.0, 180.0
FEED = 4000                       # default drawing speed, mm/min
RAPID = 5000                      # $110/$111, used only for the time estimate
# 180-degree servo: each command goes to an angle and holds it.
# No M5/M2: they cut the servo signal and the pen would drop.
# Pen up between strokes is S150 (a few mm above the paper); files end with M3 S90 (fully up).
PEN_UP = ["M3 S150", "G4 P0.4"]
PEN_PARK = "M3 S90"
PEN_DOWN = ["M3 S230", "G4 P0.4"]
PEN_PAUSE_S = sum(float(c.split("P")[1]) for c in PEN_UP + PEN_DOWN if c.startswith("G4"))
SEG_MM = 0.5                      # curve resolution

FONT_FILE = Path(r"C:\Program Files\Inkscape\share\inkscape\extensions\svg_fonts\HersheySans1.svg")
OUT_DIR = Path(__file__).with_name("benchmark")


# ---------------------------------------------------------------- geometry
def arc(cx, cy, r, a0=0.0, a1=360.0):
    n = max(8, int(abs(math.radians(a1 - a0)) * r / SEG_MM))
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def polar(cx, cy, fn, t1, scale=1.0, n=None):
    """Curve r = fn(t) for t in [0, t1] (radians)."""
    n = n or int(t1 * 60)
    return [(cx + scale * fn(t) * math.cos(t), cy + scale * fn(t) * math.sin(t))
            for t in (t1 * i / n for i in range(n + 1))]


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]


def hatch(x0, y0, w, h, spacing, angle_deg):
    """Serpentine hatch of a rectangle: one continuous stroke (pen stays down)."""
    a = math.radians(angle_deg)
    d = (math.cos(a), math.sin(a))          # line direction
    nrm = (-d[1], d[0])                      # step direction
    cx, cy = x0 + w / 2, y0 + h / 2
    half = math.hypot(w, h) / 2
    pts, k = [], 0
    off = -half
    while off <= half:
        # clip the infinite line (centre + off*nrm + t*d) to the rectangle
        px, py = cx + off * nrm[0], cy + off * nrm[1]
        lo, hi = -1e9, 1e9
        for p, dp, mn, mx in ((px, d[0], x0, x0 + w), (py, d[1], y0, y0 + h)):
            if abs(dp) < 1e-12:
                if not mn <= p <= mx:
                    lo, hi = 1, 0
                continue
            t0, t1 = (mn - p) / dp, (mx - p) / dp
            lo, hi = max(lo, min(t0, t1)), min(hi, max(t0, t1))
        if hi - lo > 1e-6:
            seg = [(px + lo * d[0], py + lo * d[1]), (px + hi * d[0], py + hi * d[1])]
            pts += seg if k % 2 == 0 else seg[::-1]
            k += 1
        off += spacing
    return pts


# ---------------------------------------------------------------- Hershey text
class Font:
    def __init__(self, path):
        if not path.exists():
            raise SystemExit(f"Hershey font not found: {path}\nInstall Inkscape or fix FONT_FILE.")
        svg = path.read_text(encoding="utf-8")
        self.default_adv = float(re.search(r'<font [^>]*horiz-adv-x="([\d.]+)"', svg).group(1))
        self.glyphs = {}
        for g in re.finditer(r"<glyph ([^>]*)/>", svg):
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', g.group(1)))
            ch = attrs.get("unicode")
            if ch is None or len(ch) != 1:
                continue
            d = attrs.get("d", "")
            if re.search(r"[^MLml\d\s.,-]", d):
                continue                    # only plain M/L glyphs (all of ASCII)
            strokes = []
            for cmd, nums in re.findall(r"([MLml])([^MLml]*)", d):
                v = [float(t) for t in re.findall(r"-?[\d.]+", nums)]
                pts = list(zip(v[0::2], v[1::2]))
                if cmd in "Mm":
                    strokes.append(pts[:1])
                    pts = pts[1:]
                strokes[-1].extend(pts)
            adv = float(attrs.get("horiz-adv-x", self.default_adv))
            self.glyphs[ch] = (adv, [s for s in strokes if len(s) > 1])

    CAP = 662.0  # cap height of HersheySans1 in font units

    def width(self, s, h):
        return sum(self.glyphs.get(c, (self.default_adv, []))[0] for c in s) * h / self.CAP

    def text(self, s, x, y, h):
        """Strokes for string s, baseline at y, cap height h mm."""
        k, out = h / self.CAP, []
        for c in s:
            adv, strokes = self.glyphs.get(c, (self.default_adv, []))
            out += [[(x + px * k, y + py * k) for px, py in st] for st in strokes]
            x += adv * k
        return out

    def wrap(self, s, h, max_w):
        lines, cur = [], ""
        for word in s.split():
            test = (cur + " " + word).strip()
            if cur and self.width(test, h) > max_w:
                lines.append(cur)
                cur = word
            else:
                cur = test
        return lines + [cur] if cur else lines


# ---------------------------------------------------------------- G-code output
class Sheet:
    def __init__(self, title):
        self.title = title
        self.groups = []                    # [(feed, [stroke, ...]), ...] drawn in order

    def add(self, strokes, feed=FEED):
        self.groups.append((feed, [list(s) for s in strokes if len(s) > 1]))

    @staticmethod
    def order(strokes, start):
        """Greedy nearest neighbour; strokes may be reversed."""
        left, out, pos = list(strokes), [], start
        while left:
            best, rev, bd = 0, False, float("inf")
            for i, s in enumerate(left):
                for r, p in ((False, s[0]), (True, s[-1])):
                    dd = (p[0] - pos[0]) ** 2 + (p[1] - pos[1]) ** 2
                    if dd < bd:
                        best, rev, bd = i, r, dd
            s = left.pop(best)
            s = s[::-1] if rev else s
            out.append(s)
            pos = s[-1]
        return out, pos

    def write(self, name):
        out = [f"({self.title})",
               "(Zero = front-left corner of the drawable area: Reset Zero in UGS first.)",
               f"(Pen up {' / '.join(PEN_UP)}, pen down {' / '.join(PEN_DOWN)})",
               "G21", "G90", "G17", *PEN_UP]
        pos, draw, travel, lifts = (0.0, 0.0), 0.0, 0.0, 0
        t = 0.0
        xs, ys = [], []
        for feed, strokes in self.groups:
            strokes, _ = self.order(strokes, pos)
            for s in strokes:
                d = math.dist(pos, s[0])
                travel += d
                t += d / RAPID * 60
                out.append(f"G0 X{s[0][0]:.2f} Y{s[0][1]:.2f}")
                out += PEN_DOWN
                for i, p in enumerate(s[1:]):
                    out.append(f"G1 X{p[0]:.2f} Y{p[1]:.2f}" + (f" F{feed}" if i == 0 else ""))
                length = sum(math.dist(a, b) for a, b in zip(s, s[1:]))
                draw += length
                t += length / feed * 60 + PEN_PAUSE_S
                out += PEN_UP
                lifts += 1
                pos = s[-1]
                xs += [p[0] for p in s]
                ys += [p[1] for p in s]
        out += ["G0 X0 Y0", PEN_PARK]
        assert min(xs) >= 0 and max(xs) <= AREA_W and min(ys) >= 0 and max(ys) <= AREA_H, \
            f"{name}: outside the area (X{min(xs):.1f}-{max(xs):.1f} Y{min(ys):.1f}-{max(ys):.1f})"
        out.insert(3, f"(Drawing {draw / 1000:.2f} m, {lifts} pen lifts, about {t / 60:.0f} min "
                      "- acceleration makes it a bit longer)")
        OUT_DIR.mkdir(exist_ok=True)
        (OUT_DIR / name).write_text("\n".join(out) + "\n")
        print(f"{name:26s} X{min(xs):5.1f}-{max(xs):5.1f}  Y{min(ys):5.1f}-{max(ys):5.1f}  "
              f"{draw / 1000:5.2f} m  {lifts:4d} lifts  ~{t / 60:.0f} min")


# ---------------------------------------------------------------- sheets
def line_art(font):
    s = Sheet("Benchmark 1 - line art: curves, spiral, sharp corners, backlash squares")
    s.add(font.text("1 LINE ART", 5, 172, 5))
    # Top: spirograph (hypotrochoid) - long continuous curve, many direction changes
    R, r, d = 30.0, 11.0, 19.0
    tmax = 2 * math.pi * r / math.gcd(int(R), int(r))
    n = 2400
    s.add([[(80 + (R - r) * math.cos(t) + d * math.cos((R - r) / r * t),
             118 + (R - r) * math.sin(t) - d * math.sin((R - r) / r * t))
            for t in (tmax * i / n for i in range(n + 1))]])
    # Bottom-left: Archimedean spiral, 10 turns, 1.5 mm pitch
    s.add([polar(32, 40, lambda t: 1.5 * t / (2 * math.pi), 20 * math.pi, n=2000)])
    # Bottom-right: 9-point star (sharp corners) inside a circle
    star = [(128 + 24 * math.cos(math.radians(90 + k * 4 * 360 / 9)),
             40 + 24 * math.sin(math.radians(90 + k * 4 * 360 / 9))) for k in range(10)]
    s.add([star, arc(128, 40, 26)])
    # Middle row: nested squares (each drawn in the same direction) - backlash shows as uneven gaps
    for i in range(6):
        h = 3 + i * 3
        s.add([rect(80 - h, 40 - h, 80 + h, 40 + h)])
    # Left/right margins: rose curves (petals end in sharp turns)
    s.add([polar(18, 118, lambda t: 12 * math.cos(3 * t), math.pi, n=600)])
    s.add([polar(142, 118, lambda t: 12 * math.cos(4 * t), 2 * math.pi, n=1200)])
    return s


def text_sheet(font):
    s = Sheet("Benchmark 2 - Hershey Sans 1-stroke text at 2.5, 4, 6 and 10 mm")
    s.add(font.text("2 TEXT", 5, 172, 5))
    pangram = "The quick brown fox jumps over the lazy dog."
    y = 160
    for h in (10, 6, 4, 2.5):
        s.add(font.text(f"{h:g} mm", 5, y, 2.5))
        y -= max(1.5 * h, 5)
        for line in font.wrap(pangram, h, 150):
            s.add(font.text(line, 5, y, h))
            y -= 1.5 * h
        y -= 3
    for line in ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz",
                 "0123456789 .,;:!?()+-=/*%$#@"):
        s.add(font.text(line, 5, y, 3.5))
        y -= 6
    return s


def hatch_sheet(font):
    s = Sheet("Benchmark 3 - hatched fills: spacing, angle and cross-hatch")
    s.add(font.text("3 HATCH", 5, 172, 5))
    size, gap = 40, 12
    cells = [  # (label, [(spacing, angle), ...])
        ("0.4 mm", [(0.4, 45)]), ("0.6 mm", [(0.6, 45)]), ("0.8 mm", [(0.8, 45)]),
        ("1.0 mm", [(1.0, 45)]), ("1.5 mm", [(1.5, 45)]), ("2.0 mm", [(2.0, 45)]),
        ("1 mm 0 deg", [(1.0, 0)]), ("1 mm 90 deg", [(1.0, 90)]),
        ("cross 1 mm", [(1.0, 45), (1.0, -45)]),
    ]
    for i, (label, passes) in enumerate(cells):
        col, row = i % 3, i // 3
        x0 = 6 + col * (size + 12)
        y0 = 160 - (row + 1) * (size + gap) + gap - 4
        for sp, ang in passes:
            s.add([hatch(x0, y0, size, size, sp, ang)])
        s.add([rect(x0, y0, x0 + size, y0 + size)])
        s.add(font.text(label, x0, y0 - 6, 3))
    return s


def pens_speeds(font):
    s = Sheet("Benchmark 4 - pens and speeds: same pattern from F500 to F4000")
    s.add(font.text("4 PENS AND SPEEDS   pen: __________", 5, 172, 5))
    feeds = [500, 1000, 1500, 2000, 3000, 4000]
    row_h = 26
    for i, f in enumerate(feeds):
        y = 160 - (i + 1) * row_h + 6        # bottom of the row
        s.add(font.text(f"F{f}", 3, y + 6, 4), FEED)
        pattern = []
        # zigzag (sharp corners)
        pattern.append([(27 + k * 3, y + (14 if k % 2 else 0)) for k in range(11)])
        # small circles (5, 3, 1.5 mm diameter)
        for cx, r in ((64, 2.5), (71, 1.5), (76, 0.75)):
            pattern.append(arc(cx, y + 7, r))
        # short words in the Hershey font
        pattern += font.text("Writing", 82, y + 7, 6)
        # dense hatch patch (ink flow)
        pattern.append(hatch(126, y, 14, 14, 0.6, 45))
        # dots (pen down / up with a tiny move)
        pattern += [[(146 + k * 3, y + 7), (146.3 + k * 3, y + 7)] for k in range(4)]
        s.add(pattern, f)
    return s


def pen_height(font):
    """Cross + circle 10 mm in from each corner and at the centre: all five should look the same."""
    s = Sheet("Pen height test - cross and circle at the four corners and the centre")
    inset = 10
    for fx, fy in ((0, 1), (1, 1), (0.5, 0.5), (0, 0), (1, 0)):
        x = inset + fx * (AREA_W - 2 * inset)
        y = inset + fy * (AREA_H - 2 * inset)
        s.add([[(x - 5, y), (x + 5, y)], [(x, y - 5), (x, y + 5)], arc(x, y, 3)])
    return s


def main():
    font = Font(FONT_FILE)
    for name, fn in (("bench_1_line_art.nc", line_art), ("bench_2_text.nc", text_sheet),
                     ("bench_3_hatch.nc", hatch_sheet), ("bench_4_pens_speeds.nc", pens_speeds),
                     ("pen_height_test.nc", pen_height)):
        fn(font).write(name)


if __name__ == "__main__":
    main()
