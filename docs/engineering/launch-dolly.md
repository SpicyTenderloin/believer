# Launch Dolly - Design and Build

| | |
|---|---|
| **Model** | Fusion design "Dolly" (wheels: Fusion design "Rear Wheel") |
| **Date** | 2026-12-14 |
| **Status** | Built. First used 2026-12-13 with bare wheel rims (no tyres): it launched the aircraft, but at too low a speed, and the aircraft dipped after release. The aircraft had enough thrust to accelerate the dolly. The 5° trays are being kept, and the next launch will let the aircraft leave on its own - see [the test report](test-reports/2026-12-13-launch-dolly-test-and-crash.md) |

The launch dolly carries the Believer through a powered ground roll on a grass runway and is left behind at lift-off. Requirements and the launch concept are in [`requirements/launch-dolly-requirements.md`](requirements/launch-dolly-requirements.md) (SRD-BELIEVER-DOLLY-001). This page records the design as modelled in Fusion: renders, key dimensions, the PVC cut list, the printed fittings and the wheels.

## Concept of Operations

![Launch dolly concept of operations](../assets/launch-dolly/launch-dolly-conops.png)

1. **Set-up.** The dolly points into wind. Both wing roots sit on the wing-support trays with the leading edges just behind the ramp faces, and the rear fuselage rests in the tail cradle.
2. **Ground roll.** Under thrust, the leading edges bear on the ramp faces and the aircraft pushes the dolly down the runway.
3. **Tail rise.** As airspeed builds, the tail lifts out of the cradle and the aircraft pitches nose-down about the leading edges to a lower AoA.
4. **Lift-off.** The wing lifts off the trays and rises over the ramp lips.
5. **Separation.** Thrust carries the aircraft forward and clear. The dolly decelerates on rolling resistance and stops behind it.
6. **Recovery.** The dolly is retrieved once the aircraft has left the runway area.

Lift-off speed, release angle and the open launch questions are in SRD Section 3c and Section 6.

## Renders

![Launch dolly, front three-quarter view](../assets/launch-dolly/launch-dolly-render-iso-front.png)

![Launch dolly, rear three-quarter view showing the tail cradle](../assets/launch-dolly/launch-dolly-render-iso-rear.png)

![Launch dolly, low front-left view](../assets/launch-dolly/launch-dolly-render-low-front-left.png)

![Front wheel and Front Tee close-up](../assets/launch-dolly/launch-dolly-render-wheel.png)

## Configuration

| Item | Description |
|---|---|
| Base frame | Two PVC rails joined by a front and a rear cross member, with a printed tee at each corner |
| Wing supports | One per side, on top of each rail: a printed wedge tray with lightening cutouts, 5° nose-up, carried on a front upright from the Front Tee and a 45° diagonal from a Rear-Coupler on the rail |
| Ramp stops | A printed ramp head at the front of each tray. Face 80° to the ground, lip 30 mm above the front of the tray |
| Tail support | Printed V-cradle on a PVC tail post in the Rear Rest Tee, at the middle of the rear cross member |
| Wheels | Four identical 220 mm wheels (PETG rim, TPU tyre). Front wheels just outboard of the Front Tees and rear wheels just outboard of the Rear Tees, with the axles at the rail centreline height |
| Axles | One M8 threaded rod per axle, running through the cross member and the corner tees, held by a printed end cap in each tee |

## Key Dimensions

| Dimension | Value |
|---|---|
| Overall length (tyre to tyre) | 800 mm |
| Overall width (over the front wheels) | 510 mm |
| Overall height (to the ramp heads) | 387 mm |
| Rail centres | 280 mm apart, 140 mm either side of the centreline |
| Wheelbase (front axle to rear axle) | 580 mm |
| Front track (wheel centres) | 470 mm |
| Rear track (wheel centres) | 420 mm |
| Wheels | 220 mm diameter over the tread, 40 mm wide |
| Rail and axle centreline above ground | 110 mm |
| Wing-support tray top | About 300 x 52 mm, 5° nose-up. 330 mm above ground at the rear edge, 356 mm at the front edge |
| Ramp face | 80° to the ground, 30 mm ahead of the front axle. Lip 30 mm above the front of the tray; top of the ramp head 387 mm above ground |
| Tail cradle | 110 mm wide, 70 mm long, on the centreline 10 mm ahead of the rear axle and about 600 mm aft of the ramp faces. Cradle floor about 258 mm above ground, inclined 6° higher at the rear |

