# Report Variants

All variants use the house template in `AI-context/test-report-format.md`. This file lists what each kind of session adds, as checklists to run before calling a draft done. Sources: MIL-HDBK-831A, DI-NDTI-80809B, ECSS-E-ST-10-02C and -03C, GSFC-STD-7000B, NASA AFRC flight test practice, ICAO Annex 13 and ATSB (via `../../system-requirements/references/aerospace-practice-research.md`).

## Every report

- [ ] Header Purpose links the plan and lists the requirement IDs exercised
- [ ] Header Status gives the outcome and what the report is based on (logs, video, debrief)
- [ ] Time reference stated if log times are quoted (t = seconds since arming, in which log; local and UTC)
- [ ] Configuration table includes weighed mass, CG, firmware, parameter file, propulsion and battery identity, known defects, and differences from the plan or flight configuration
- [ ] Log table: file, duration, content
- [ ] Departures From the Plan, or "None"
- [ ] Every finding cites its evidence and uses the evidence tiers
- [ ] Prediction vs result, with the difference explained
- [ ] Video linked, or its absence explained
- [ ] Requirement Verdicts table when requirements were exercised; Not tested items listed
- [ ] Actions Taken ("None" if none)
- [ ] Outstanding items each start with a verb and name the finding they come from
- [ ] SRD Verification Status, open items, build checklist and CHANGELOG updated in the same commit

## Bench and characterisation tests

Thrust stand, battery capacity and internal resistance, motor and ESC temperature, servo load, static load, bench failure-mode runs.

- [ ] Instrument table: instrument, model, range, resolution, calibration status or check (for example "load cell checked against a 1 kg mass")
- [ ] Accuracy is good enough for the criterion: ideally the instrument error is a third of the tolerance or less. If not, say so in Limitations
- [ ] Supply: battery or bench supply, voltage under load
- [ ] Ambient conditions that affect the result (temperature, air density for thrust)
- [ ] Fixture and mounting, with a photo
- [ ] Repeats and spread: give the number of runs and the scatter, not only the best run
- [ ] Results in a table with units, and a plot with the criterion or prediction drawn on it
- [ ] What was not measured (temperature, sustained duration, RPM range) stated in Limitations
- [ ] Model update: when the data recalibrates the powertrain model or another analysis, say what changed

## Ground and flight tests

Ground runs, launch dolly runs, taxi tests, maiden and envelope flights.

- [ ] Pilot in command, observers and roles in Attendees
- [ ] Weather: wind speed and direction, temperature; say whether measured on site or estimated (PX4's wind estimate depends on the airspeed sensor)
- [ ] Site and runway or strip used, and the take-off heading
- [ ] Flight modes, failsafe and geofence settings as flown
- [ ] Test points: planned vs achieved, in a table (point, target, tolerance, achieved, in tolerance, `t` window)
- [ ] Termination or abort criteria from the plan, and whether any was reached
- [ ] Phase-by-phase timeline from `vehicle_status.nav_state` or equivalent
- [ ] Post-flight inspection findings
- [ ] Outstanding split into "Required before the next flight" and "Investigation, not blocking"
- [ ] Clearance for the next step of the build-up stated: the next test can proceed, proceed with conditions, or not

## Incidents

Any session with damage, injury, loss of control, a flyaway or an unplanned flight. Added to the ground or flight checklist, not instead of it.

- [ ] Summary gives the sequence and damage in one paragraph before any analysis
- [ ] Sequence of Events table: log `t`, local time, source (log, video, pilot, witness), event. Facts only
- [ ] Aircraft state at the time: mode, throttle, airspeed and ground speed, attitude, altitude, battery
- [ ] Configuration at the time, including deferred defects
- [ ] Analysis subsections, one per question, each ending with its tiered conclusion
- [ ] What would have happened otherwise, where it helps (for example what Stabilized would have commanded)
- [ ] Damage recorded with photos, in a Damage subsection
- [ ] Contributing Factors table, graded, with evidence and no new facts
- [ ] Actions Taken includes safety actions already done (grounded, part replaced, procedure changed)
- [ ] "Required before the next flight" gives the return-to-flight conditions
- [ ] Questions that stay open are stated as open, not answered by assumption

## Inspections and reviews

Airworthiness inspections, club or external reviews.

- [ ] Area / Observation table, with who made each observation
- [ ] Each observation's disposition: accepted and actioned, accepted with a build-checklist task, or noted
- [ ] No Requirement Verdicts table unless the inspection was the verification method (I) for a requirement
