"""Starting point for a new drawing. Copy this folder to drawings/<name>/, rename the script to make_<name>.py,
put the reference picture next to it as ref_<part>.png, and edit the sheet() function below.

Two ways to bring a reference picture onto the sheet (see drawings/maize/make_maize.py for both):
  traced     trace(gray) turns the black lines of the picture into centre-line polylines (good for line art)
  by hand    read points (px) off the picture and draw smooth curves through them with catmull()
View maps reference px (y down) to sheet mm (y up): View(sh, mm_per_px, ref_point, sheet_point).

Run:  python -B drawings/<name>/make_<name>.py      (writes <name>_sheet.svg next to the script)
Then plot the SVG with software/svg2gcode.html, using "Real size from the SVG".
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))           # drawings/ -> plotkit
from plotkit import BORDER, H, W, Sheet, View, balloon, catmull, dim_linear, ellipse, frame  # noqa: E402

NAME = HERE.name                               # output: <folder name>_sheet.svg
rng = random.Random(1)                         # fixed seed: the same SVG on every run

# Points in px of ref_example.png (x right, y down), read off the picture.
OUTLINE = [(100, 20), (160, 60), (170, 150), (120, 220), (60, 200), (40, 110), (60, 40)]


def draw_example(sh, centre, mm_per_px):
    v = View(sh, mm_per_px, (105, 120), centre)
    v.add(catmull(OUTLINE, closed=True))
    return v


def sheet():
    sh = Sheet()
    frame(sh, "TITLE OF THE DRAWING", "SUBTITLE", "1:1", "1/1")

    # Drawing area: x from BORDER to W - BORDER, y from TB_TOP (title block) to H - BORDER.
    v = draw_example(sh, (W / 2, 100.0), 0.3)
    left, right = v.P((40, 110)), v.P((170, 110))
    dim_linear(sh, left, right, (0, -40.0), f"{(right[0] - left[0]):.0f}")
    balloon(sh, v.P((160, 60)), (W - BORDER - 15, H - BORDER - 15), 1)
    sh.add(ellipse(W / 2, 100.0, 2, 2))
    return sh


if __name__ == "__main__":
    sheet().svg(HERE / f"{NAME}_sheet.svg")