## Frame and Cut List

The frame is DN25 PVC pressure pipe (33.4 mm OD). The printed fittings have sockets bored to 34 mm (33.5 mm for the Front Tee rail sockets), 40 mm deep. Lengths are the whole cut tube, end to end, including the part inside the fittings.

| | Part | Qty | Cut length | Where it ends |
|---|---|---|---|---|
| A | Rail | 2 | 540 mm | Front Tee socket stop to Rear Tee socket stop |
| B | Front upright | 2 | 190 mm | Front Tee stop (20 mm above the rail centre) to the wing-support socket bottom |
| C | Diagonal strut | 2 | 246 mm | Square cut, Rear-Coupler to wing support. 248 mm maximum: any longer and the end hits the rail inside the Rear-Coupler |
| D | Front cross member | 1 | 280 mm | Tee centre to tee centre (rail centrelines), 60 mm into each Front Tee |
| E | Rear cross member | 1 | 280 mm | Tee centre to tee centre, 60 mm into each Rear Tee |
| F | Tail post | 1 | 120 mm | Rear Rest Tee stop to the cradle socket bottom. Sets the tail-cradle height: cut 140 mm and trim to fit on the aircraft |

Total 2632 mm of tube in 9 pieces, plus about 3 mm of saw kerf per cut.

### Cutting plan from 1 m lengths

| Length | Pieces, in cutting order | Used, with 3 mm kerf | Offcut |
|---|---|---|---|
| 1 | A 540, E 280, F 140 | 969 mm | About 31 mm |
| 2 | A 540, D 280 | 826 mm | About 174 mm (enough for a spare F) |
| 3 | C 246, C 246, B 190, B 190 | 884 mm | About 116 mm |
| 4 | - | - | Spare |

Mark and cut one piece at a time, measuring from the freshly cut end, so kerf and marking error do not accumulate.

A single-page PDF of all six views is [`launch-dolly-pvc-cut-list.pdf`](drawings/launch-dolly-pvc-cut-list.pdf).

![PVC cut lengths, top view](../assets/launch-dolly/launch-dolly-cut-list-top.png)

![PVC cut lengths, front view](../assets/launch-dolly/launch-dolly-cut-list-front.png)

![PVC cut lengths, rear view](../assets/launch-dolly/launch-dolly-cut-list-rear.png)

![PVC cut lengths, left side view](../assets/launch-dolly/launch-dolly-cut-list-left.png)

![PVC cut lengths, right side view](../assets/launch-dolly/launch-dolly-cut-list-right.png)

![PVC cut lengths, isometric view](../assets/launch-dolly/launch-dolly-cut-list-iso.png)

## Printed Fittings

| Fitting | Qty | Joins | Construction |
|---|---|---|---|
| Front Tee | 2 | Rail (A), front upright (B) and front cross member (D), at the front corner | Two-piece clamp, front and rear halves, with a through cross-bore |
| Rear Tee | 2 | Rail (A) and rear cross member (E), at the rear corner | Two-piece clamp with a through cross-bore |
| Rear-Coupler | 2 | Clamps on the rail (A) and takes the diagonal strut (C) at 45° | Two halves, split on the rail centreline, bolted through five lugs with 5.2 mm holes (M5): three on the rail and two on the 45° branch |
| Rear Rest Tee | 1 | Rear cross member (E) and tail post (F), on the centreline | Two-piece clamp with a through cross-bore |
| Wing Support | 2 | Tops of the front upright (B) and diagonal strut (C) | Wedge tray with lightening cutouts, plus a separate ramp head at the front |
| Rear Support (tail cradle) | 1 | Top of the tail post (F) | V-cradle |
| Axle end cap | 4 (2 front, 2 rear) | Outboard end of each corner tee's cross-bore; locates the axle rod | Separate print: spigot and flange with an 8.5 mm centre hole (see Axles) |
| Bearing spacer | 4 | Inside each wheel hub, between the two 608 inner races | Separate print: 26 mm tube, 12 mm OD, 8.5 mm bore |

STL files for every printed part, one part per file and laid flat for the bed, are in [`launch-dolly-stl/`](launch-dolly-stl/README.md), with the quantity, material and orientation of each.

## Wheels

Four identical non-pneumatic wheels, 220 mm in diameter over the tread and 40 mm wide, each running on two 608 bearings (8 mm bore).

