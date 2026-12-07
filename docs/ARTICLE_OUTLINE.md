# Article Outline

This outline is for the article that will replace [README.md](../README.md). It is built from [BUILD_LOG.md](BUILD_LOG.md), [TODO.md](TODO.md), [BOM.md](BOM.md) and [TIMELINE.md](TIMELINE.md).

**Readers:** makers who have an old 3D printer and want to build something with it. They know what a stepper motor and G-code are, but they have not built a plotter.

**Story line:** A broken 3D printer becomes a pen plotter in 7 weeks, for about US$ 35. The plan was for it to write in my handwriting. In the end the handwriting font was dropped and the machine writes with a Hershey font. That change is part of the story, not something to hide.

---

## 0. Title and header

- Title: "From a Broken 3D Printer to a Pen Plotter in 7 Weeks and US$ 35"
- Hero image: [final1.jpg](../images/final1.jpg) (the machine) next to [result_plot.jpg](../images/result_plot.jpg) (the sorghum drawing)
- Quick facts box:

| | |
|---|---|
| Base design | Writing Machine V2.0 (Cults3D) |
| Donor machine | Anycubic Kobra Go |
| Drawing area | 160 × 180 mm (X × Y) |
| Controller | Arduino Uno + CNC Shield V3 + DRV8825, GRBL with servo support |
| Time | 2026-10-22 → 2026-12-06 (deadline 2026-12-12) |
| Cost | ~US$ 35 (see section 4) |

## 1. Hook

- One short paragraph: the Kobra Go's bed broke, and I had a box of parts and a deadline.
- Embed the short video: [result_plot.mp4](../images/result_plot_small.mp4)
- Say what the reader gets: the build, the problems, a browser tool that plots SVG and PDF files with no install, and the lessons.

## 2. Why build it

- The broken printer and the pile of parts.
- The goal at the start: a machine that writes in my own handwriting.
- The deadline: 2026-12-12 due to an upcoming trip, and the plan in two tracks (Plotter and Font), so the font could move forward while parts were shipping or printing.

## 3. Choosing a design

- The three options:
  1. Rebuild the Kobra as a flatbed plotter
  2. LY Drawbot (CoreXY with rods)
  3. Writing Machine V2.0 (V-slot)
- Why V2.0 won: A4 drawing area, reuses the Kobra extrusions, wheels, belts and motors, and I couldn't remember (and was lazy) how to put the printer back together.
- Buying the files (US$ 6.05) to save time. Note: the license does not allow sharing the STL files, so link to the Cults3D page.

## 4. Salvage and shopping

- Photo: [printer_teardown.jpg](../images/printer_teardown.jpg)
- Table of what came from the Kobra (from the P1 inventory): extrusions, 7 V-wheels, belts and pulleys, idlers, 2 of the 4 motors, 24V power supply.
- Why the Kobra board was not reused: built-in drivers and the HC32 chip can't easily run GRBL.
- What I bought: Arduino Uno + CNC Shield + DRV8825 kit, servo, 3 mm steel shafts. Photo: [purchased.jpg](../images/purchased.jpg)
- **Cost table:**

| Item | Cost |
|---|---|
| Design files | US$ 6.05 |
| Electronics and parts | US$ 18.43 |
| Filament (~190 g PLA) | US$ 3.00 |
| Correct 180° servo (P6) | US$ 7.90 |
| **Total** | **~US$ 35.38** |

- Lesson: don't throw anything away until the project is finished (the lost printer spring).

## 5. The build

### 5.1 3D printing
- Settings: PLA, 0.2 mm layers, 3 walls, 20% gyroid infill.
- 11 parts, about 190 g and ~6 h 40 min of printing (sum of the print log).
- Photo: [printed_parts.jpg](../images/printed_parts.jpg)
- Problems: the profiles did not fit the base plates (sanded), and the motor plates had to be redesigned in Fusion so the belt lines up with the Kobra motor.

### 5.2 Electronics and firmware
- Flash GRBL, set the DRV8825 current (Vref), bench test with UGS.
- Photos: [schematic.png](../images/schematic.png), [bench.jpg](../images/bench.jpg)
- Problems: the newest UGS did not see the port (used 2.1.19).

### 5.3 Mechanical assembly
- Y axis, then X axis. Photos: [Y-axis.jpg](../images/Y-axis.jpg), [X-axis.jpg](../images/X-axis.jpg), [assembled.jpg](../images/assembled.jpg)
- What happens when the parts don't come from the original BOM: Kobra idlers needed a heat-set nut and an M3 bolt, the X plates were cut by 3 mm and 2 mm, printed M3 T-nuts.
- The X extrusion was mounted the wrong way round and had to be taken apart.

### 5.4 Wiring
- Reused the Kobra 24V supply and cable protector. Photo: [wired.jpg](../images/wired.jpg)
- Mains safety: covered terminals and a switch.

## 6. Calibration and the first plot

- Microstepping jumpers, steps/mm, direction (`$3=2` to fix the mirrored drawings), area set by `$130/$131`.
- Current from potentiometer to ground went down from 0.8 to 0.55 for smooth motion.
- Short GRBL settings block (final values).
- First plot on 2026-11-28: "Hello World!". Video: [first_plot.mp4](../images/first_plot.mp4). The pen holder was still wobble due to unevenes and loose wheel drive nuts.

## 7. The servo saga (its own section, it is the best story)

A timeline of the pen lifter, told as a short list or a table:

