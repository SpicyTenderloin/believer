# Power distribution mount print files

STL files for the two printed parts of the avionics power mount. The mount holds the Holybro PM03D power module, with a Raspberry Pi 4 tier underneath, on the aircraft's permanent plates. Each part is in its own file, in millimetres. They were exported on 2026-12-18 from the Fusion design "Power Distribution Board" v8, components "Removeable_Mount_v2 RPi tier" and "Removeable_Mount_v2 PM03D tier", and laid out for the print bed.

| File | Part | Print | Size on the bed (mm) | Orientation and notes |
|---|---|---|---|---|
| [`rpi-tier.stl`](rpi-tier.stl) | RPi tier: legs, feet, RPi tray, tier joint | 1 | 130 x 49 x 55 | On its side, a flat side face on the bed. Designed for this orientation: the members on the upper side have 45° keels on their inner faces, so nothing bridges over air |
| [`pm03d-tier.stl`](pm03d-tier.stl) | PM03D tier: deck with the PM03D bosses | 1 | 130 x 55 x 5.5 | Flat, underside on the bed |

The masses below assume solid PLA. No material has been set for this mount.

| | |
|---|---|
| Mass if solid PLA | RPi tier 29.7 g, PM03D tier 13.0 g, total 42.7 g |
| Free height under the RPi tray | 15 mm above the plate top. It was 45 mm before 2026-12-18; the mount is now 30 mm shorter |
| RPi PCB top to PM03D deck | 25 mm, for the heatsink and fan (assumed 30 x 30 x 20 mm) |

## Heat-set inserts and screws

Pocket rule: diameter = insert OD + 0.1 mm, depth = insert length.

| Where | Insert (thread x length x OD) | Pocket | Screw |
|---|---|---|---|
| PM03D bosses, PM03D tier (4) | M3 x 4 x 5 | Ø5.1 x 4 | M3 |
| Tier joint, RPi tier (4) | M3 x 4 x 5 | Ø5.1 x 4 | M3, through Ø3.4 holes in the PM03D tier |
| RPi standoffs, RPi tier (4) | M2 x 4 x 3.5 | Ø3.6 x 4 | M2, through the RPi's 2.7 mm holes |

The four plate screws (M3, through Ø3.4 holes in the feet) can be reached from above through a clear Ø10 channel at each corner.

Re-export from Fusion if the design changes.
