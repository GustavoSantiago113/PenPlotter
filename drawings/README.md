# Drawings

Each drawing turns one or more reference pictures into a single-line SVG that fits the plotter (160 × 180 mm), with Hershey text. Plot it with [software/svg2gcode.html](../software/svg2gcode.html) and choose "Real size from the SVG".

```
drawings/
  plotkit/            shared helpers: import these, don't copy them
    sheet.py          Sheet (strokes -> SVG + plot-time estimate), Hershey text, frame/title block, View, W, H
    geometry.py       ellipse, dashed, catmull, hatch_poly, inside, offset_closed, clip_in/clip_out, resample, capsule
    annotate.py       centerline, arrow, dim_linear, leader, balloon
    trace.py          centre-line tracing of a picture into polylines (needs opencv-python and numpy)
  _template/          starting point for a new drawing
  sorghum/            make_sorghum.py + reference_kaffir.png -> sorghum_sheet.svg
  maize/              make_maize.py + ref_*.png -> maize_sheet.svg
```

## New drawing

1. Copy `_template/` to `drawings/<name>/` and rename the script to `make_<name>.py`.
2. Put the reference pictures next to it as `ref_<part>.png`.
3. Edit `sheet()`, then run `python -B drawings/<name>/make_<name>.py` from the repository root.

Every script starts with the same two lines to find the shared code:

```python
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))           # drawings/ -> plotkit
from plotkit import Sheet, View, frame, catmull, dim_linear, balloon
from plotkit.trace import trace, length        # only when tracing a picture
```

Keep things that only one drawing uses (part lists, point lists, its random seed) in its own script. When a helper turns out to be useful for a second drawing, move it into `plotkit/` instead of copying it.

Requirements: Python 3, plus `opencv-python` and `numpy` for tracing. The Hershey font comes from [software/build_fonts.py](../software/build_fonts.py).
