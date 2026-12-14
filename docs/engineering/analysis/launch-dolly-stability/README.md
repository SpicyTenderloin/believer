# Launch Dolly - Sideways Stability

| | |
|---|---|
| **Requirement** | REQ-DOL-01 (no tipping sideways), `docs/engineering/requirements/launch-dolly-requirements.md` |
| **Model** | Fusion design "Dolly", 2026-12-03 (front track 470 mm, rear track 420 mm, no outriggers) |
| **Date** | 2026-12-03 |
| **Status** | Estimate - aircraft CG height, wing dihedral and tip chord are assumed; confirm with a tilt test on the built dolly |

Static and quasi-static roll checks for the Believer resting on the launch dolly. `sideways_stability.py` holds all inputs and writes `results.json` and the figure below. Run `python sideways_stability.py` (needs matplotlib).

![Sideways stability, front view](../../../assets/launch-dolly/launch-dolly-sideways-stability.png)

## Result

The dolly meets REQ-DOL-01 for tipping without outriggers. The limiting case is a wing tip touching the ground, at 24° of roll about the wheel line. The loaded dolly would not tip over until 40-48° of roll.

| Check | Result |
|---|---|
| Sideways acceleration to lift the inner wheels (static stability factor) | 0.98 g nominal, 0.83 g worst case |
| Roll angle to tip over about the wheel line | 44° nominal (40-48° over the cases below) |
| Roll angle at which a wing tip touches the ground | 24° |
| Roll angle at which a propeller disc touches the ground | 60° |
| One side raised 25 mm / 50 mm (rear track) | 3.4° / 6.8° of roll |
| One side raised (or dropped into a rut) to reach wing-tip contact, rear track | 189 mm static; 90 mm allowing 2x dynamic overshoot |
| Aircraft CG relative to the tray contact | About 48 mm below (nominal); level at the high bound |

- **Level ground.** The sideways acceleration needed to lift the inner wheels (0.83 g or more) is above the friction available from the tyres on grass (about 0.4-0.6, assumed). On level ground the dolly slides sideways before it can tip.
- **Uneven ground.** A rut or bump 50 mm deep under one side rolls the dolly about 7°. Reaching wing-tip contact takes a 189 mm drop held steadily, or about 90 mm if the roll overshoots to twice the static angle.
- **Aircraft on the trays.** The aircraft's CG is at or below the tray contact, so sideways acceleration cannot roll it off the trays; it can only slide. It is held sideways by friction on the TPU covers, and the fuselage sides are about 34 mm from the tray inner edges (fuselage width assumed 160 mm).
- **Near lift-off.** Once the wing carries most of the weight, roll is controlled by the ailerons, as for any wheeled take-off.

## Method

- **Combined CG.** Dolly and aircraft masses and CG positions are summed (tables below). The tip axis is the line through the front and rear wheel contacts on one side. It is 228 mm from the centreline at the combined-CG station, because the combined CG sits 75% of the way forward from the rear axle.
- **Static stability factor.** The lateral distance from the combined CG to the tip axis, divided by the CG height. This is the sideways acceleration, in g, that lifts the inner wheels; its arctangent is the roll angle at which the loaded dolly tips over.
- **Wing-tip contact.** Roll about the wheel line until the lowest point of the wing tip touches the ground. That point is the tip trailing edge, 339 mm above ground at rest (wing underside on the 5° trays, no dihedral, 220 mm tip chord), 753 mm outboard of the tip axis.
- **One side raised.** The roll angle is the arctangent of the height difference over the track. Raising both wheels on one side gives the full angle. A single wheel gives less, because the other axle stays level.

## Inputs

### Dolly

| Item | Mass | CG (x from front axle, height) |
|---|---|---|
| PVC, 2632 mm of DN25 at 0.33 kg/m (assumed) | 0.87 kg | Per piece, from the cut list |
| Printed parts, Fusion solid volumes x PETG 1.27 g/cm3 x 50% effective fill (assumed) | 1.0 kg | Per part, Fusion body centres |
| Wheels, 4 x 340 g (rim 131 g, tyre 185 g, two 608 bearings), plus axle hardware, 4 x 135 g (M8 threaded rod, end caps, nuts, washers and spacers; estimated) | 1.90 kg | Axles, 110 mm above ground |
| **Dolly total** | **3.8 kg** (3.3-4.4 kg over the fill and pipe-mass bounds) | 261 mm aft of the front axle, 158 mm above ground |

### Aircraft

| Item | Value |
|---|---|
| Mass | 4.0 kg (flying mass); 5.5 kg (MTOW) also checked |
| CG station | 65 mm aft of the wing root leading edge (25% MAC), 3 mm behind the ramp face at rest |
| Wing underside at the CG station | 352 mm above ground (tray top plus 2 mm TPU cover) |
| CG height | 50 mm below the wing underside (302 mm above ground), from the mass build-up below. 0 mm and 100 mm below are also checked |
| Half-span | 980 mm |
| Propeller | 12 in disc, hub 396 mm above ground at rest, motor station 293 mm from the centreline |

The aircraft CG height comes from a mass build-up at 4.0 kg, measured from the wing underside (positive up):

| Item | Mass | Height |
|---|---|---|
| 6S4P Li-ion battery, on the fuselage floor | 1.5 kg | -105 mm |
| Wing with servos | 0.9 kg | +18 mm |
| Motors, ESCs and propellers | 0.55 kg | 0 mm |
| Fuselage shell and tail | 0.6 kg | -58 mm |
| Avionics and wiring | 0.45 kg | -50 mm |
| **Aircraft** | **4.0 kg** | **about -50 mm** |

### Cases

| Aircraft mass | Aircraft CG below wing underside | Combined CG height | Static stability factor | Tip-over roll angle |
|---|---|---|---|---|
| 4.0 kg | 50 mm (nominal) | 232 mm | 0.98 g | 44° |
| 4.0 kg | 0 mm | 258 mm | 0.89 g | 41° |
| 4.0 kg | 100 mm | 207 mm | 1.11 g | 48° |
| 5.5 kg | 50 mm | 244 mm | 0.94 g | 43° |
| 5.5 kg | 0 mm | 273 mm | 0.84 g | 40° |
| 5.5 kg | 100 mm | 214 mm | 1.07 g | 47° |

The worst case over all aircraft and dolly-mass bounds is 0.83 g (5.5 kg aircraft with its CG at the wing underside, light dolly).

## Assumptions to Confirm

| Assumption | Effect |
|---|---|
| Aircraft CG 50 mm below the wing underside | Bracketed 0-100 mm in the cases above; does not change the result |
| No wing dihedral; 220 mm tip chord | Dihedral raises the tips and increases the 24° wing-tip contact angle |
| Grass friction coefficient about 0.4-0.6 | Sets whether the dolly slides before it tips on level ground |
| Roll overshoot at most 2x the static angle over a bump | Sets the 90 mm one-side drop figure |

Confirm on the built dolly with a tilt test: with the aircraft seated (unpowered), raise both wheels on one side until the dolly is rolled about 15°, and check that the aircraft stays seated on the trays without sliding and that the lower wing tip is still clear of the ground.
