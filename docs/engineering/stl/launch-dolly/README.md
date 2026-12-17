# Launch dolly print files

STL files for every printed part of the launch dolly (`../../launch-dolly.md`), one part per file, in millimetres. They were exported on 2026-12-07 from the Fusion design "Dolly" (v20) and its linked part designs, each at its latest version, which is also the version the Dolly uses. The PVC pipes, the axle rods and the nuts, washers and bearings are not printed and are not included; see the cut list and the Axles section of the dolly page.

Each part is laid on the bed on its largest flat face, which for the two-piece clamps is the split face. Three orientations were chosen that way without a better rule and should be checked in the slicer: the wing-support tray, the ramp head and the tail cradle.

The dolly page gives PETG for the rims, end caps and spacers and TPU 95A for the tyres. It does not give a material for the clamps, trays, ramp heads and tail cradle; PETG is listed for them here as the same material as the rims.

| File | Part | Print | Material | Size on the bed (mm) | Orientation and notes |
|---|---|---|---|---|---|
| [`front-tee-front-half.stl`](front-tee-front-half.stl) | Front Tee, front half | 2 | PETG | 120 x 90 x 20 | Split face down |
| [`front-tee-rear-half.stl`](front-tee-rear-half.stl) | Front Tee, rear half | 2 | PETG | 120 x 90 x 60 | Split face down; the upright socket stands vertical |
| [`rear-tee-front-half.stl`](rear-tee-front-half.stl) | Rear Tee, front half | 2 | PETG | 100 x 60 x 60 | Split face down; the cross-member socket stands vertical |
| [`rear-tee-rear-half.stl`](rear-tee-rear-half.stl) | Rear Tee, rear half | 2 | PETG | 100 x 60 x 20 | Split face down |
| [`rear-rest-tee-front-half.stl`](rear-rest-tee-front-half.stl) | Rear Rest Tee, front half | 1 | PETG | 120 x 90 x 20 | Split face down |
| [`rear-rest-tee-rear-half.stl`](rear-rest-tee-rear-half.stl) | Rear Rest Tee, rear half | 1 | PETG | 120 x 90 x 20 | Split face down |
| [`rear-coupler-half-1.stl`](rear-coupler-half-1.stl) | Rear-Coupler, half 1 | 2 | PETG | 138 x 108 x 20 | Split face down. The halves are mirror images, so print two of each |
| [`rear-coupler-half-2.stl`](rear-coupler-half-2.stl) | Rear-Coupler, half 2 | 2 | PETG | 138 x 108 x 20 | Split face down |
| [`wing-support-tray.stl`](wing-support-tray.stl) | Wing Support, tray | 2 | PETG | 328 x 84 x 60 | On its side (largest flat face). Check the orientation in the slicer |
| [`wing-support-ramp-head.stl`](wing-support-ramp-head.stl) | Wing Support, ramp head | 2 | PETG | 60 x 87 x 30 | On its front face (largest flat face). Check the orientation in the slicer |
| [`tail-cradle.stl`](tail-cradle.stl) | Rear Support (tail cradle) | 1 | PETG | 80 x 113 x 109 | On one V flank (largest flat face). Check the orientation in the slicer |
| [`wheel-rim.stl`](wheel-rim.stl) | Wheel rim | 4 | PETG | 144 x 144 x 40 | Flat, wheel axis vertical, no supports (none in the bearing pockets) |
| [`wheel-tyre.stl`](wheel-tyre.stl) | Wheel tyre | 4 | TPU 95A | 220 x 220 x 40 | Flat, wheel axis vertical, no supports |
| [`axle-end-cap-front.stl`](axle-end-cap-front.stl) | Axle end cap, front (59 mm spigot) | 2 | PETG | 40 x 40 x 63 | Flange down, no supports, 3 walls, 20% infill |
| [`axle-end-cap-rear.stl`](axle-end-cap-rear.stl) | Axle end cap, rear (39 mm spigot) | 2 | PETG | 40 x 40 x 41 | Flange down, no supports, 3 walls, 20% infill |
| [`bearing-spacer.stl`](bearing-spacer.stl) | Bearing spacer | 4 | PETG | 12 x 12 x 26 | Standing on end. Check it measures 26.0 to 26.2 mm long |

That is 35 printed parts for one dolly. Each tee and each Rear-Coupler needs both of its halves. The halves bolt together through 5.2 mm holes (M5).

Source designs and versions: Front Tee v7, Rear Tee v2, Rear Rest Tee v2, Rear-Coupler v5, Wing Support v2, Rear Support v2, Rear Wheel v10; the axle end caps and bearing spacer are in the Dolly's Axles component (Dolly v20). Wheel print settings and first-article checks are on the dolly page. Re-export from Fusion if any of these designs change.
