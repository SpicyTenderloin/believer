# Examples and Verification Methods

The rewrites below take real Believer requirements and show what the checklist does to them. Numbers marked `(TBD)` are placeholders chosen to show the form. They are not decisions, and must not be copied into an SRD without the user agreeing the value.

## A complete row

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-DOL-02 | During separation, the dolly shall not contact the airframe, propellers or control surfaces. | Contact at separation happens at the lowest airspeed of the flight, when the aircraft has the least control margin, and can damage a propeller or deflect the aircraft. Source: Derived from the launch concept (Section 3c). | T - side and rear video and the ULog accelerometer show no contact from release until the dolly stops, on 3 consecutive launches (TBD) |

## Rewrites

### Compound and untestable: REQ-DOL-01

> The dolly shall support the aircraft in a stable attitude throughout the ground-roll acceleration, without inducing porpoising, yaw wander, a tendency to nose over, or tipping sideways.

Problems: "stable" and "tendency" cannot be measured (check 6). Four requirements share one "shall" (check 1). Yaw wander may not be the dolly's doing at all: on 2026-12-13 the left pull came from the aircraft's power-on yaw, so a heading requirement on the dolly alone needs a condition that removes the aircraft's contribution (check 17).

Split into separate requirements, for example:

- *Sideways:* While carrying the aircraft at up to 5.5 kg, the dolly shall remain on all four wheels under a steady sideways acceleration of at least 0.5 g (TBD).
  Verification: A - stability analysis shows a tipping threshold above 0.5 g; then T - tilt test with the aircraft seated: no wheel lifts at 26.6° tilt (tan 26.6° = 0.5).
- *Pitch:* During the ground roll, until the tail lifts, the dolly shall hold the aircraft's pitch attitude within ± 3° (TBD) of its resting attitude.
  Verification: T - ULog `vehicle_attitude` pitch over the ground roll, on 3 runs.
- *Heading:* With symmetric thrust and the rudder neutral, the dolly shall deviate no more than 10° (TBD) from its starting heading over a 30 m ground roll.
  Verification: T - ULog heading over the first 30 m, on 3 runs, after the aircraft's left pull is corrected.

### Adjective as the requirement: REQ-DOL-20

> The dolly shall operate reliably on standard grass runway surfaces at the project's flying sites (BNEMAC, TMAC), including some unevenness (REQ-DOL-14).

"Reliably" needs a count. Rewrite: The dolly shall complete 10 (TBD) consecutive ground runs on the BNEMAC main grass strip without a failure that needs repair before the next run.
Verification: D - run log of 10 consecutive runs, each with a post-run inspection.

### Missing factor: REQ-DOL-12

> The dolly and its wheels/axles shall be rated for the aircraft's MTOW (5.5kg, Section 3a) plus dynamic loading from an uneven grass surface.

"Dynamic loading" has no value. Rewrite: Each wheel, axle and fitting shall carry 3 times (TBD) its static share of the 5.5 kg aircraft plus dolly weight without permanent deformation.
Rationale: a load factor covers bumps on grass that were not measured; 3 is a placeholder until the bump spec (REQ-DOL-14) is set. Verification: T - static load at 3 times the share for 1 min, no measurable set.

### Intent, not a requirement: REQ-DOL-30

> The dolly shall be usable alongside the existing assisted hand launch ... which remains available as a fallback - not necessarily a mandatory replacement for it.

"Not necessarily a mandatory replacement" states intent; it belongs in the ConOps. The verifiable part is: Use of the dolly shall not require any change to the aircraft that prevents an assisted hand launch.
Verification: I - no dolly-related hardware remains on the aircraft, and the hand-launch pre-flight checklist runs unchanged.

### Escape clause and vague size: REQ-PDB-50 and REQ-PDB-51

> The board shall be reasonably compact and lightweight given its component count ...

Rewrite with the reference as the limit until the bay check is done: The board shall weigh no more than 60 g (TBD) and fit within 84 x 78 x 12 mm (TBD). Verification: I - scales and calipers.

> ... all high-current connections shall be connectorised, not hard-wired, where practical.

"Where practical" lets anything pass. Either list the connections that must be connectorised (battery input, four motor outputs) or remove the clause.

### Explanation inside the requirement: REQ-PDB-11

> ... each rated for a continuous current of at least 40A. Two ports are committed to the motors (one each); the remaining two are spare capacity ...

The requirement itself is good: a count, a connector type and a current with a limit direction. The sentences about port use are rationale: move them to the Rationale column.

### Outcome you cannot see: REQ-CAM-03

> The mount shall hold the camera's line of sight stable in flight, without vibration-induced blur affecting object detection.

Rewrite against something measurable at the mount: In cruise at 20 m/s, vibration at the camera mount shall not exceed 0.5 g RMS (TBD) between 20 and 200 Hz. Or against the image: motion blur shall not exceed 1 pixel (TBD) at 1/500 s. Verification: T - accelerometer or image sample from a cruise leg.

### A regulatory limit worth stating

The aircraft's take-off mass in any approved configuration shall not exceed 6.5 kg (TBD).
Rationale: above 7 kg the MAAA heavy-model permit applies (MOP015), and CASA's under-7 kg treatment of education and research flying is believed to end there too; 0.5 kg covers mass growth between weighings. Source: regulation. Verification: I - weighed take-off mass recorded in each flight test report.

## Choosing the verification method

Use the cheapest method that gives objective evidence.

| Method | What it is | Typical Believer use |
|---|---|---|
| **I** Inspection | Looking at or measuring the item or its records, with no operation | Connector types, labels, dimensions, mass on scales, CG mark, parameter file contents, presence of a part |
| **A** Analysis | Calculation, model or simulation, including similarity to an item already proven | Structural margins, CG envelope, tipping threshold, stall and lift-off speeds, link budget, powertrain model |
| **D** Demonstration | Operating the item to show it works, pass or fail, without measuring much | Single-person carry, assembly without tools, failsafe engages on switch, dolly recovered and reused |
| **T** Test | Operating the item under controlled conditions and measuring the result against a criterion | Thrust stand, battery capacity, static load, ULog-measured speeds and attitudes, temperature rise |

Rules:

- Safety-critical requirements (failure could injure someone or lose the aircraft) are verified by test. If analysis is used instead, the rationale says why.
- Analysis may come before test. Write both: `A, then T - ...`.
- The pass criterion names the measurement, its source (instrument or ULog topic), the threshold and the number of repeats.
- Demonstration is pass or fail. If a number decides the result, it is a test.
