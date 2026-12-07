# Build Log

---

## Article outline

1. **Hook:** A broken 3D printer becomes a robot that writes in my handwriting
2. **Why:** The Kobra Go's bed broke, I had a pile of parts and a deadline (Dec 12)
3. **Choosing a design:** rebuilding the Kobra as a plotter vs. the LY Drawbot vs. the Writing Machine V2.0, and why V2.0 won (A4, reuses V-slot parts, I couldn't remember how to put the printer back together)
4. **Salvage:** what I reused and what I bought (cost comparison table)
5. **Build:** printing → electronics → assembly → wiring
6. **Calibration and first plot**
7. **The font:** why a plotter needs a single-stroke font, and my process
8. **Results:** the final piece
9. **Lessons, what I'd change, what's next**

---

## Project summary (fill in at the end)

| | |
|---|---|
| Total time spent | 45 days |
| Total cost | US$ 35.38 |
| Kobra parts reused | Extrusion, power source, motors, nuts and screws, wheel kit, GT2 belt and pulley, Idler pulley |
| Total print time / filament used | 11 parts, ~191 g, ~6 h 40 min |
| Drawing area achieved | 180 x 160 mm (Y x X) |
| Max reliable speed | F4000 |
| Best pen | Any of them, but the gel generate more beautiful results |

---

<!-- Copy this template for every phase -->

## P0 — Planning & sourcing

**Dates:** 2026-10-22 → 2026-10-24 &nbsp;&nbsp; **Time spent:** 3 days &nbsp;&nbsp; **Cost this phase: US$ 6.05 + US$ 18.43**

**Goal:** Decide what will be done, what design will be chosen, where to find the parts, what macthes with P1 phase and writing the BOM.

**What I did:**
- 2026-10-22: Wrote the plan. Looked at three options: rebuilding the Kobra as a flatbed plotter, the LY Drawbot (CoreXY with rods), and the Writing Machine V2.0 (V-slot). Chose V2.0 because it plots A4 and reuses the Kobra's extrusions, wheels, belts and motors, and because I couldn't remember how to put the printer back together.
- 2026-10-23: I bought the files and documents from the source: https://cults3d.com/en/3d-model/gadget/writing-machine-v2-0-2d-pen-plotter. It cost me US$ 6.05. Since it has a non-distribution license, I can't share it here. Finished the BOM.
- 2026-10-24: Parts bought, total: US$ 18.43. Expected delivery date is 10-29-2026.
- 10/26/2026: The purchased parts arrived.

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| Lost 3D printer spring | I was dumb enough to throw away before starting the project | Luckily I had a spring kit wiht one of compatible size |

**Decisions & why:**
- I bought it because it would be way easier and faster (due to the December deadline)

**Numbers / settings:**
- In the source came:
  - a Fusion and a STEP file showing where everything goes.
  - a grbl library for the arduino and motors.
  - 11 stl files to be printed.

**Photos / videos:**
- Part 1 teaching how to assemble: https://www.youtube.com/watch?v=CW3tCkms7oM
- Part 2 teaching how to set the software: https://www.youtube.com/watch?v=bhzCfIEzs0w&t=168s
- Parts BOM: https://docs.google.com/spreadsheets/d/1K6GGZx7ZxFlsE_SG4vm4hw3O7Y4HbJr1x2MOWS65IPo/edit?gid=0#gid=0

<img width = "500px" src="../images/purchased.jpg">

**What I learned:**
- I had springs from the 3D printer, but when I disassembled, I throwed some parts away, losing the springs. Never throw away thing before the end of the project.

---

## P1 — Teardown inventory & salvage

**Dates:** 10/23/2026 → 10/23/2026 &nbsp;&nbsp; **Time spent:** 1 day &nbsp;&nbsp; **Cost this phase:** US$ 0

**Goal:** Disassemble the old Anycubic Kobra Go and check what I have and what is still working. Label and identify each part.

**What I did:**
- 10/23/2026: Every item in the to-do list.

**Inventory result:**
| Part | Count | Condition |
|---|---|---|
| V-slot extrusions | 2 | Good |
| Rubber feet set | 4 | Probably will need to be cut |
| Delrin V-wheel kit | 7 | Good |
| Spacer, washer, nut and bolts for the v-wheel | 7 | Good, maybe will need only 1 M5x45 |
| GT2 Belt and pulley kits | 2 | Good |
| Idler pulley | 2 | Good, but they are dented, not  smooth as in the original BOM |
| Stepper motor + jumper wires | 2 | Good |
| Power supply + switch + cable | 1 | Good |

**Photos / videos:**

<img width = "500px" src="../images/printer_teardown.jpg">

---

## P2 — 3D printing

**Dates:** 10/24/2026 → 10/25/2026 &nbsp;&nbsp; **Time spent:** 2 days &nbsp;&nbsp; **Cost this phase:** US$ 3.00 with filament

**Goal:** List the parts to be printed, how long they will take, the settings, how much they will consume of plastic, and print them.

**What I did:**
- 10/24/2026: Listed every STL file, with the following configurations: 20% Infill - Gyroid, 3 walls, 0.2mm height, 250mms/ wall speed. Printed in PLA.
- 10/25/2026: Printed the Base Plates and checked if the profiles would go through. After checking, printed all the structural parts; it is still missing to print the pen-related parts and the T-nuts.
- 10/26/2026: Printed the pen and T-nuts parts. Maybe I will need a stronger sprint to hold the pen clips and maybe the X motor plate will need to be reduced to allow the belt to be aligned with the motor, just like in the plates.

**Print log:**
| Part | Qty | Amount of Plastic | Print time | Result / reprint? |
|---|---|---|---|---|
| Arduino Plate | 1 | 16g | 24 minutes | Good, a little bit bended because I took too early from the plate |
| Base Plate Bottom | 1 | 37g | 1h 16 minutes | Good |
| Base Plate Top | 1 | 41g | 1h 25 minutes | Had to be re-modeled to fit the current motor |
| Clip 1 | 1 | 8g | 20 minutes | Good |
| Clip 2 | 1 | 7g | 17 minutes | Good |
| Intersection top | 1 | 21g | 44 minutes | Good |
| Intersection Bottom | 1 | 20g | 40 minutes | Good |
| Pen holder base plate | 1 | 14g | 34 minutes | Good |
| Pen holder Z plate | 1 | 10g | 23 minutes | Good |
| X motor plate | 1 | 11g | 25 minutes | Good, maybe will be need to be re-done |
| X pulley plate | 1 | 6g | 14 minutes | Good |

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| The profiles did not go through the Base plates | They were too tight | Sand the inner walls of th base plate |
| The motor axis was not long enough to make the bet run through the profile when installed in the plate | The plate motor support was too long | Re-modeled to reduce the motor support lenght |

**Photos / videos:**

<img width = "500px" src="../images/printed_parts.jpg">

---

## P3 — Electronics bench test & firmware

**Dates:** 10/29/2026 → 11/06/2026 &nbsp;&nbsp; **Time spent:** 2 days (I was absent of town on the other days) &nbsp;&nbsp; **Cost this phase:** US$ 0

**Goal:** Test the movement of the motors in a bench 

**What I did:**
- 10/29/2026: Downloaded Arduino Uno, flashed the gbrl firmware on the Arduino and downloaded UGS.
- 11/06/2026: Wired all the Arduino Uno shield, power supply and shield to motor wires. I setup the GBRL and tested all the motors on the bench, without assembing the structure. The servo is moving up and down but still doing it randomly, this will be solved during the calibration step.

**Settings:**
| Item | Value |
|---|---|
| Firmware / version | GBRL from 2015 and USG version 2.1.19 |
| Vref X / Y | 0.8A |
| Supply voltage | 24V |
| Servo pen-up / pen-down command | Macros below |

**GRBL `$$` dump:**
```
$100	160.000	X-axis travel resolution
$101	160.000	Y-axis travel resolution
$102	250.000	Z-axis travel resolution
$110	5000.000	X-axis maximum rate
$111	5000.000	Y-axis maximum rate
$112	5000.000	Z-axis maximum rate
$120	700.000	X-axis acceleration
$121	700.000	Y-axis acceleration
$122	100.000	Z-axis acceleration

```

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| UGS not connecting to the port | The most recent version (2.1.27) was not detecting the ports | Downloaded an old one (2.1.19) |
| Motor from the X axis was not working | Driver was not sending signal | Changed the driver |
| Servo motor not running up and down through commands as it should | I bought the wrong servo motor (360 instead of 180) | Modify the GBRL library and added macros to UGS to move pen up and down |

**Decisions & why:**
- The step size XY is 10 and the feed rate is 300 and the step size Z is 1. Initially was set to 5000, but the motors were not rotating smoothly.
- The GBRL firmware was update to read the M5 command as to stop.
- Macros:

```
Pen Up: M3 S0; G4 P0.3; M5
Pen Down: M3 S150; G4 P0.25; M5
```
**Photos / videos:**

- Circuit on the PCB shield:

<img width = "500px" src="../images/schematic.png">

- Bench testing:

<img width = "500px" src="../images/bench.jpg">

---

## P4 — Mechanical assembly

**Dates:** 11/07/2026 → 11/13/2026  &nbsp;&nbsp; **Time spent:** 7 days &nbsp;&nbsp; **Cost this phase:** US$0

**Goal:** Assemble the structure of the pen plotter

**What I did:**
- 11/07/2026: Assembled the Y-Axis. The extrusion already had holes for fixation, so the T-nuts were not necessary.
- 11/11/2026 - 11/12/2026: Assembled the X-Axis. The X motor plate had to be reduced in 3mm to allow the belt to align with the extrusion. As the same case as the Y-Axis, the extrusion already had some holes for the pulley and motor plate fixation. However, the M4 bolts I had was too big to fit the fixation of the Y-Axis slider, so I printed M3 T-nuts. Since I had to reduce the motor plate, I also had to reduce the pulley plate by 2mm. Same problem and solution for the pulley
- 11/13/2026: When assemblying the pen lifter, I noticed that the X-Axis extrusion was placed in the wrong side. Because of it, I had to go back, disassemble it and turn; doing that, I lost the holes and had to print more M3 T-nuts. The pen holder was also going through the holes, falling on the ground. 

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| The iddler pulleys from Y and X axis did not fit properly in the place | The Kobra iddler pulley was not made for that | Heat-interted a M3 nut in the structure and used a M3x20 bolt to secure it in place. |
| The X axis belt was not aligned with the extrusion | The X motor plate was 3mm and the pulley plate was 2mm bigger than they should be | Reduced the pieces sizes on Fusion and re-printed |
| Y-axis slider was not being fixed on the X-axis | The bolts I had were too big for that | Printed a M3 T-nut for that |
| Pen holder steel shaft falling | The holes were too big for it | Melting PLA into the lower hole |


**Photos / videos:**

- Y-Axis:

<img width = "500px" src="../images/Y-axis.jpg">

- X-Axis:

<img width = "500px" src="../images/X-axis.jpg">

- Assembled:

<img width = "500px" src="../images/assembled.jpg">

---

## P5 — Wiring & integration

**Dates:** 11/16/2026 &nbsp;&nbsp; **Time spent:** 1 day &nbsp;&nbsp; **Cost this phase:** US$0

**Goal:** Route the cables and power the PenPlotter

**What I did:**
- 11/16/2026: routed the cables, used the 3D printer cable protector; powered using the 24V power source from the 3D printer; and connected the USB from the computer to the Arduino.

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| The axis movements are extreme, going further than the allowed suze| Unknown | A problem for the next step |

**Photos / videos:**
- Wiring close-up

<img width = "500px" src="../images/wired.jpg">

---

## P6 — Calibration & first plot

**Dates:**11/17/2026 → 12/01/2026 &nbsp;&nbsp; **Time spent:** 15 days &nbsp;&nbsp; **Cost this phase:** US$7.9

**Goal:** Calibrate the axis acceleration and step. Fine tune the pen up and down. Plot initial and simple things.

**What I did:** 
- 11/17/2026: I realized that I did not know what microstepping was and how to set those. It is set by some jumpers in the CNC, connecting M0, M1 and M2. I checked if the movements were calibrated, the home, and the direction of those. Initially the driver from the Y axis was not ok, so I swapped the drivers and now they work ok. The maximum area is 20 cm x 20 cm, set on `$130/$131`.
- 11/19/2026: Discovered a way to calibrate pen up an pen down. To lift it: M3 S150 G4 P0.25. To make it down: M3 S0 G4 P0.3 . When trying to plot the first time, the gcode gave by Claude started the movement and stopped everything, only the pen was lifting. Due to the dimmensions of the extrusions, the printable area was reduced to 180 x 160 mm (Y x X).
- 11/20/2026: Attempt to make the square and the circle ended up with some issues because the Vref was not correct. Now it is set to 0.55 in both motors and is running smooth. Plotted a square and a circle. The pen is unlevelled, maybe something under it will help. Claude insisted in using M5 to stop the pen lifter, but it is not necessary.
- 11/23/2026: Trying to set up the pen writing, but the pen does not want to keep a continuous stay in the paper. I'll print a holder from another project to try it out. The Y axis was reversed, creating mirrored draws; fixed by setting `$3=2`.
- 11/24/2026: Printed a new pen-holder and tested. Decided to buy a 180° servo (SG90) to replace the 360° MG90S. The 360° servo only controls speed, not position, so the pen lift needs timed moves (`M3 S… G4 P…`) that turn a different amount each time: the pen pressure changes across the page, the servo pushes the pen down, and the arm can even flip to the other side and reverse up/down. A 180° servo goes to an angle and holds it, so pen up/down become a single `M3 S<angle>` each. Until it arrives, I keep prototyping with the 360° one (pen up `M3 S150 G4 P0.25 M5`, pen down `M3 S60 G4 P0.4 M5`). When the SG90 is installed, don't use `M5` after pen up: the modified firmware cuts the signal on `M5`, and a 180° servo would go limp and drop the pen.
- 11/27/2026: The SG90 arrived and it is much easier: each command goes to an angle and stays there. Pen up is `M3 S250` and pen down is `M3 S90`, with a short pause of 0.2 s after each (`G4 P0.2`) so the servo finishes moving before the plotter starts. No `M5` anymore. Updated the square and circle, the "Hello World!" and the converter with the new commands.
- 11/28/2026: Finally the first plot; I made the board more even and used a gel pen. Not it is plotting, the pen just need to be more holded. I also modified the `G4 P0.2` to `G4 P0.4`.
- 11/29/2026: Went back the the original pen holder 3D design, and closed the holes in the Pen Holder plate designs, since the previous one was making the pen loose. I watched the full set-up video now and saw that we need to send the `M3 S250` command, place the pen 1cm above the plate before we can start printing again. But I still had the problem of the uneven surface
- 11/29/2026: Turns out the "SG90" they sent me is actually a 360° servo, the wrong motor. So I went back to the 360° configuration in everything (square and circle, "Hello World!", the benchmarks and the converter): pen up `M3 S150 G4 P0.25 M5` and pen down `M3 S60 G4 P0.4 M5`. With a 360° servo the `M5` is needed again, since it is what stops the rotation after the timed move. The up and down moves are still not always the same, so the pen pressure can change during long plots.
- 12/01/2026: The right 180° servo finally arrived. Pen up is `M3 S90` and pen down is `M3 S250`, each followed by a 0.4 s pause (`G4 P0.4`) so the servo finishes moving before the plotter starts. No `M5` or `M2` anymore, since both cut the servo signal and the pen would drop. Every file now ends with `M3 S90`, so the pen stays up when the plot is done. Updated the square and circle, the "Hello World!", the benchmarks and the converter.
  
**First plot:** date: 11/28/2026 &nbsp;&nbsp; what it drew: "Hello World!" &nbsp;&nbsp; how it turned out: due to the uneveness of the surface, it was quite bended, but it works ok. The pen is sliding a little bit.

**Photos / videos:**
🎯 First plot (video!)

<video width="640" height="360" controls>
  <source src="../images/first_plot_small.mp4" type="video/mp4">
</video>

---

## P7 — Software pipeline

**Dates:** 11/24/2026 → 12/04/2026 &nbsp;&nbsp; **Time spent:** 11 days &nbsp;&nbsp; **Cost this phase:** US$ 0

**Goal:** Have an easy way to turn any SVGs and texts into G-code for UGS, without writing it by hand.

**What I did:**
- 11/24/2026: The plan was to use vpype, but I wanted something simpler: just drop the SVG and get the G-code. Claude made a converter as a single web page (`software/svg2gcode.html`) that runs in the browser, with nothing to install. It shows a preview of the drawing inside the 160 x 180 mm area, with the pen-up moves dashed, the size and how long it will take. The pen commands are the ones from the 360° servo for now, and can be changed in the page when the SG90 arrives. Tested it and it worked.
- 12/04/2026: The printings are okay after the 180 degree servo. However, the pen height needs to be adjusted. I am printing the calibration square at different heights and plotting some text to check which one is better. Sometimes the pen did not touch the paper and sometimes it hit too hard, leaving small marks before drawing properly. The problem was that the servo was holding the pen rigidly, so any unevenness in the board changed the pressure. The servo should only lift the pen, never push it down: the pen has to slide freely in the holder and rest on the paper by its own weight. The calibration that worked:
  1. Send `M3 S250` (pen down).
  2. Loosen the pen, let it rest on the paper by itself and tighten the clamp.
  3. Send `M3 S90` (pen up) and check that the pen is about 2-3 mm above the paper.
  4. Check that the servo arm does not touch the holder when the pen is down; if it does, move the servo horn one spline up.

  Now the pressure is the same in the whole area and the pen lands softly, without the marks.

**Workflow:**
```
1. Make or export the drawing as SVG (Inkscape). Text must be converted: Path > Object to Path, or Extensions > Text > Hershey Text
2. Open software/svg2gcode.html in the browser and drop the SVG
3. Check the preview and download the .nc file
4. UGS: move the pen to the front-left corner, Reset Zero, open the file and Send
```

**Pen tests:**
- Test 1
  
<img width = "500px" src="../images/test1.jpg">

- Test 2
  
<img width = "500px" src="../images/test2.jpg">

- Test 3
  
<img width = "500px" src="../images/test3.jpg">

- Test 4 with Bic pen
  
<img width = "500px" src="../images/test4_bic.jpg">

- Test 4 with Gel pen
  
<img width = "500px" src="../images/test4_gel.jpg">

- Normal pen presented more legible results, but gel pen presented better color.

### P8 — One-tool pipeline (no UGS)

**Dates:** 12/01/2026 → 12/05/2026 &nbsp;&nbsp; **Time spent:**4 days &nbsp;&nbsp; **Cost this phase:** US$ 0

**Goal:** Stop jumping between three programs (Inkscape → converter → UGS). Plot straight from the converter page.

**What I did:**
- 12/01/2026: The converter page now talks to the Arduino directly over USB (Web Serial, works in Chrome and Edge, nothing to install). It got a **Plotter** panel with Connect, jog arrows, Set origin here (same as UGS's Reset Zero), Pen up/down (using the pen commands from the settings), Unlock and a small GRBL console. Every drawing card has a **Plot** button that sends the G-code to GRBL, with a progress bar and the time left. **Pause** waits until the current line is finished and the pen is up, so the 360° servo is never left turning. **Stop** stops the machine right away (the pen may stay down, so click Pen up after). The page asks to keep the screen awake while plotting. The Download button is still there if I ever need UGS.
- 12/01/2026: The page also accepts **PDF** files, for text. Write the text in Word/Docs with my font, save as PDF and drop it in: each page becomes a drawing card (up to 20 pages). The PDF is converted to SVG inside the browser with MuPDF (loaded from the internet the first time), with the letters turned into outlines. "Real size from the SVG" keeps the font size from the document. As part of this, the converter now also handles cloned elements (`<use>`, which is how PDFs place each letter, and Inkscape clones), and skips white or invisible shapes (like a PDF's white page background). Tested with a PDF in my font: it came out at the right size. Each letter is drawn as its outline (two lines around the stroke), because the font was made with Trace Bitmap. Also found that `font/test.ttf` has no á, ç or ã: they need to be added in FontForge.
- 12/05/2026: First test on the machine.
- 12/05/2026: The Clear button did not always clear the files I uploaded: while a PDF was still loading it stayed disabled, and pages that finished loading came back after clearing. Fixed. The page now also accepts **G-code** files (`.nc`), so I can preview and plot the square and circle and the benchmarks straight from the page, exactly as they are.
- 12/05/2026: Pen up was `M3 S90`, which sends the pen all the way to the top. The pen falls from higher, lands hard and leaves small marks at the start of the lines. Changed pen up to `M3 S150` (a few mm above the paper). The files still end with `M3 S90`, so the pen goes fully up when the plot is done.
- 12/05/2026: When I pressed **Stop**, the plot panel did not close and Pen up/down stopped working. Stop resets GRBL, and after a reset in the middle of a move GRBL is locked (ALARM:3) and the servo gets no signal, so the pen drops. Now Stop waits for GRBL to restart, unlocks it (`$X`), lifts the pen and closes the panel. Finished plots have a Close button.
- 12/05/2026: The servo stopped moving at all. Most likely it burned: pen down was `M3 S250`, which in this firmware is a 0.38 ms pulse, shorter than the SG90 range, so the servo kept pushing against its own end stop every time the pen was down. Replaced it. The new servo stops moving at `S250`, so pen down is now `M3 S230`, two steps before the end. I also added a limit in the firmware (`RC_SERVO_MIN_PWM` in `spindle_control.c`): anything above S230 is treated as S230, so no file or typo can push the servo past its range again (it needs a re-flash of the Arduino).
- 12/05/2026: Text from PDFs came out hollow, even with a Hershey font installed in Word. A font file (.ttf) can only store closed shapes, so a "single-line" font in Word is really a thin outline around each stroke, and the plotter goes around it. First added a **Fill shapes with lines** option (hatches the inside of the letters, 0.5 mm spacing). Then a better fix: a **PDF text** option that reads the text, position and size of every letter from the PDF and draws it again with a single-line font (Hershey Sans, Hershey Script, EMS Readability or EMS Allure, the same fonts Inkscape's Hershey Text uses). Drawings in the PDF stay as they are. Now I write in Word, save as PDF, drop it and get real single-line text.
- 12/05/2026: Decided to drop the final page in my font. The font was made with Trace Bitmap, so every letter is an outline and plots as two lines around each stroke, and I like the Hershey font better on paper. The final piece will be written with a Hershey font.

**Workflow (new):**
```
1. Open software/svg2gcode.html in Chrome/Edge, close UGS, click Connect and pick the Arduino's port
2. Lift the pen, jog to the front-left corner, click Set origin here
3. Drop the SVG (drawings), PDF (text written in Word/Docs, drawn with the font chosen under "PDF text") or .nc file and check the preview
4. Click Plot (keep the tab open until it finishes)
```

**Tests:**
| Test | Result |
|---|---|
| Connect, jog, Set origin, Pen up/down | Worked |
| Square and circle (same as with UGS?) | Better than from UGS |
| Pause → Resume mid-plot | Worked |
| Stop, then Pen up | When pressed stop, the the dialog was not cleared, and the Pen Up and Down did not work anymore. Claude fixed it |
| Long plot (bench_3_hatch) | Worked fine, just a problem with the uneveness of the pen height |
| Text from a PDF in a Hershey and my font | Plotted, I like Hershey font better|

**Photos / videos:**
- Comparison square and circle:

UGS:
<img width = "500px" src="../images/sc_UGS.jpg">

Software:
<img width = "500px" src="../images/sc_software.jpg">

---

## F1–F5 — Handwriting font

**Dates:** 10/27/2026  **Time spent:**

**Goal:** A single-stroke font from my own handwriting that the plotter can write with.

**What I did (per sub-phase):**
- F1 Template: Took a template from yourfonts.com, with all the possible letters and accents. Printed it in paper letter sizer. It does not have the baseline, x-height and cap height on it, but it comes with instructions to fill it separately.
- F2 Handwriting & scan: Wrote first on pencil and after used a pen to write over it. Scanned using the smartphone camera.
- F3 SVG font in Inkscape (trace, glyphs): Imported to Inkscape, outlined the letters and converted to SVG. Created the font name, and made the glyph for each character.
- F4 Export to .ttf (FontForge / IcoMoon): File .ttf created. I struggled a little bit to increase the font size, regulate space between letters and space between words, but in the end, it work out.
- F5 Plotter integration: Plotted a test paragraph in my font from a PDF. It works, but every letter is an outline (two lines around each stroke), because the font was made with Trace Bitmap. Compared with the Hershey font, I like Hershey better, so I dropped the final page in my font: the final piece is written with a Hershey font. A single-line version of my font would need the letters traced again with Centerline tracing; maybe after the deadline. But I still have my font to be used on texts or documents.

**Tools used:**
- A smartphone camera to scan.
- Inkscape to vectorize.
- FontForge to convert to .tff

**Photos / videos:**

- Instruction to fill the template:

<img width = "500px" src="../images/template_instructions.png">

- Filled template

<img width = "500px" src="../images/template_1.jpg">

---

## P9 — Final testing & showcase

**Dates:**12/05/2026 → 12/06/2026 &nbsp;&nbsp; **Time spent:**2 days &nbsp;&nbsp; **Cost this phase:**US$0

**What I did:**
- 12/05/2026: Lorem ipsum plot. On the right side the surface is still uneven.
- 12/06/2026: Reliability plot, printing the sorghum paniocle as a technical draw. The surface is still uneven, resulting in weird plots in the right side.
- 12/06/2026: Instead of the book cover cardboard, I used a clipboard and the unveness problems became better. It will be the solution.

**Reliability test:** duration: 32 minutes &nbsp;&nbsp; problems found: The servo stopped mid-print due to powering issues, but it was fixed by moving the port to the back of the desktop and disabling the USB selective suspend

**Photos / videos:**

- Lorem ipsum
  
<img width = "500px" src="../images/lorem.jpg">

- Final piece
  
<img width = "500px" src="../images/result_plot.jpg">

- Short video
  
<video width="640" height="360" controls>
  <source src="../images/result_plot_small.mp4" type="video/mp4">
</video>

- Machine "glamour shots"

<img width = "500px" src="../images/final1.jpg">

<img width = "500px" src="../images/final2.jpg">

---

**What I'd do differently:**
- Search more about the font to not waste time making it to not be able to plot it without having to re-vectorize it.
- Look closely at each material to no have to buy anything again.
- Try harder to use every component, such as the original motherboard, all the motors and the axis. 