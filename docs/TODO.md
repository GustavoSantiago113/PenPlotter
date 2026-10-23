# To-Do List

The phases match [TIMELINE.md](TIMELINE.md). After each phase, write it up in [BUILD_LOG.md](BUILD_LOG.md).

**Two tracks run at the same time:** **P** = Plotter, **F** = Font. Work on the font while the printer is busy or while you wait for parts to arrive.

---

## P0 — Planning & sourcing
- [x] Choose a design: Writing Machine V2.0 (A4, V-slot, reuses Kobra parts)
- [x] Check that the Kobra extrusion lengths work
- [ ] Buy and download the model files (STL, STEP, F3D, GRBL firmware)
- [ ] Read all the documentation in the files: BOM, assembly instructions, wiring diagram
- [ ] Fill in [BOM.md](BOM.md): mark each part as have or buy, and check every link
- [ ] **Order all the 🛒 parts** (by Oct 26)
- [ ] Write down the expected delivery dates in TIMELINE.md

## P1 — Teardown inventory & salvage
- [ ] Lay out all the Kobra parts and photograph them (for the article)
- [ ] Count: motors, extrusions (measure them), V-wheels, eccentric spacers, pulleys, idlers, belts (measure them), T-nuts, screws by size, endstops
- [ ] Check the condition: wheels (no flat spots), belts (no frayed teeth), motors turn smoothly
- [ ] Label the motor cables
- [ ] Sort the screws into bags or a box
- [ ] Update the BOM status column

## P2 — 3D printing
- [ ] List every STL with its quantity and estimated print time
- [ ] Choose a material (PETG for stiffness, or PLA) and settings (walls, infill)
- [ ] Print a test part and check that it fits the extrusions and wheels
- [ ] Print all the structural parts
- [ ] Print the pen holder and pen lifter (the V2 lifter is said to be fiddly, so be ready to change it)
- [ ] Clean up the parts: remove supports, clear the holes, check the inserts and nuts

## P3 — Electronics bench test & firmware
- [ ] Install the Arduino IDE
- [ ] Flash the GRBL firmware included with the model files
- [ ] Mount the DRV8825s on the CNC shield **in the correct direction**, with heatsinks
- [ ] Set the microstepping jumpers (follow the model's instructions; 1/16 or 1/32 is typical)
- [ ] Set the DRV8825 current limit (Vref = current ÷ 2). Start low and raise it if the motors skip steps
- [ ] Bench test: power + Uno + shield + 2 motors + servo, jogging from Universal Gcode Sender (UGS)
- [ ] Check the servo moves for pen up and pen down
- [ ] Write down all the GRBL settings (`$$`) in BUILD_LOG.md

## P4 — Mechanical assembly
- [ ] Build the frame from the 2040 and 2020 profiles and check it's square
- [ ] Mount the V-wheels and adjust the eccentric spacers (no wobble, no binding)
- [ ] Mount the motors, pulleys and idlers
- [ ] Fit and tension the belts
- [ ] Mount the pen holder and lifter on the carriage
- [ ] Move each axis by hand. It should be smooth across the whole travel
- [ ] Fit the rubber feet

## P5 — Wiring & integration
- [ ] Mount the Arduino and shield (with a printed case if there is one)
- [ ] Route the motor and servo cables with no snag points
- [ ] Optional: wire the endstops, keeping them **away from the motor wires** to avoid false triggers
- [ ] Power safety: covered terminals and secured cables
- [ ] Power on and jog: check the direction of each axis (`$3` setting)

## P6 — Calibration & first plot 🎯
- [ ] Calibrate steps/mm for X and Y (`$100`, `$101`). Command 100 mm, measure the result, correct the value
- [ ] Set the maximum speed and acceleration (`$110/$111`, `$120/$121`)
- [ ] Set the soft limits and travel to the A4 area (`$130/$131`)
- [ ] Fine-tune the pen-up and pen-down positions and the pause after a pen move
- [ ] Optional: set up homing (`$22`)
- [ ] Plot a 100 mm square and a circle, and check the size, squareness and backlash
- [ ] **First real drawing** 📸

## P7 — Software pipeline
- [ ] Install Inkscape
- [ ] Install vpype + vpype-gcode (Python)
- [ ] Write a vpype G-code profile for this machine (servo pen-up/down commands, feed rates, A4 origin)
- [ ] Workflow: SVG → vpype (`linemerge`, `linesort`, `layout a4`) → G-code → UGS
- [ ] Test plots: line art, text in a Hershey font, a hatched fill
- [ ] Test different pens and speeds, and write down the best combinations

## F1 — Font: template
- [ ] Decide on the characters: A–Z, a–z, 0–9, accents (á à â ã é ê í ó ô õ ú ç), punctuation
- [ ] Make a grid template with a baseline, x-height and cap height
- [ ] Print it

## F2 — Font: handwriting & scan
- [ ] Fill in the template with the plotter pen (or a similar one), writing **2–3 versions of each letter**
- [ ] Write a few sample words too, to see how letters join and how they're spaced
- [ ] Scan at 600 dpi

## F3 — Font: vectorizing (single-stroke)
- [ ] Import the scans into Inkscape
- [ ] Trace the **centerline** of each letter as an open path (no outlines)
- [ ] Lowercase
- [ ] Uppercase
- [ ] Numbers, accents, punctuation
- [ ] Normalize the size and baseline across all letters

## F4 — Font: build the stroke font
- [ ] Build the SVG font (Inkscape Hershey Text with a custom font, or the Stroke Font Creator extension)
- [ ] Set the width and spacing of each letter
- [ ] Optional: a script that chooses a random version of each letter so text looks more natural

## F5 — Font: plotter integration
- [ ] Plot a test paragraph in my font
- [ ] Fix letters that look wrong (size, joins, spacing)
- [ ] Plot again until I'm happy with it

## P8 — Final testing & showcase ✅
- [ ] Long reliability test: a plot of 30 minutes or more
- [ ] Fix any problems (slipping belt, loose screws, servo jitter)
- [ ] Final piece: an A4 page written in my handwriting font 📸🎥
- [ ] Final photos and a timelapse video for the article

## P9 — Article
- [ ] Keep BUILD_LOG.md up to date after every phase
- [ ] Collect photos and videos in a single folder
- [ ] Write an outline from the log
- [ ] Write a first draft, then edit and publish
