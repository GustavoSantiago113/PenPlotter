# To-Do List

The phases match [TIMELINE.md](TIMELINE.md). After each phase, write it up in [BUILD_LOG.md](BUILD_LOG.md).

**Two tracks run at the same time:** **P** = Plotter, **F** = Font. Work on the font while the printer is busy or while you wait for parts to arrive.

---

## P0 — Planning & sourcing
- [x] Choose a design: Writing Machine V2.0 (A4, V-slot, reuses Kobra parts)
- [x] Check that the Kobra extrusion lengths work
- [x] Buy and download the model files (STL, STEP, F3D, GRBL firmware)
- [X] Read all the documentation in the files: BOM, assembly instructions, wiring diagram
- [X] Fill in [BOM.md](BOM.md): mark each part as have or buy, and check every link
- [X] **Order all the 🛒 parts** (by Oct 26)
- [X] Write down the expected delivery dates in TIMELINE.md

## P1 — Teardown inventory & salvage
- [X] Lay out all the Kobra parts and photograph them (for the article)
- [X] Count: motors, extrusions (measure them), V-wheels, eccentric spacers, pulleys, idlers, belts (measure them), T-nuts, screws by size, endstops
- [X] Check the condition: wheels (no flat spots), belts (no frayed teeth), motors turn smoothly
- [X] Label the motor cables
- [X] Sort the screws into bags or a box
- [X] Update the BOM status column

## P2 — 3D printing
- [X] List every STL with its quantity and estimated print time
- [X] Choose a material (PETG for stiffness, or PLA) and settings (walls, infill)
- [X] Print a test part and check that it fits the extrusions and wheels
- [X] Print all the structural parts
- [X] Print the pen holder and pen lifter (the V2 lifter is said to be fiddly, so be ready to change it)
- [X] Clean up the parts: remove supports, clear the holes, check the inserts and nuts

## P3 — Electronics bench test & firmware
- [X] Install the Arduino IDE
- [X] Flash the GRBL firmware included with the model files
- [X] Mount the Arduino and shield (with a printed case if there is one)
- [X] Mount the DRV8825s on the CNC shield **in the correct direction**, with heatsinks
- [X] Set the DRV8825 current limit (Vref = current ÷ 2). Start low and raise it if the motors skip steps
- [X] Bench test: power + Uno + shield + 2 motors + servo, jogging from Universal Gcode Sender (UGS)
- [X] Check the servo moves for pen up and pen down
- [X] Write down all the GRBL settings (`$$`) in BUILD_LOG.md

## P4 — Mechanical assembly
- [X] Y-Axis
- [X] X-Axis
- [X] Mount the pen holder and lifter on the carriage
- [X] Arduino and powering housing

## P5 — Wiring & integration
- [X] Route the motor and servo cables with no snag points
- [X] Power safety: covered terminals and secured cables
- [X] Power on and jog: check the direction of each axis (`$3` setting)

## P6 — Calibration & first plot 🎯
- [X] Calibrate steps/mm for X and Y (`$100`, `$101`). Command 100 mm, measure the result, correct the value
- [X] Set the maximum speed and acceleration (`$110/$111`, `$120/$121`)
- [X] Set the soft limits and travel to the A4 area (`$130/$131`)
- [X] Fine-tune the pen-up and pen-down positions and the pause after a pen move
- [X] Plot a square and a circle, and check the size, squareness and backlash
- [X] **First real drawing** 📸

## P7 — Software pipeline
- [X] Install Inkscape
- [X] Build an SVG → G-code converter instead of vpype: [software/svg2gcode.html](../software/svg2gcode.html) (drop SVGs, preview, download G-code)
- [X] Set the machine profile in the converter: 160 × 180 mm area, pen-up/down commands, feed rate
- [X] Workflow: SVG → svg2gcode.html → `.nc` → UGS (Reset Zero at the front-left corner, then Send)
- [X] When the SG90 arrives, update the pen-up/down commands in the converter (no `M5` after pen up)
- [X] Test plots: line art, text in a Hershey font, a hatched fill: `gcode/benchmark/bench_1_line_art.nc`, `bench_2_text.nc`, `bench_3_hatch.nc` (made by `gcode/benchmark.py`)
- [X] Test different pens and speeds and write down the best combinations: `gcode/benchmark/bench_4_pens_speeds.nc`, one sheet per pen, results in the "Pen tests" table in BUILD_LOG.md