| Part | Material | Description | Mass (each) |
|---|---|---|---|
| Rim | PETG | 144 mm diameter. Five spokes, a hub with two 608 bearing seats (22 x 7 mm pockets, 19 mm lip), and 20 notches round the outer ring that key the tyre | About 131 g |
| Tyre | TPU 95A | Inner ring keyed into the rim notches, 12 spokes 2.6 mm thick at a 30° twist, a 4 mm outer band, and a 3 mm staggered block tread with a central V-groove | About 185 g |

Estimated tyre stiffness is about 9 N/mm, giving about 2 mm of static sag at 18 N per wheel (2D finite-element estimate, assuming solid TPU at 26 MPa; real stiffness depends on the TPU brand and print settings).

### Printing

Both parts print flat, wheel axis vertical, with no supports. Turn auto-supports off so none are placed in the bearing pockets.

| Setting | Rim (PETG), print 4 | Tyre (TPU 95A), print 4 |
|---|---|---|
| Nozzle / layer height | 0.4 mm / 0.2 mm | 0.4 mm / 0.2 mm |
| Walls | 3 | 2 |
| Infill | 15% gyroid (25% for a tougher rim, about 17 g more) | 20% gyroid |
| Top / bottom layers | 5 / 4 | 4 / 4 |
| Plate | Textured PEI, about 70 °C | Textured PEI, 35-45 °C |
| Notes | - | Dry the filament at about 55 °C for 6-8 hours. Feed from an external spool, not an AMS. One tyre per plate |

Filament for four wheels: about 0.5 kg of PETG and 0.75 kg of TPU.

Print one rim and one tyre first and check:

1. **Bearings.** The 608s press firmly into the rim. If they are too tight, set X-Y hole compensation to +0.05 to +0.1 mm.
2. **Tyre fit.** The tyre's inner ring seats in the rim notches without forcing.
3. **Stiffness.** With about 1.8 kg on the axle, the wheel sags about 2 mm. Much more needs a stiffer tyre (for example 3 walls); much less means it is too stiff.

### Axles

The axles are modelled in the Fusion Dolly design, in the Axles component: the two rods, the end caps, nuts, washers, nylocs, bearing spacers and simplified 608 bearings. The end caps and bearing spacers are separate prints from the tees and the wheels.

![Front axle end with the wheel hidden: end cap (blue) in the Front Tee, M8 nut, washers, 608 bearing, bearing spacer (blue), 608 bearing, washer and nyloc](../assets/launch-dolly/launch-dolly-render-axle-front.png)

![Front and rear axle ends in section, with the part sizes and positions](../assets/launch-dolly/launch-dolly-axle-section.png)

Each axle is a length of M8 threaded rod. It runs across the full width of the dolly, through the front (or rear) cross member and the corner tees, with a wheel on each end. A printed end cap in the outboard end of each corner tee's cross-bore locates the rod, and an M8 nut on the rod holds the cap against the tee. The cross member is a sleeve around the rod and does not carry the wheel load. At the rear the rod runs inside the rear cross member, through the Rear Rest Tee.

| Item | Front axle | Rear axle |
|---|---|---|
| Threaded rod, M8 zinc-plated (grade 4.6 or better) | 535 mm | 490 mm |
| End cap spigot length (tee outer face to the end of the cross member, less 1 mm) | 59 mm | 39 mm |
| Tee outer face to wheel inner face, as modelled | 15 mm | 10 mm |
| End cap flange thickness | 3.7 mm | 1.9 mm |
| Washers between the cap nut and the wheel | 3 | 1 |

With these flange thicknesses and washer counts the stack fills the modelled gap exactly, so the wheels sit where the model has them (track 470 mm front, 420 mm rear).

End cap, four off (two of each length), PETG, 3 walls and 20% infill, printed flange down with no supports:

- **Spigot.** 33.4 mm diameter (the DN25 pipe size), to slide into the 34 mm cross-bore so the tee clamps it like the pipe. Test-fit one first.
- **Flange.** 40 mm diameter (the tee outside diameter), 3.7 mm thick at the front and 1.9 mm at the rear, seating on the tee outer face. The spigot stops 1 mm short of the cross member, so the flange always seats whatever the cut-length tolerance on D and E.
- **Hole.** 8.5 mm through the centre for the rod.

Stack on each end of the rod, from the tee outwards:

