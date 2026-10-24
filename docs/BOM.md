# Bill of Materials

**Status:** ✅ Have (from the Kobra Go) · 🛒 Need to buy · ⚠️ Have, but check it first

The part list follows the designer's original BOM for the Writing Machine V2.0. The links come from the designer's BOM screenshot, so some letters may be wrong (I/l, 0/O). **Click each link once to check that it works.**

## Frame

| # | Part | Spec | Qty | Status | Source / Reason | Price | Link |
|---|---|---|---|---|---|---|---|
| 1 | 2020 V-slot extrusion | 400 mm (up to 500 mm) | 1 | ✅ Have | From the Kobra Go. The length has been checked. | | |
| 2 | 2040 V-slot extrusion | 400 mm (up to 500 mm) | 1 | ✅ Have | From the Kobra Go. The length has been checked. | | |
| 3 | Design files (STL + servo GRBL) | Cults3D | 1 | 🛒 Need | The printed parts and the modified firmware come with the paid model. | US$ 6.05 | [Cults3D](https://cults3d.com/en/3d-model/gadget/writing-machine-v2-0-2d-pen-plotter) |
| 4 | Rubber feet set | 4 pcs | 1 | ✅ Have (optional) | Stops the plotter from sliding and reduces vibration. You can print TPU feet instead. | | |

## Mechanical

| # | Part | Spec | Qty | Status | Source / Reason | Price | Link |
|---|---|---|---|---|---|---|---|
| 5 | Delrin V-wheel kit | 5 mm bore | 7 | ✅ Have | The Kobra POM wheels have the same 5 mm bore. | | |
| 6 | Eccentric spacer | 10 mm hex, 6 mm wide | 5 | ✅ Have | Taken from the Kobra wheel sets. | | |
| 7 | GT2 belt | 6 mm, 2 m total | 1 | ✅ Have | Kobra X and Y belts. | | |
| 8 | GT2 pulley | 20T, 5 mm bore | 2 | ✅ Have | From the Kobra X and Y motors. | | (same set as #7) |
| 9 | Idler pulley | 5 mm bore | 2 | ✅ Have | Kobra X and Y idlers. | | |
| 10 | Stainless steel shaft | 3 mm × 80 mm | 2 | 🛒 Need | Guide rods for the pen lifter. The Kobra has nothing this size. Other options: 3 mm silver steel or drill rod cut to length. | US$ 0.81 | [Link](https://www.amazon.com/MECCANIXITY-Stainless-Steel-Helicopter-Airplane/dp/B0DFCS8RVM/ref=sr_1_1?crid=JWAK8EQ1C81E&dib=eyJ2IjoiMSJ9.hEsNlI2hE000AEtDy-cjFBn2w4y8cRMobylEZtaC8nVPSwUc99gzE-_tXVAp2MVYFzlsVYRvkfBs76XD9f8K08ucOIvu6sPHhH2VRZa9nHS03QUFceahM0KAuV0vRP3-Egc200OK5sdxrgjEIAapj6u76wKKtMex4du2w-ttyKYv8JsrBcKIWut7KEvGIVjAM6VgwKfUeCZRSdE5rXDpvHc3wjVDqMrhZmclArMkzqrPFBXJJl2fkFpRpz6YsOvrjFNl-Sgr2Z5ggPDJS_LbnszN9YlgWkgQlRuAhOpILs8.yfofXLD2T3Pbl88JOWvwf06-NX66n-X8jJqoNslnb0A&dib_tag=se&keywords=80mm+x+3mm+304+Stainless+SteelSolid&qid=1792801466&s=industrial&sprefix=80mm+x+3mm+304+stainless+steelsolid%2Cindustrial%2C145&sr=1-1) |
| 11 | 3 mm spring | Ballpoint pen spring works | 2 | ✅ Have | Take them from old click pens. | | |
| 12 | 3D printer spring | For the pen holder clip | 1 | ✅ Have | From the spring kit previously purchased. | | |

## Electronics

| # | Part | Spec | Qty | Status | Source / Reason | Price | Link |
|---|---|---|---|---|---|---|---|
| 13 | NEMA 17 stepper motor | 4.2 kg·cm | **2** | ✅ Have | The Kobra Go has 4 (X, Y, Z, E). **The designer's BOM says 1, but the machine needs 2** (X and Y). Keep the other 2 as spares. | | |
| 14 | Arduino Uno | R3 | 1 | 🛒 Need | Runs GRBL. The Kobra board (HC32) can't easily run this firmware. | US$ 13.28 | [Link](https://www.amazon.com/DAOKI-Expansion-Arduino-Heatsink-Engraving/dp/B08KFYKKN4/ref=sr_1_4_sspa?crid=2B6OKBQ3ZSZPI&dib=eyJ2IjoiMSJ9.IRom5U9-uybtpAHm04gl0U_S6FHIALZTJQ_sGaiihmX24DaFFd-CcqObJPWkXywpI1BPfsLoTuvnOVtiuffEpBP6Y90rVObnfCm0XyyZ4JxC5zOsu5sSDx5QiIKIauYxEOBU5NJpGEp4D2BlNb3LK-_VRZxZVqDhBfRMDFSz8LfdZxPQlCwU6DZsih9FOTi2PMZlZCoMlPYrwBpVVqlxaObN_x9UiHfCux3CWUIGWrE.qYlI0fjm26sM6NqXY-RcS_P3QcS4rgvnyLVLildYi-A&dib_tag=se&keywords=arduino+uno+cnc+shield+v3+kit&qid=1792798038&sprefix=uno+CNC+%2Caps%2C189&sr=8-4-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9tdGY&psc=1) |
| 15 | Servo motor | MG90 | 1 (+1 spare) | 🛒 Need | Lifts the pen, and the lifter is designed for it. The 28BYJ-48 stepper isn't a good fit (see "Have but not used" below). | US$ 4.34 | [Link](https://www.amazon.com/DiGiYes-MG90S-Helicopter-Airplane-Controls/dp/B0BHYH7MQK/ref=sr_1_5?crid=2TFJ904J40XDW&dib=eyJ2IjoiMSJ9.fOozN7H0hs6MUuZD0-_lQqlUS5mXSLlg5zJ49WaLdo20L7rW1DiWGG2BgUBjZUUci-HZQsxgLnTr0mI-9rx1UJjDSNQXdt2E_rdnNBGNrD0Hnic8WS-9YxDorw7WZ_t1XabuwASAWNIKnl_OHkzn38z9Uqx0BksjHx77lbAcrhYiy9BcBEmb2M_qLjERfrROAZ4ZMLNUD_m5-mNpwtGOoonQNbzsTJU822KwDpGvnj1tnvqqDkjcMVc7Q-CdVQyV-ko9BjnIXtCbLW9lpGaQp84jlMOy5qKmOZWtEqiiqmc.Xz--KpU6xxkReijxA-q_YlgBKSZjftwbSMgpa3m-HaI&dib_tag=se&keywords=Servo+motor+MG90&qid=1792801550&s=industrial&sprefix=servo+motor+mg90%2Cindustrial%2C198&sr=1-5) |
| 16 | CNC Shield | V3.0 | 1 | 🛒 Need | Connects the Arduino to the drivers, motors and servo. | | Same as #14 |
| 17 | DRV8825 driver | | 2 (+1 spare) | 🛒 Need | The Kobra board has built-in drivers that can't be removed, so the CNC shield needs plug-in drivers. Buy heatsinks too if they aren't included. | | Same as #14 |
| 18 | Power supply | 12V 2A adapter | 1 | ✅ Have (alternative) | The Kobra's **24V supply** works with the CNC shield V3 (up to 36V) and the DRV8825 (up to 45V). It runs on mains power, so it needs a cover, a switch and proper grounding (#26). | | |

## Fasteners

### By location (from the designer's BOM)

| # | Location | Fastener | Qty |
|---|---|---|---|
| 1 | Base plate, bottom | M4 sliding nut | 2 |
| 2 | Base plate, bottom | M4×12 bolt | 1 |
| 3 | Base plate, bottom | M4×15 bolt | 1 |
| 4 | Base plate, top | M4 sliding nut | 2 |
| 5 | Base plate, top | M4×12 bolt | 1 |
| 6 | Base plate, top | M4×15 bolt | 1 |
| 7 | Y stepper motor | M3×15 bolt | 4 |
| 8 | Intersection plate, V-wheels | M5×45 bolt | 4 |
| 9 | Intersection plate, V-wheels | M5 nyloc nut | 9 |
| 10 | Intersection plate | M5 sliding nut | 2 |
| 11 | Intersection plate | M5×12 bolt | 2 |
| 12 | X pulley plate | M4 sliding nut | 2 |
| 13 | X pulley plate | M4×12 bolt | 2 |
| 14 | X motor plate | M4 sliding nut | 2 |
| 15 | X motor plate | M4×12 bolt | 2 |
| 16 | X motor plate | M3×12 bolt | 4 |
| 17 | Pen plate | M5×15 bolt | 1 |
| 18 | Pen plate | M5×20 bolt | 1 |
| 19 | (V-wheels) | 5×8 mm shim washer | 7 |
| 20 | (V-wheels) | M5×30 low-profile bolt | 5 |


## Missing from the designer's BOM

| # | Part | Qty | Status | Reason | Price | Link |
|---|---|---|---|---|---|---|
| 19 | USB cable (type matching the Uno) | 1 | ✅ Have | Connects the computer to the Arduino. Often included with the Uno. | | |
| 20 | Microstepping jumpers | 6 | ✅ Have | Set the microstepping on the CNC shield. Usually included with the shield. | | |
| 21 | Dupont jumper wires / servo extension | 1 set | ✅ Have | Connects the servo to the shield. | | |
| 22 | Filament (PLA or PETG) | ~0.5 kg | ✅ Have | Printed parts. | | |
| 23 | Pens (Pilot G2, Stabilo 88, fineliners) | a few | 🛒 Need | Test which ones fit the holder and plot well. | | |
| 24 | Drawing board (MDF/acrylic, A4+) + clips or magnets | 1 | 🛒 Need | A flat surface to hold the paper. | | |
| 25 | Fuse / switch / cover for the power supply | 1 | ✅ Have | Mains safety, needed if you use the Kobra 24V supply. | | |

## Totals

| | Amount |
|---|---|
| Spent on parts to buy | |
| Value saved by reusing Kobra parts (estimate) | |
| **Total project cost** | |
