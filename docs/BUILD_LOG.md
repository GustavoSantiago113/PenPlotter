# Build Log

Notes for the article. Write in it **right after** each work session, while you still remember the details. Short notes are fine; they don't need to be polished.

> **Tips**
> - Save photos as `photos/<phase>_<short-description>.jpg` (for example `photos/P1_parts-laid-out.jpg`).
> - Take "before" and "after" photos, and photograph failures too. Mistakes make good article material.
> - Write down exact numbers: settings, measurements, times, costs.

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
| Total time spent | |
| Total cost | |
| Kobra parts reused | |
| Total print time / filament used | |
| Drawing area achieved | |
| Max reliable speed | |
| Best pen | |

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
- Part 1 teaching how to assemble: https://www.youtube.com/watch?v=WgsTyhX311E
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

**Dates:** 10/29/2026 &nbsp;&nbsp; **Time spent:** &nbsp;&nbsp; **Cost this phase:**

**Goal:** Test the movement of the motors in a bench 

**What I did:**
- 10/29/2026: Downloaded Arduino Uno, flashed the gbrl firmware on the Arduino and downloaded UGS.

**Settings:**
| Item | Value |
|---|---|
| Firmware / version | |
| Microstepping | |
| Vref X / Y | |
| Supply voltage | |
| Servo pen-up / pen-down command | |

**GRBL `$$` dump:**
```
(paste here)
```

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| | | |

**Decisions & why:**
-

**Photos / videos:**
- [ ] Bench setup

---

## P4 — Mechanical assembly

**Dates:** &nbsp;&nbsp; **Time spent:** &nbsp;&nbsp; **Cost this phase:**

**Goal:**

**What I did:**
-

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| | | |

**Decisions & why:**
-

**Photos / videos:**
- [ ] Assembly in progress
- [ ] Frame complete

**What I learned:**
-

**Quote for the article:**
>

---

## P5 — Wiring & integration

**Dates:** &nbsp;&nbsp; **Time spent:** &nbsp;&nbsp; **Cost this phase:**

**Goal:**

**What I did:**
-

**Wiring map:**
| Component | Shield connector | Notes |
|---|---|---|
| X motor | | |
| Y motor | | |
| Servo | | |
| Endstops | | |
| Power | | |

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| | | |

**Photos / videos:**
- [ ] Wiring close-up

**What I learned:**
-

**Quote for the article:**
>

---

## P6 — Calibration & first plot

**Dates:** &nbsp;&nbsp; **Time spent:** &nbsp;&nbsp; **Cost this phase:**

**Goal:**

**Calibration:**
| Axis | Commanded | Measured | Old steps/mm | New steps/mm |
|---|---|---|---|---|
| X | 100 mm | | | |
| Y | 100 mm | | | |

| Setting | Value |
|---|---|
| Max speed X / Y | |
| Acceleration X / Y | |
| Travel X / Y | |
| Pen up / down | |

**First plot:** date: &nbsp;&nbsp; what it drew: &nbsp;&nbsp; how it turned out:

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| | | |

**Photos / videos:**
- [ ] 🎯 First plot (video!)

**What I learned:**
-

**Quote for the article:**
>

---

## P7 — Software pipeline

**Dates:** &nbsp;&nbsp; **Time spent:** &nbsp;&nbsp; **Cost this phase:**

**Goal:**

**Workflow:**
```
(commands / steps used)
```

**Pen tests:**
| Pen | Speed | Pen pressure | Result |
|---|---|---|---|
| | | | |

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| | | |

**Photos / videos:**
- [ ] Pen test sheet

**What I learned:**
-

**Quote for the article:**
>

---

## F1–F5 — Handwriting font

**Dates:** 10/27/2026  **Time spent:**

**Goal:** A single-stroke font from my own handwriting that the plotter can write with.

**What I did (per sub-phase):**
- F1 Template: Took a template from yourfonts.com, with all the possible letters and accents. Printed it in paper letter sizer. It does not have the baseline, x-height and cap height on it, but it comes with instructions to fill it separately.
- F2 Handwriting & scan: Wrote first on pencil and after used a pen to write over it. Scanned using the smartphone camera.
- F3 Vectorizing:
- F4 Building the font:
- F5 Plotter integration:

**Tools used:**
- A smartphone camera to scan.

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| | | |

**Photos / videos:**

- Instruction to fill the template:

<img width = "500px" src="../images/template_instructions.png">

- Filled template

<img width = "500px" src="../images/template_1.jpg">

<img width = "500px" src="../images/template_2.jpg">

- [ ] Side by side: my handwriting vs. the plotter's
- [ ] Plotter writing in my font (video!)

---

## P8 — Final testing & showcase

**Dates:** &nbsp;&nbsp; **Time spent:** &nbsp;&nbsp; **Cost this phase:**

**Reliability test:** duration: &nbsp;&nbsp; problems found:

**Final piece:**

**Problems & fixes:**
| Problem | Cause | Fix |
|---|---|---|
| | | |

**Photos / videos:**
- [ ] Final piece
- [ ] Timelapse
- [ ] Machine "glamour shot"

**What I'd do differently:**
-

**What's next:** (multicolor? bigger area? laser module?)
-

**Quote for the article:**
>
