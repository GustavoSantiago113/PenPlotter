# Timeline

**Start:** Thu 2026-10-22 · **Deadline:** Sat 2026-12-12 (7 weeks)

The phase codes match [TODO.md](TODO.md).

## Gantt

```mermaid
gantt
    title Pen Plotter — Oct 22 to Dec 12, 2026
    dateFormat YYYY-MM-DD
    axisFormat %b %d

    section Plotter
    P0 Planning & sourcing        :p0, 2026-10-22, 2026-10-26
    P1 Inventory & salvage        :p1, 2026-10-22, 2026-10-28
    P2 3D printing                :p2, 2026-10-24, 2026-11-08
    P3 Electronics & firmware     :p3, 2026-11-02, 2026-11-12
    P4 Mechanical assembly        :p4, 2026-11-06, 2026-11-15
    P5 Wiring & integration       :p5, 2026-11-13, 2026-11-18
    P6 Calibration & first plot   :p6, 2026-11-17, 2026-11-22
    P7 Software pipeline          :p7, 2026-11-21, 2026-11-29
    P8 Final testing & showcase   :p8, 2026-12-01, 2026-12-12

    section Font
    F1 Template                   :f1, 2026-10-27, 2026-11-01
    F2 Handwriting & scan         :f2, 2026-11-02, 2026-11-08
    F3 SVG font in Inkscape       :f3, 2026-11-09, 2026-11-22
    F4 Export .ttf (FontForge)    :f4, 2026-11-23, 2026-11-29
    F5 Plotter integration        :f5, 2026-11-30, 2026-12-06

    section Article
    P9 Logging (ongoing)          :p9, 2026-10-22, 2026-12-12

    section Milestones
    Parts ordered                 :milestone, m1, 2026-10-26, 0d
    First plot                    :milestone, m2, 2026-11-22, 0d
    Text plotted (Hershey font)   :milestone, m3, 2026-12-06, 0d
    Deadline                      :milestone, m4, 2026-12-12, 0d
```

## By week

| Week | Dates | Plotter | Font | Milestone |
|---|---|---|---|---|
| 1 | Oct 22 – Nov 1 | **P0** Plan and order · **P1** Inventory · **P2** Start printing | **F1** Template | 🛒 Order everything by Oct 26 |
| 2 | Nov 2 – 8 | **P2** Finish printing · **P3** Bench test (when the parts arrive) | **F2** Write and scan | All parts printed |
| 3 | Nov 9 – 15 | **P3** Firmware · **P4** Assembly | **F3** Lowercase | Frame assembled |
| 4 | Nov 16 – 22 | **P5** Wiring · **P6** Calibration | **F3** Uppercase, numbers, accents | 🎯 **First plot (Nov 22)** |
| 5 | Nov 23 – 29 | **P7** Software pipeline | **F4** Export to .ttf (FontForge) | Full SVG → plot workflow working |
| 6 | Nov 30 – Dec 6 | **P8** Fixes and reliability | **F5** Plot and fix letters | 🎯 **Text plotted, Hershey font (Dec 6)** |
| 7 | Dec 7 – 12 | **P8** Spare time, final piece, photos · **P9** Article outline | Final polish | ✅ **Done (Dec 12)** |

## Risks

| Risk | What I'll do | Latest date |
|---|---|---|
| Shipping delays (Arduino, shield, drivers, servo) | Order by Oct 26. P2, P4 and the font track don't need the electronics, so keep working on them | Parts by ~Nov 12 |
| The V2 pen lifter is too fiddly | Design a simpler lifter in P2 or P4 | Nov 15 |
| Not enough Kobra belt, wheels or T-nuts | Count them in P1 and order the rest with the first order | Oct 28 |
| The font takes longer than expected | Lowercase + numbers + basic punctuation is enough to finish. Accents and alternates are optional | Dec 6 |

## Delivery tracking

| Part | Ordered | Expected | Arrived |
|---|---|---|---|
| Arduino Uno | 10/24/2026 | 10/29/2026 | 10/26/2026 |
| CNC Shield | 10/24/2026 | 10/29/2026 | 10/26/2026 |
| DRV8825 ×3 | 10/24/2026 | 10/29/2026 | 10/26/2026 |
| Servo MG90 | 10/24/2026 | 10/29/2026 | 10/26/2026 |
| Steel shaft | 10/24/2026 | 10/29/2026 | 10/26/2026 |
