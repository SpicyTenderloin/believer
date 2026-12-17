# STL files

Print files, one folder per assembly or design, in millimetres. Re-export from Fusion (QUTAS Drone project) if a design changes, and update the version in this table.

| Folder | Fusion design | Files | Notes |
|---|---|---|---|
| [`launch-dolly/`](launch-dolly/README.md) | Dolly v20 and its linked parts | 16 | Laid out for the bed; quantities, materials and orientation in its README |
| [`power-distribution-mount/`](power-distribution-mount/README.md) | Power Distribution Board v8 | 2 | PM03D + Raspberry Pi 4 mount, laid out for the bed; inserts and orientation in its README |
| [`antenna-mount/`](antenna-mount/) | Antenna Mount v21 | 6 | Every body, hidden ones included: `body7` (30 x 30 x 21), `body11` (43 x 18 x 11) and four 2 x 2 x 5 mm bodies (`body2` to `body5`) |
| [`avionics-bay-v4/`](avionics-bay-v4/) | Avionics Bay v4 v8 | 1 | 142 x 148 x 7 plate |
| [`gps-antenna-mount/`](gps-antenna-mount/) | GPS Antenna Mount v4 | 2 | `body7` (30 x 30 x 35) and `body11` (43 x 18 x 11) |
| [`motor-mount/`](motor-mount/) | Motor Mount v6 | 1 | 60 x 13 x 54. Printed in PETG (`ICD.md`) |
| [`pm03d/`](pm03d/) | PM03D v1 | 1 | Reference model of the Holybro PM03D board, not a printed part: all 25 bodies (PCB, XT30s, headers, capacitor) merged into one file, for fit checks |
| [`power-board-cover/`](power-board-cover/) | Power Board Cover v4 | 1 | 70 x 78 x 10. The arrow on the lid points at the capacitor side (rotated 180° in v4) |

Files in the last six folders were exported on 2026-12-18 with every body switched on, one STL per body, named after the Fusion body. They are in the design's own coordinates and not laid out for the bed, so set the orientation in the slicer.
