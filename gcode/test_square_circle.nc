(Calibration test: 100 mm square + 60 mm circle, centred in the 160 x 180 mm area, X x Y)
(Zero = front-left corner of the drawable area. Set it with "Reset Zero" in UGS first.)
(Everything stays inside X0-160 Y0-180; outermost points: X30 / X130, Y7.5 / Y172.5)
(180-degree servo: pen up M3 S150, pen down M3 S230, each with a 0.4 s pause)
(No M5/M2: they cut the servo signal. The file ends with the pen fully up, M3 S90)

G21          (millimetres)
G90          (absolute coordinates)
G17          (XY plane for arcs)

(--- pen up ---)
M3 S150
G4 P0.4

(=== 100 mm square, X30-130 Y7.5-107.5 ===)
G0 X30 Y7.5
(--- pen down ---)
M3 S230
G4 P0.4
G1 X130 Y7.5 F4000
G1 X130 Y107.5
G1 X30 Y107.5
G1 X30 Y7.5
(--- pen up ---)
M3 S150
G4 P0.4

(=== circle, diameter 60 mm, centre X80 Y142.5 -> X50-110 Y112.5-172.5 ===)
G0 X110 Y142.5
(--- pen down ---)
M3 S230
G4 P0.4
G2 X110 Y142.5 I-30 J0 F4000
(--- pen up ---)
M3 S150
G4 P0.4

(--- park ---)
G0 X0 Y0
M3 S90