1. Bought a 360° servo by mistake. It only controls speed, so pen up/down were timed moves (`M3 S… G4 P… M5`) that turned a different amount every time.
2. Ordered an SG90 (180°). The one that arrived was also a 360° servo.
3. The right 180° servo arrived on 2026-12-01: one `M3 S<angle>` each, and no `M5`, because it cuts the signal and the pen drops.
4. Pen up at `S90` dropped the pen from too high and left marks. Changed to `S150`.
5. The servo burned: `S250` was below the SG90 pulse range and it kept pushing against its end stop. Replaced it, pen down is now `S230`, and the firmware now caps everything above S230.
6. The real fix for the pen pressure: the servo should only lift the pen, never push it down. Let the pen rest on the paper by its own weight (the 4-step calibration from P7). Another change was using a pen holder from another project, tight the loose wheel drive nuts and glue the shafts with hot glue, fixing the horizontal move of the pen holder.
7. Last fix: the uneven drawing board. A clipboard worked better than the cardboard.

- Lesson: check the servo type before you buy, and read the full setup video before you start.

## 8. Software: from SVG to paper with one web page

- Why not vpype: I wanted to drop a file and get G-code.
- [software/svg2gcode.html](../software/svg2gcode.html): a single web page with nothing to install.
  - Preview inside the 160 × 180 mm area, with time and size
  - Plots over USB with Web Serial (Chrome/Edge): Connect, jog, Set origin, Pen up/down, console, Plot with progress, Pause, Stop
  - Accepts SVG, PDF and `.nc` files
  - PDF text is drawn again with a single-line Hershey font
- Before and after, workflow with 3 programs vs. 1 page (the two workflow blocks from the log).
- Photos: UGS vs. page, [sc_UGS.jpg](../images/sc_UGS.jpg) vs. [sc_software.jpg](../images/sc_software.jpg)
- Built with Claude. Say what worked (fast tool building) and what didn't (it kept adding `M5`, and the first G-code it gave me stopped the machine).
- **Pen tests:** photos [test1.jpg](../images/test1.jpg) to [test4_gel.jpg](../images/test4_gel.jpg). Result: the Bic is more legible, the gel pen has better color.

## 9. The handwriting font (and why it didn't make the final piece)

- Process: template from yourfonts.com → write with pencil, then pen → phone scan → Inkscape (Trace Bitmap, SVG Font Editor) → FontForge → `.ttf`
- Photos: [template_instructions.png](../images/template_instructions.png), [template_1.jpg](../images/template_1.jpg)
- The problem: a `.ttf` can only store closed shapes, so every letter is an outline and the plotter draws two lines around each stroke.
- Explain single-stroke (Hershey) fonts vs. outline fonts in a short box, with a small diagram if possible.
- Decision: the final piece uses Hershey. The font still works in documents.
- How to do it right next time: Centerline tracing, or draw the font as single lines from the start.

## 10. Results

- Lorem ipsum in Hershey: [lorem.jpg](../images/lorem.jpg)
- The final piece: a sorghum panicle as a technical drawing, with Hershey labels. 32 minutes long. Photo [result_plot.jpg](../images/result_plot.jpg) and video [result_plot.mp4](../images/_result_plot_small.mp4)
- The reliability problem: the servo stopped in the middle of the plot because of USB power. Fixed by using a back USB port and turning off USB selective suspend.
- Glamour shots: [final1.jpg](../images/final1.jpg), [final2.jpg](../images/final2.jpg)

## 11. Lessons, what I'd change

- **Lessons**
  - Keep every part until the end.
  - Learn how single-stroke fonts work before making one.
  - Check each part type (the servo) before buying.
  - The pen must float: the servo only lifts it.
  - A flat drawing surface matters more than I thought.
- **What I'd change:** use more of the Kobra (the board, all 4 motors, the axes), fewer re-orders.

## 12. Project summary and files

- Project summary table:

| | |
|---|---|
| Total time spent | 45 days |
| Total cost | US$ 35.38 |
| Kobra parts reused | Extrusion, power source, motors, nuts and screws, wheel kit, GT2 belt and pulley, Idler pulley |
| Total print time / filament used | 11 parts, ~191 g, ~6 h 40 min |
| Drawing area achieved | 180 x 160 mm (Y x X) |
| Max reliable speed | F4000 |
| Best pen | Any of them, but the gel generate more beautiful results |

- Repository map: `software/`, `gcode/`, `drawings/sorghum/`, `font/`, `docs/`
- Links to the detailed docs: [BUILD_LOG.md](BUILD_LOG.md), [BOM.md](BOM.md), [TIMELINE.md](TIMELINE.md), [TODO.md](TODO.md)
- Credits: the Writing Machine V2.0 designer (Cults3D) and the setup videos ([Part 1](https://www.youtube.com/watch?v=CW3tCkms7oM), [Part 2](https://www.youtube.com/watch?v=bhzCfIEzs0w)).
- License: the code in this repo is under [LICENSE](../LICENSE); the model files are not included.

---

## Before writing the draft

- [X] Fill in the **Project summary** table in BUILD_LOG.md: total time, total cost, parts reused, print time and filament, area, max reliable speed, best pen.
- [X] Fill in the **Totals** table in BOM.md, and check whether the burned servo replacement cost anything.
- [X] Add the final GRBL `$$` values. The log only has the first bench values (`$110=5000` etc.), not the calibrated ones. -> those are the real values
- [X] Decide which video plays at the top of the README (GitHub needs videos uploaded through the web editor or linked; a `<video>` tag with a relative path will not play). -> files compressed.
- [X] Decide what to say about using Claude to build the software. -> Say the truth, obviously
