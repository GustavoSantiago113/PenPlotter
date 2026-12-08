<div align="center">

# From a Broken 3D Printer to a Pen Plotter in 7 Weeks and US$ 35

<img width="400px" src="images/final1.jpg" alt="The finished pen plotter">&nbsp;<img width="400px" src="images/result_plot.jpg" alt="Sorghum panicle plotted as a technical drawing">

</div>

| | |
|---|---|
| **Base design** | [Writing Machine V2.0](https://cults3d.com/en/3d-model/gadget/writing-machine-v2-0-2d-pen-plotter) (Cults3D) |
| **Donor machine** | Anycubic Kobra Go |
| **Drawing area** | 160 × 180 mm (X × Y) |
| **Controller** | Arduino Uno + CNC Shield V3 + DRV8825 drivers, GRBL with servo support |
| **Time** | 2026-10-22 → 2026-12-06 (deadline 2026-12-12) |
| **Cost** | US$ 35.38 |

---

## 1. A box of parts and a deadline

The bed of my Anycubic Kobra Go broke. I took the printer apart, and I was left with a box of extrusions, wheels, belts, motors and a power supply. I also had a deadline: a trip on 2026-12-12. I gave myself seven weeks to turn that box into something useful, and I chose a pen plotter.

This is the result, plotting a sorghum panicle as a technical drawing:

![Watch the plotter drawing the sorghum panicle](images/result_plot.jpg)

https://github.com/user-attachments/assets/851f7920-b980-4ea4-91ba-a6eb221ed177

In this article you'll find:

- How I chose a design that reuses most of the printer
- What I salvaged, what I bought, and what it all cost
- The build, and every problem I found on the way (there were many, most of them with the servo)
- [svg2gcode.html](software/svg2gcode.html), a single web page that turns SVG, PDF and G-code files into plots over USB, with nothing to install
- My attempt to make the plotter write in my own handwriting, and why the final piece uses a different font
- What I learned and what I'd change

---

## 2. Why build it

When I took the Kobra apart, I had a pile of good parts: two V-slot extrusions, seven V-wheels, belts, pulleys, four stepper motors and a 24V power supply. Most of it was fine. Only the bed was broken.

The goal at the start was a machine that writes in **my own handwriting**. So I split the project into two tracks that ran at the same time:

- **P (Plotter):** design, parts, printing, electronics, assembly, calibration and software.
- **F (Font):** turn my handwriting into a font the plotter could use.

The font track didn't need any parts, so I could work on it while the parts were shipping or the printer was busy. Every phase had a checklist in [TODO.md](docs/TODO.md), dates in [TIMELINE.md](docs/TIMELINE.md), and notes in [BUILD_LOG.md](docs/BUILD_LOG.md). This article is written from those notes.

---

## 3. Choosing a design

I looked at three options:

1. **Rebuild the Kobra as a flatbed plotter.** It uses everything, but it means rebuilding the printer.
2. **LY Drawbot.** A CoreXY plotter with steel rods. It doesn't use the V-slot extrusions.
3. **Writing Machine V2.0.** A V-slot plotter that draws on A4.

The Writing Machine V2.0 won. It draws on A4, and it uses the same kind of parts the Kobra has: V-slot extrusions, V-wheels, GT2 belts and NEMA 17 motors. Also, to be honest, I couldn't remember how to put the printer back together, and I didn't want to find out.

I bought the design files for **US$ 6.05**. They come with a Fusion and a STEP model of the assembly, 11 STL files, and a version of GRBL that controls a servo for the pen. The designer also has two setup videos ([Part 1: assembly](https://www.youtube.com/watch?v=CW3tCkms7oM), [Part 2: software](https://www.youtube.com/watch?v=bhzCfIEzs0w)). Paying for the files saved me a lot of time with a tight deadline.

> The license doesn't allow sharing the model files, so they are not in this repository. Get them from the [Cults3D page](https://cults3d.com/en/3d-model/gadget/writing-machine-v2-0-2d-pen-plotter).

---

## 4. Salvage and shopping

<div align="center">
<img width="500px" src="images/printer_teardown.jpg" alt="Kobra Go parts laid out after the teardown">
</div>

This is what came from the Kobra:

| Part | Count | Condition |
|---|---|---|
| V-slot extrusions | 2 | Good |
| Delrin V-wheel kits (with spacers, washers, nuts and bolts) | 7 | Good |
| GT2 belt and pulley kits | 2 | Good |
| Idler pulleys | 2 | Good, but dented, not smooth like in the original BOM |
| NEMA 17 stepper motors (+ cables) | 2 of 4 | Good |
| 24V power supply + switch + cable | 1 | Good |
| Rubber feet | 4 | Good, may need cutting |
| Nuts and screws | many | Sorted into bags |

I did **not** reuse the Kobra's main board. Its stepper drivers are built into the board, and its HC32 chip can't easily run GRBL. Instead I bought an Arduino Uno, a CNC Shield V3 and DRV8825 drivers in one kit. I also bought a servo for the pen lifter and two 3 mm steel shafts for the pen holder. The full list, with links, is in [BOM.md](docs/BOM.md).

<div align="center">
<img width="500px" src="images/purchased.jpg" alt="The purchased parts">
</div>

| Item | Cost |
|---|---|
| Design files | US$ 6.05 |
| Electronics and parts (Arduino kit, servo, steel shafts) | US$ 18.43 |
| Filament (~190 g PLA) | US$ 3.00 |
| Correct 180° servo (see [section 7](#7-the-servo-saga)) | US$ 7.90 |
| **Total** | **US$ 35.38** |

The parts I reused from the Kobra would cost about **US$ 60** new.

**Lesson:** don't throw anything away until the project is finished. When I took the printer apart I threw away some small parts, including the springs. The design needs one, and I only had it because I had an old spring kit.

---

## 5. The build

### 5.1 3D printing

I printed all 11 parts in PLA: 0.2 mm layers, 3 walls, 20% gyroid infill. In total it was about **191 g of plastic and 6 h 40 min of printing**.

<div align="center">
<img width="500px" src="images/printed_parts.jpg" alt="The printed parts">
</div>

I printed the base plates first, to check that the extrusions fit before printing everything else. They didn't: the holes were too tight, and I had to sand the inside walls.

The bigger problem was the motor plates. The Kobra motors have a shorter shaft than the motors in the original design, so the belt didn't line up with the extrusion. I changed the parts in Fusion and printed them again: the top base plate, the X motor plate (3 mm smaller) and the X pulley plate (2 mm smaller).

### 5.2 Electronics and firmware

I flashed the GRBL firmware that came with the files onto the Arduino and tested everything on the bench before building the frame: power supply, Arduino, shield, both motors and the servo, controlled from Universal Gcode Sender (UGS).

<div align="center">
<img width="400px" src="images/schematic.png" alt="Wiring on the CNC shield">&nbsp;<img width="400px" src="images/bench.jpg" alt="Bench test">
</div>

The first problem: the newest version of UGS (2.1.27) didn't find the Arduino's port. An older version (2.1.19) worked. The second problem: the X motor didn't move, because the driver was bad. I replaced it with a spare.

### 5.3 Mechanical assembly

I built the Y axis first, then the X axis.

<div align="center">
<img width="270px" src="images/Y-axis.jpg" alt="Y axis">&nbsp;<img width="270px" src="images/X-axis.jpg" alt="X axis">&nbsp;<img width="270px" src="images/assembled.jpg" alt="Assembled plotter">
</div>

This is where using parts that are not in the designer's BOM costs time:

| Problem | Cause | Fix |
|---|---|---|
| The idler pulleys didn't fit | The Kobra idlers are a different shape | A heat-set M3 nut in the printed part and an M3×20 bolt |
| The X belt didn't line up with the extrusion | The plates were made for a different motor | Made the X motor plate 3 mm and the X pulley plate 2 mm smaller, and printed them again |
| The Y slider couldn't be fixed to the X axis | My M4 bolts were too big | Printed M3 T-nuts |
| The pen holder shaft fell through its holes | The holes were too big | Melted PLA into the lower hole |

One good surprise: the Kobra extrusions already had holes for fixing the plates, so I didn't need most of the T-nuts.

One bad surprise: when I mounted the pen lifter, I saw that the X extrusion was on the wrong side. I had to take the X axis apart and turn it around. The holes were no longer in the right places, so I printed more M3 T-nuts.

### 5.4 Wiring

I reused the Kobra's 24V power supply and its cable protector. The CNC Shield V3 accepts up to 36V and the DRV8825 up to 45V, so 24V is fine. The power supply runs on mains power, so the terminals are covered and it has a switch.

<div align="center">
<img width="500px" src="images/wired.jpg" alt="The wired plotter">
</div>

---

## 6. Calibration and the first plot

When I first powered it on, the axes moved much further than they should. Some things I had to learn:

- **Microstepping** is set with jumpers on the CNC shield (M0, M1 and M2 under each driver). I didn't know that at first.
- **Driver current.** I started with the driver current at 0.8 A, measured as the voltage between the driver's potentiometer and ground (Vref). The motors didn't run smoothly. At **0.55** both motors run smoothly.
- **Direction.** The Y axis was reversed, so every drawing came out mirrored. `$3=2` fixed it.
- **Drawing area.** The extrusions limit the area to **160 × 180 mm** (X × Y), set with the soft limits `$130/$131`.

The main GRBL settings:

```
$3=2          (invert the Y direction)
$100=160      (X steps/mm)
$101=160      (Y steps/mm)
$110=5000     (X max rate, mm/min)
$111=5000     (Y max rate, mm/min)
$120=700      (X acceleration, mm/s²)
$121=700      (Y acceleration, mm/s²)
```

In practice, the fastest speed that still gives clean lines is **F4000**.

The first real plot was on **2026-11-28**: "Hello World!" with a gel pen. The surface was uneven and the pen holder was still loose, because the nuts on the wheels were not tight, so the text came out bent. But it worked.

[![Watch the first plot](images/assembled.jpg)]

https://github.com/user-attachments/assets/fe32e174-0ed5-403d-97d8-9a628aa6830a

---

## 7. The servo saga

The motors and the frame gave me problems for a few days. The pen lifter gave me problems for two weeks. A small servo lifts the pen up and lets it down, and it was the hardest part of the project.

1. **The wrong servo.** I bought a 360° servo by mistake. A 360° servo doesn't go to an angle: it only turns at a speed. So "pen up" and "pen down" were timed moves: turn for 0.25 s, then stop (`M3 S150 G4 P0.25 M5`). Each move turned a slightly different amount, so the pen pressure changed across the page, and sometimes the arm flipped to the other side and swapped up and down.
2. **The wrong servo, again.** I ordered an SG90, which should be a 180° servo. The one that arrived was also a 360° servo. Back to timed moves.
3. **The right servo.** A real 180° servo arrived on 2026-12-01. Now each command goes to an angle and stays there: one `M3 S<angle>` for up and one for down, with a short pause (`G4 P0.4`) so the servo finishes before the plotter moves. There is no `M5` anymore: in this firmware `M5` cuts the servo signal, and a 180° servo goes limp and drops the pen.
4. **Too high.** Pen up at `S90` lifted the pen all the way up. It fell from too high, landed hard and left a small mark at the start of every line. Pen up is now `S150`, a few millimeters above the paper. Each file still ends with `M3 S90`, so the pen goes fully up when the plot is done.
5. **The burned servo.** One day the servo stopped moving. Pen down was `S250`, which in this firmware is a pulse shorter than the SG90 accepts, so the servo pushed against its own end stop every time the pen was down. I replaced it. Pen down is now `S230`, and I added a limit in the firmware (`RC_SERVO_MIN_PWM` in `spindle_control.c`): any value above S230 is treated as S230. No file or typo can push the servo past its range again.
6. **The pen must float.** The pen sometimes didn't touch the paper and sometimes hit it too hard. The cause: the servo was holding the pen tight, so any bump in the board changed the pressure. **The servo should only lift the pen, never push it down.** The pen has to slide freely in the holder and rest on the paper by its own weight. The calibration that works:
   1. Send `M3 S230` (pen down).
   2. Loosen the pen, let it rest on the paper by itself, and tighten the clamp.
   3. Send `M3 S150` (pen up) and check that the pen is 2–3 mm above the paper.
   4. Check that the servo arm doesn't touch the holder when the pen is down. If it does, move the servo horn up one spline.

   I also switched to a pen holder from another project, tightened the loose nuts on the wheels, and glued the shafts with hot glue. That stopped the pen holder from moving sideways.
7. **The flat surface.** The last problem was the board under the paper. I was using a cardboard book cover, and the right side of every plot came out wrong. A clipboard is much flatter and fixed most of it.

**Lesson:** check the servo type before you buy, and watch the full setup video before you start. The video showed how to set the pen height. I only watched it all after a week of guessing.

---

## 8. Software: from SVG to paper with one web page

The usual tool to turn drawings into G-code for a plotter is vpype. I wanted something simpler: drop a file, see a preview, plot it. So I built [software/svg2gcode.html](software/svg2gcode.html), a single web page that runs in the browser with nothing to install.

<div align="center">
<img width="500px" src="images/sc_software.jpg" alt="Square and circle plotted from the web page">
</div>

What it does:

- **Preview** of the drawing inside the 160 × 180 mm area, with pen-up moves shown as dashed lines, the size, and the time it will take.
- **Plots over USB** with Web Serial (Chrome and Edge): Connect, jog arrows, Set origin here, Pen up/down, Unlock, and a small GRBL console.
- A **Plot** button on each drawing, with a progress bar and the time left. **Pause** waits until the current line is finished and the pen is up. **Stop** stops the machine, unlocks GRBL and lifts the pen.
- Accepts **SVG**, **PDF** and **G-code** (`.nc`) files.
- **PDF text in a single-line font.** Write the text in Word or Google Docs, save as PDF, drop it in. The page reads every letter, its position and size, and draws it again with a single-line Hershey font. Drawings in the PDF stay as they are.

The workflow went from three programs to one page:

| Before (3 programs) | After (1 page) |
|---|---|
| 1. Make the drawing in Inkscape and convert the text to paths | 1. Open the page in Chrome/Edge, click Connect, pick the Arduino's port |
| 2. Drop the SVG in the converter and download the `.nc` file | 2. Lift the pen, jog to the front-left corner, click Set origin here |
| 3. In UGS, jog to the front-left corner, Reset Zero, open the file, Send | 3. Drop the SVG, PDF or `.nc` file and check the preview |
| | 4. Click Plot |

The same square and circle, plotted from UGS (left) and from the page (right). The page gave the better result:

<div align="center">
<img width="400px" src="images/sc_UGS.jpg" alt="Square and circle from UGS">&nbsp;<img width="400px" src="images/sc_software.jpg" alt="Square and circle from the web page">
</div>

### Built with Claude

I built the converter page, the test files and the sorghum drawing with Claude (Anthropic's AI assistant). It made building tools much faster: the converter went from an idea to a working page in a day, and features like the PDF import, Web Serial and the Stop fix took hours, not weeks. It was not perfect, though. The first G-code it gave me started the motors and then stopped everything, with only the pen moving. It also kept adding `M5` after pen moves, which this firmware doesn't need with a 180° servo (and which drops the pen). I still had to test everything on the machine and correct it.

### Pen tests

I made a test sheet with lines, text and fills at different speeds, and plotted it with different pens:

<div align="center">
<img width="270px" src="images/test1.jpg" alt="Pen test 1">&nbsp;<img width="270px" src="images/test2.jpg" alt="Pen test 2">&nbsp;<img width="270px" src="images/test3.jpg" alt="Pen test 3">
<br>
<img width="400px" src="images/test4_bic.jpg" alt="Pen test with a Bic pen">&nbsp;<img width="400px" src="images/test4_gel.jpg" alt="Pen test with a gel pen">
</div>

The Bic pen (left) gives more legible text. The gel pen (right) gives better color. Both work, but the gel pen makes the prettier plots.

---

## 9. The handwriting font, and why it didn't make the final piece

The plan was for the plotter to write in my handwriting. Here is how I made the font:

1. **Template.** I used a template from yourfonts.com with every letter, number and accent I needed (á à â ã é ê í ó ô õ ú ç).
2. **Writing.** I wrote each character in pencil first, then went over it with a pen.
3. **Scan.** A photo with my phone.
4. **Inkscape.** Trace Bitmap to turn the letters into vectors, then the SVG Font Editor to make one glyph per character.
5. **FontForge.** Set the letter spacing, word spacing and size, and export a `.ttf` file.

<div align="center">
<img width="400px" src="images/template_instructions.png" alt="Template instructions">&nbsp;<img width="400px" src="images/template_1.jpg" alt="Filled template">
</div>

The font installed and worked in Word. Then I plotted it, and every letter came out as **two lines around each stroke**.

> **Outline fonts vs. single-line fonts**
>
> A normal font file (`.ttf`, `.otf`) can only store **closed shapes**. The letter "l" is not a line: it is a thin rectangle. On a screen, the computer fills that shape with color. A plotter has no fill: it draws the edge of the shape, so you get the outline of each letter.
>
> ```
>  Outline font "l"      Single-line font "l"
>       ┌─┐                     │
>       │ │                     │
>       │ │                     │
>       └─┘                     │
>  pen goes around         pen draws once
> ```
>
> Plotters use **single-line** (single-stroke) fonts, like the **Hershey** fonts, where each stroke is one line. Trace Bitmap always makes outlines, so my font could never be single-line that way.

I compared the two on paper, and I liked the Hershey font better. So the final piece uses Hershey. My font still works for documents on the computer.

**How to do it right next time:** trace the letters with Centerline tracing, which follows the middle of each stroke, or draw the font as single lines from the start.

---

## 10. Results

A Lorem Ipsum paragraph in a Hershey font, written in Word, saved as PDF and plotted from the web page:

<div align="center">
<img width="500px" src="images/lorem.jpg" alt="Lorem ipsum paragraph in a Hershey font">
</div>

The final piece is a **sorghum panicle as a technical drawing**, with labels in a Hershey font. It took **32 minutes** to plot, which made it the reliability test too.

<div align="center">
<img width="500px" src="images/result_plot.jpg" alt="Sorghum panicle technical drawing">
</div>

[![Watch the sorghum plot](images/final2.jpg)](images/result_plot_small.mp4)

https://github.com/user-attachments/assets/851f7920-b980-4ea4-91ba-a6eb221ed177

During the long plot, the servo stopped in the middle. The cause was USB power: the computer was putting the USB port to sleep. Using a port on the back of the computer and turning off **USB selective suspend** in the Windows power settings fixed it.

<div align="center">
<img width="400px" src="images/final1.jpg" alt="The finished plotter">&nbsp;<img width="400px" src="images/final2.jpg" alt="The finished plotter, another angle">
</div>

---

## 11. Lessons and what I'd change

**Lessons**

- **Keep every part until the project is finished.** A spring I threw away almost cost me a re-order.
- **Learn how single-stroke fonts work before you make one.** I spent weeks on a font that the plotter can only draw as outlines.
- **Check the type of every part before you buy it.** Two wrong servos cost me about a week and US$ 7.90.
- **The pen must float.** The servo should only lift the pen. Gravity puts it down.
- **A flat drawing surface matters more than I thought.** Most of the bad lines at the end came from the board, not the machine.

**What I'd change**

- Use more of the Kobra: the main board, all four motors, and maybe the printer's own axes. I bought electronics that the printer already had in some form.
- Plan the parts better, so I don't have to order anything twice.

---

## 12. Project summary and files

| | |
|---|---|
| Total time spent | 45 days |
| Total cost | US$ 35.38 |
| Kobra parts reused | Extrusions, power supply, motors, nuts and screws, wheel kits, GT2 belts and pulleys, idler pulleys |
| Printed parts | 11 parts, ~191 g, ~6 h 40 min |
| Drawing area | 160 × 180 mm (X × Y) |
| Max reliable speed | F4000 |
| Best pen | Any of them work, but the gel pen gives the prettiest results |

### What's in this repository

| Folder | What it has |
|---|---|
| [software/](software/) | [svg2gcode.html](software/svg2gcode.html), the converter and plotter page, and the script that builds its single-line fonts |
| [gcode/](gcode/) | Test files: square and circle, "Hello World!", and the benchmark sheets for line art, text, hatch fills, pens and speeds |
| [drawings/](drawings/) | Technical drawings made from reference pictures, the shared `plotkit` helpers and a template for new ones |
| [font/](font/) | My handwriting font (FontForge project and `.ttf`) and the template |
| [docs/](docs/) | The project notes: [BUILD_LOG.md](docs/BUILD_LOG.md), [BOM.md](docs/BOM.md), [TIMELINE.md](docs/TIMELINE.md), [TODO.md](docs/TODO.md) |
| [images/](images/) | Photos and videos |

### Credits

- The **Writing Machine V2.0** design and its modified GRBL firmware, from [Cults3D](https://cults3d.com/en/3d-model/gadget/writing-machine-v2-0-2d-pen-plotter). Setup videos: [Part 1](https://www.youtube.com/watch?v=CW3tCkms7oM), [Part 2](https://www.youtube.com/watch?v=bhzCfIEzs0w).
- The **Hershey** fonts, by Allen V. Hershey, and the EMS fonts used by Inkscape's Hershey Text extension.
- [MuPDF](https://mupdf.com/), which the converter page uses to read PDFs in the browser.

### License

The code in this repository is under the [LICENSE](LICENSE) file. The Writing Machine V2.0 model files are not included, because their license doesn't allow sharing them.
