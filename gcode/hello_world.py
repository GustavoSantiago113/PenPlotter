"""Generate hello_world.nc: "Hello World!" in simple single-stroke letters.

Glyphs are drawn in font units: baseline y=0, cap height y=1, x-height y=0.6.
Run:  python gcode/hello_world.py
"""
import math
from pathlib import Path

TEXT = "Hello World!"
CAP_HEIGHT_MM = 20.0      # height of capital letters
START_X, BASELINE_Y = 10.0, 80.0   # where the text starts (mm, inside 160 x 180 area)
FEED = 4000               # drawing speed, mm/min

# 180-degree servo: each command goes to an angle and holds it.
# No M5/M2: they cut the servo signal and the pen would drop.
# Pen up between strokes is S150 (a few mm above the paper); files end with M3 S90 (fully up).
PEN_UP = ["M3 S150", "G4 P0.4"]
PEN_PARK = "M3 S90"
PEN_DOWN = ["M3 S230", "G4 P0.4"]


def ellipse(cx, cy, rx, ry, a0, a1, n=36):
    """Points along an ellipse from angle a0 to a1 (degrees, CCW positive)."""
    steps = max(2, int(abs(a1 - a0) / 360 * n) + 1)
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (steps - 1))),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (steps - 1))))
            for i in range(steps)]


# Each glyph: (advance width, [stroke, stroke, ...]); a stroke is a list of points.
GLYPHS = {
    "H": (0.85, [[(0, 0), (0, 1)], [(0.6, 0), (0.6, 1)], [(0, 0.5), (0.6, 0.5)]]),
    "e": (0.7, [[(0, 0.3), (0.5, 0.3)] + ellipse(0.25, 0.3, 0.25, 0.3, 0, 320)]),
    "l": (0.3, [[(0, 0), (0, 1)]]),
    "o": (0.7, [ellipse(0.25, 0.3, 0.25, 0.3, 0, 360)]),
    " ": (0.5, []),
    "W": (1.0, [[(0, 1), (0.2, 0), (0.4, 0.7), (0.6, 0), (0.8, 1)]]),
    "r": (0.5, [[(0, 0), (0, 0.6)], ellipse(0.3, 0.35, 0.3, 0.25, 180, 80)]),
    "d": (0.75, [ellipse(0.25, 0.3, 0.25, 0.3, 0, 360), [(0.5, 0), (0.5, 1)]]),
    "!": (0.3, [[(0, 1), (0, 0.3)], [(0, 0.03), (0, 0)]]),
}


def main():
    s = CAP_HEIGHT_MM
    out = [
        f"(\"{TEXT}\" - cap height {s:g} mm, start X{START_X:g} baseline Y{BASELINE_Y:g})",
        "(Zero = front-left corner of the drawable area. Set it with Reset Zero first.)",
        "G21", "G90", *PEN_UP,
    ]
    x = START_X
    max_x = x
    for ch in TEXT:
        advance, strokes = GLYPHS[ch]
        out.append(f"(--- {ch!r} ---)")
        for stroke in strokes:
            pts = [(x + px * s, BASELINE_Y + py * s) for px, py in stroke]
            out.append(f"G0 X{pts[0][0]:.2f} Y{pts[0][1]:.2f}")
            out += PEN_DOWN
            for i, (px, py) in enumerate(pts[1:]):
                out.append(f"G1 X{px:.2f} Y{py:.2f}" + (f" F{FEED}" if i == 0 else ""))
            out += PEN_UP
            max_x = max(max_x, *(p[0] for p in pts))
        x += advance * s
    out += ["G0 X0 Y0", PEN_PARK]

    assert max_x <= 160 and BASELINE_Y + s <= 180, "text does not fit the 160 x 180 mm area"
    path = Path(__file__).with_name("hello_world.nc")
    path.write_text("\n".join(out) + "\n")
    print(f"Wrote {path} - text spans X{START_X:g}-{max_x:.1f} mm, Y{BASELINE_Y:g}-{BASELINE_Y + s:g} mm")


if __name__ == "__main__":
    main()