## P8 — One-tool pipeline (drop UGS)
Goal: plot straight from [software/svg2gcode.html](../software/svg2gcode.html), with no separate G-code file and no UGS.
- [X] Add a **Plotter** panel to the page: Connect over USB (Web Serial, Chrome/Edge), jog arrows, Set origin here, Pen up/down, Unlock, GRBL console
- [X] **Plot** button on each drawing: streams the G-code to GRBL with a progress bar, time left, Pause (after the current line, pen up) and Stop
- [ ] Test on the machine: Connect (close UGS first), jog, Set origin, Pen up/down, `$$` in the console
- [ ] Plot the square and circle from the page and compare it with the UGS plot
- [ ] Test Pause → Resume in the middle of a plot, and Stop (then Pen up)
- [ ] Plot one long benchmark (`bench_3_hatch`) from the page with no errors
- [X] Drop a **PDF** to plot its text: each page is converted to SVG in the browser (MuPDF), letters as outlines. Write the text in Word/Docs with my font → Save as PDF → drop it
- [ ] Plot a PDF paragraph in my font with "Real size from the SVG" and check that the size matches the document
- [ ] Add the missing á, ç, ã glyphs to the font (they're not in `font/test.ttf`), then generate the .ttf again
- [ ] Write the results in BUILD_LOG.md (P8) and update the workflow
- [ ] Maybe: a text box in the page that writes with my font directly, with no PDF step

## F1 — Font: template
- [X] Decide on the characters: A–Z, a–z, 0–9, accents (á à â ã é ê í ó ô õ ú ç), punctuation
- [X] Make a grid template with a baseline, x-height and cap height
- [X] Print it

## F2 — Font: handwriting & scan
- [X] Fill in the template
- [X] Scan at 600 dpi

## F3 — Font: set up the SVG font in Inkscape
- [X] Import the scans into Inkscape (File > Import, tick **Embed**)
- [X] Outline the letters and convert to SVG: Path > Trace Bitmap → delete the original image → Path > Break Apart → clean up with the node tool → join multi-part letters (i, j, !, ?, accents)
- [X] Normalize the size and baseline across all letters (before getting curves)
- [X] Open **Text > SVG Font Editor** (or File > New from Template > Typography Canvas)
- [X] Click **New** to create the font and give it a family name
- [X] Glyphs tab: **Add Glyph** for each character, name it, and type the character in **Matching String** (e.g. `A`)
  - [X] Uppercase
  - [X] Lowercase
  - [X] Numbers, accents, punctuation
- [X] For each glyph: select the letter on the canvas, select its row in the glyph list, click **Get curves from selection**

## F4 — Font: export to an installable format (.ttf)
- [X] Save the project as **Inkscape SVG**
- [X] **FontForge:** import the SVG, set the metrics (letter widths, ascent/descent) and kerning
- [X] Generate a **.ttf** (or .otf) font file
- [X] Double-click the .ttf to install it, then test it in a word processor

## F5 — Font: plotter integration
- [ ] Plot a test paragraph in my font
- [ ] Fix letters that look wrong (size, joins, spacing)
- [ ] Plot again until I'm happy with it

## P9 — Final testing & showcase ✅
- [ ] Long reliability test: a plot of 30 minutes or more on an A4 page - A plot of a sorghum panicle as a technical drawing, with the writing using my letter.
- [ ] Fix any problems (slipping belt, loose screws, servo jitter)
- [ ] Final photos and a timelapse video for the article

## P10 — Article
- [ ] Keep BUILD_LOG.md up to date after every phase
- [ ] Collect photos and videos in a single folder
- [ ] Write an outline from the log
- [ ] Write a first draft, then edit and publish
