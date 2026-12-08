"""plotkit: shared helpers for the pen-plotter drawings in drawings/<name>/.

    sheet     Sheet (strokes -> SVG), Hershey text, frame/title block, View (reference px -> sheet mm), W, H
    geometry  ellipse, dashed, catmull, hatch_poly, inside, offset_closed, clipping, resample, capsule
    annotate  centerline, arrow, dim_linear, leader, balloon
    trace     centre-line tracing of a reference picture into polylines (needs opencv-python, numpy)

A drawing script imports it with:

    import sys; from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # drawings/
    from plotkit import Sheet, frame, ...
    from plotkit.trace import trace, length        # only when tracing a picture
"""
from .annotate import CENTER, arrow, balloon, centerline, dim_linear, leader
from .geometry import (capsule, catmull, clip_in, clip_out, dashed, ellipse, hatch_poly, inside, offset_closed,
                       resample, runs_outside)
from .sheet import BORDER, CAP, H, TB_TOP, W, Sheet, View, frame, text_width
