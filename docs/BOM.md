# Bill of Materials

**Status:** ✅ Have (from the Kobra Go) · 🛒 Need to buy · ⚠️ Have, but check it first

The links come from the designer's BOM. I typed them from a screenshot, so some letters may be wrong (I/l, 0/O). **Click each link once to check that it works.**

## Designer's BOM

| # | Part | Qty needed | Status | Source / Reason | Price | Link |
|---|---|---|---|---|---|---|
| 1 | NEMA 17 stepper motor | 2 (X + Y) | ✅ Have | The Kobra Go has 4 (X, Y, Z, E). The designer's BOM says 1, but the machine needs 2. Use the X and Y motors and keep Z and E as spares. | | |
| 2 | DRV8825 driver | 2 (+1 spare) | 🛒 Need | The Kobra board has built-in drivers that can't be removed, so the CNC shield needs plug-in drivers. Buy heatsinks too if they aren't included. | | [bit.ly/3EUArYX](https://bit.ly/3EUArYX) |
| 3 | Arduino Uno | 1 | 🛒 Need | Runs GRBL. The Kobra board can't easily run this firmware. | | [bit.ly/31I0FQf](https://bit.ly/31I0FQf) |
| 4 | CNC Shield (V3) | 1 | 🛒 Need | Connects the Arduino to the drivers, motors and servo. | | [bit.ly/2Yp4hVW](https://bit.ly/2Yp4hVW) |
| 5 | Servo MG90 | 1 (+1 spare) | 🛒 Need | Lifts the pen. The Kobra has nothing like it. The metal-gear MG90S lasts longer than an SG90. | | [bit.ly/3EYFLuG](https://bit.ly/3EYFLuG) |
| 6 | 12V 2A power adapter | 1 | ⚠️ Have (alternative) | The Kobra's **24V power supply** works with the CNC shield V3 (up to 36V) and the DRV8825 (up to 45V). It runs on mains power, so it needs a cover and proper grounding. To keep things simple and safe, buy the 12V adapter instead. | | [bit.ly/3bOOX8j](https://bit.ly/3bOOX8j) |
| 7 | Rubber feet set | 4 | ✅ Have (optional) | Stops the plotter from sliding and reduces vibration. You can print TPU feet instead. | | |
| 8 | 2020 profile | per model | ✅ Have | Kobra Go extrusions. The lengths have been checked and they work. | |  |
| 9 | 2040 profile | per model | ✅ Have | Kobra Go extrusions. The lengths have been checked and they work. | |  |
| 10 | Fasteners (M3/M5 screws, nuts) | per model | ⚠️ Have | Most come from the Kobra teardown. Count them against the printed-parts list and buy only what's missing. | | [bit.ly/3bS4C6M](https://bit.ly/3bS4C6M) |
| 11 | M5 sliding nut (T-nut) | per model | ⚠️ Have | There are some in the Kobra frame. Count them, and buy a pack if you're short. | | [bit.ly/3woD16G](https://bit.ly/3woD16G) |
| 12 | GT2 belt + pulley set | 2 pulleys + belt | ⚠️ Have | Kobra X/Y pulleys are 20T with a 5 mm bore, which fits the motor shaft. **Measure the belt length** you need against the model; a new roll of belt is cheap if it's too short. | | [bit.ly/302eZmj](https://bit.ly/302eZmj) |
| 13 | Idler pulley | per model | ✅ Have | Kobra X and Y idlers. | | [bit.ly/31uNkun](https://bit.ly/31uNkun) |
| 14 | V-wheel set | per model | ⚠️ Have | Kobra POM wheels with eccentric spacers. Count them, and check the wheels for flat spots or cracks. | | [bit.ly/3mUPKux](https://bit.ly/3mUPKux) |

## Missing from the designer's BOM

| # | Part | Qty | Status | Reason | Price | Link |
|---|---|---|---|---|---|---|
| 15 | USB cable (type matching the Uno) | 1 | ⚠️ Check | Connects the computer to the Arduino. Often included with the Uno. | | |
| 16 | Microstepping jumpers | 6 | ⚠️ Check | Set the microstepping on the CNC shield. Usually included with the shield. | | |
| 17 | Dupont jumper wires / servo extension | 1 set | 🛒 Need | Connects the servo and endstops to the shield. | | |
| 18 | Endstop switches | 2 | ✅ Have (optional) | From the Kobra. Only needed if you want homing. | | |
| 19 | Filament (PLA or PETG) | ~0.5 kg | ⚠️ Check | Printed parts. | | |
| 20 | Pens (Pilot G2, Stabilo 88, fineliners) | a few | 🛒 Need | Test which ones fit the holder and plot well. | | |
| 21 | Drawing board (MDF/acrylic, A4+) + clips or magnets | 1 | 🛒 Need | A flat surface to hold the paper. | | |
| 22 | Fuse / switch / cover for the power supply | 1 | ⚠️ Check | Mains safety. | | |

## Totals

| | Amount |
|---|---|
| Spent on parts to buy | |
| Value saved by reusing Kobra parts (estimate) | |
| **Total project cost** | |