1. End cap flange (3.7 mm front, 1.9 mm rear).
2. M8 nut (6.5 mm) holding the cap. Snug it; do not crank it, because it bears on a printed part.
3. M8 washers (ISO 7089, 16 mm OD, 1.6 mm): three at the front, one at the rear. At 16 mm OD they touch only the bearing inner race (the 608 outer race bore is about 19 mm).
4. The wheel: two 608 bearings with a 26 mm spacer between the inner races.
5. M8 washer.
6. M8 nyloc nut (8 mm), with at least two threads showing. Tighten it until the wheel has no end play but still spins freely.

The bearing spacer (8.5 mm bore, 12 mm OD, 26 mm long, PETG, printed standing on end) sits between the two bearings' inner races, inside the 19 mm bore between the bearing pockets. Without it, tightening the nyloc squeezes the inner races together and the bearings bind. Clamping the inner races also stops them turning on the threads.

Hardware for both axles: M8 threaded rod for 535 + 490 mm (one 1.2 m length, as Bunnings sells it, or two 1 m lengths), 4 M8 nuts, 4 M8 nyloc nuts, 12 M8 washers, 8 608-2RS bearings, 4 end caps and 4 bearing spacers. Use stainless rod rather than hot-dip galvanised: the thick galvanised coating can stop standard nuts and the 608 bearings going on. A2 stainless (210 MPa yield or more) still covers the 135 MPa at 3 g. The washers must be no more than about 17 mm across so they bear only on the bearing inner race. Cutting each rod about 10 mm long and trimming after assembly allows for thicker washers. The axle hardware adds about 0.55 kg to the dolly, included in the stability estimate below.

**Rod strength.** The worst-loaded front wheel carries about 38 N at MTOW (5.5 kg aircraft on the heaviest dolly estimate). It sits 31 mm outboard of the end-cap face, giving about 45 MPa of bending stress at the thread root, or about 135 MPa for a 3 g bump. Grade 4.6 rod yields at about 240 MPa.

## Sideways Stability

Estimated in [`analysis/launch-dolly-stability/`](analysis/launch-dolly-stability/README.md) for REQ-DOL-01. The dolly does not need outriggers to resist tipping. The limiting case is a wing tip touching the ground at 24° of roll, well before the loaded dolly would tip over.

![Sideways stability, front view](../assets/launch-dolly/launch-dolly-sideways-stability.png)

| Check | Result |
|---|---|
| Dolly mass (estimate) | 3.8 kg, CG 158 mm above ground |
| Combined CG, 4.0 kg aircraft | 232 mm above ground, 75% of the weight on the front wheels |
| Sideways acceleration to lift the inner wheels | 0.98 g (0.83 g worst case), above the grip available on grass, so the dolly slides before it tips |
| Roll angle to tip over / wing-tip contact / propeller contact | 44° / 24° / 60° |
| One side dropped 50 mm | 7° of roll |
| One side drop to reach wing-tip contact | 189 mm static, about 90 mm allowing 2x dynamic overshoot |

Confirm with a tilt test on the built dolly: with the aircraft seated and unpowered, raise one side until the dolly is rolled about 15°, and check that the aircraft stays seated on the trays and the lower wing tip is clear of the ground.

## Concept Drawings

Sheets from the concept model in [`analysis/launch-dolly-concept/`](analysis/launch-dolly-concept/README.md). They show concept geometry. The dimensions and cut lengths on this page are from the Fusion model.

![BLV-DOL-001 wing-saddle concept isometric](../assets/launch-dolly/launch-dolly-BLV-DOL-001.png)

![BLV-DOL-006 concept views](../assets/launch-dolly/launch-dolly-BLV-DOL-006.png)

![BLV-DOL-007 tail support cradle](../assets/launch-dolly/launch-dolly-BLV-DOL-007.png)

![Believer side view at 1:1 on the dolly, with the estimated tail support](../assets/launch-dolly/launch-dolly-side-fit.png)

## Related Documents

- [`requirements/launch-dolly-requirements.md`](requirements/launch-dolly-requirements.md) - requirements, launch concept and launch sequence (Section 3c), open items (Section 6)
- [`analysis/launch-dolly-stability/`](analysis/launch-dolly-stability/README.md) - sideways stability estimate (REQ-DOL-01)
- [`analysis/launch-dolly-concept/`](analysis/launch-dolly-concept/README.md) - concept model, launch calculations and the tail-support fit
- `AI-context/open-items.md` - open dolly items
