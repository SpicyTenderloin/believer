# Test Report - Launch Dolly Test and Crash

| | |
|---|---|
| **Date** | 2026-12-13, 08:17 to 08:28 Brisbane local time (22:17 to 22:28 UTC on 2026-12-12 by the aircraft's own clock) |
| **Location** | BNEMAC field, Fitzgibbon QLD, grass runway |
| **Attendees** | Julian Williams (pilot); Senior BNEMAC Members |
| **Purpose** | Ground test of the launch dolly carrying the aircraft over grass. Flight was not part of the plan |
| **Status** | Dolly launched the aircraft. Unplanned 21 s flight in Manual mode ended in a crash with substantial structural damage. Based on the onboard logs, the pilot's debrief and club members' feedback |

Unless stated otherwise, t is seconds since arming in the flight log, `22_27_13.ulg`. Roll and stick values are positive to the right.

## Summary

The dolly carried the approximately 4 kg Believer over uneven grass through two ground runs and a third run that the pilot extended into a takeoff. The aircraft left the dolly after about 19 m, dropped briefly, made hard contact, then climbed away at about t = 11.4 s. It stayed banked to the left for the whole full-throttle climb, reached about 33 m, and hit the ground at t = 32.2 s about 46 m from where it started.

The log shows the roll was to the left and worst at full throttle. The pilot held right stick for most of the climb and could only bring the wings level after reducing throttle. The maiden flight had the same left tendency, so the change to counter-rotating propellers did not cure it. The dolly also turned left under power on each ground run and straightened once the throttle closed. The maiden flight log shows that power yaws the nose left and the sideslip then rolls the aircraft left. Unequal thrust or misaligned motors would explain this, but neither has been measured and the cause remains open. The full investigation is in the [maiden flight report](2026-10-11-maiden-flight.md#lateral-control-and-propulsion-effects).

The log is consistent with repeated stalls during hard pull-ups, as the pilot suspected, but does not prove them.

The dolly can launch the aircraft. Clean release and repeatability are not demonstrated. The aircraft must not fly again until the damage is assessed and the left roll is explained - see *Outstanding*.

## Test Setup

| Item | Detail |
|---|---|
| Aircraft | Believer, approximately 4 kg, T-Motor U5 KV400 motors, counter-rotating propellers turning inwards: 12x6E on the left motor, 12x6EP on the right |
| Known defect | The right motor's bad bearing, found after the maiden flight, had not been repaired |
| Dolly | PVC launch dolly (`docs/engineering/launch-dolly.md`), wheels on bare rims without tyres |
| Flight mode | Manual for every run |
| Wind | No site measurement. PX4's in-flight estimate is about 8 m/s from the north-east, but it relies on an airspeed sensor that appears to read low (see *Airspeed*) |

| Log (`2026-12-12/`) | Duration | Content |
|---|---|---|
| `22_17_24.ulg` | 36 s | Throttle check to about 33%, then the aircraft moved by hand |
| `22_21_22.ulg` | 253 s | Ground runs 1 and 2 |
| `22_27_13.ulg` | 61 s | Run 3: takeoff, flight and crash |

Six short logs from the evening before (`09_13_07.ulg` to `10_07_30.ulg`) are stationary bench checks and are not analysed here.

## Findings

### Ground Runs

The pilot reported that the dolly wandered off line but held the aircraft securely over bumps and showed no tendency to nose over. The logs agree: roll stayed within 5° of level on all three runs.

| | Run 1 | Run 2 | Run 3 (takeoff) |
|---|---|---|---|
| Peak throttle | 81% | 100% | 100% |
| Maximum ground speed on the dolly | 5.3 m/s | 8.4 m/s | 10.6 m/s |
| Distance under power | 12.1 m | 15.8 m | 19.0 m, to leaving the dolly |
| Heading change under power | 32° left | 51° left | 6° left, then 34° right with right rudder |
| Heading change after throttle closed | 4° left over 9 m | 18° left over 19 m | - |
| Sideways deviation from the initial line | 2.4 m left at throttle close, 7.6 m left at stop | 2.7 m left at throttle close, 19.5 m left at stop | 1.0 m left at most |
| Rudder | None | Small inputs, up to 26% right | Up to 54% right |

![Heading change against distance rolled for the three runs](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/ground-run-heading-2026-12-13.png)

The pilot suspected uneven grass. That may have contributed, but runs 1 and 2 started in nearly opposite directions (346° and 185°) and both turned left at about 3° per metre under power, falling to 1° per metre or less afterwards. A misaligned wheel or sloping ground would be expected to keep turning the dolly after the throttle closed. This points to something that depends on power, such as unequal thrust. Right rudder was enough to overcome it on run 3.

### Separation

| t (s) | Event |
|---|---|
| 7.2 | Dolly starts to roll |
| 8.0 | Full throttle, held until the start of the flight's climb |
| 10.7 | Wheel vibration stops and the load on the aircraft falls: it is leaving the dolly, at 10.6 m/s ground speed |
| 10.8 to 11.1 | Nose drops from about 5° up to 4° down. Descent reaches 1.2 m/s. Back stick goes to full |
| 11.1 | Sharp 11 g contact |
| 11.4 | Lift-off at about 13 m/s ground speed, still with full back stick |
| 12.0 | 23° nose up, already banked 45° left |

The dip the pilot saw is the nose drop at t = 10.8 to 11.1 s. The height lost was only about 0.2 m. The log shows a contact but cannot show whether the aircraft hit the dolly's retaining lip or the ground. No video was taken, and the pilot could not say whether the wing touched the lip.

The pilot recalled climbing after increasing throttle. Throttle had already been full for 3 s. The recovery came from full back stick.

### Loss of Control

![Height, roll, stick, throttle and load through the flight](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/flight-time-series-2026-12-13.png)

**Full throttle, t = 11.5 to 22.5 s.** The aircraft was banked left for the entire climb, by 36° on average and up to 67°. The roll stick was never left of centre and averaged 42% right.

**Reduced throttle, from t = 22.6 s.** With throttle cut to about 72% and right stick held, the aircraft rolled from 55° left to 34° right in 3 s. This was the only time the wings came level. The pilot then applied left stick, and the aircraft rolled back left to about 80° by t = 28 s, with the stick near centre for the last part of the roll.

**Final descent, from t = 28.4 s.** Height peaked at about 33 m with indicated airspeed near 8 m/s. The nose fell to 45° down. The stick was fully left from about t = 30.3 to 30.9 s, when the aircraft was already banked steeply left; the reason is not established. Full back stick and then full right stick followed, but the aircraft rolled rapidly left through inverted and hit the ground at t = 32.2 s (31 g recorded).

![GPS track of the flight](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/flight-track-2026-12-13.png)

The pilot was also steering clear of the clubhouse during the flight.

### Evidence for a Stall

Seven times during the full-throttle climb, the aircraft snapped left at 100 to 133°/s, each time during or just after a load peak caused by back stick:

| t (s) | Peak load (g) | Roll rate (°/s) | Roll stick | Indicated airspeed (m/s) |
|---|---|---|---|---|
| 12.0 | 2.8 | -111 | 36% right | 11.9 |
| 13.5 | 3.9 | -101 | 10% right | 11.8 |
| 15.0 | 4.8 | -128 | 14% right | 11.0 |
| 16.5 | 4.6 | -128 | 13% right | 12.6 |
| 18.5 | 5.0 | -114 | 26% right | 12.5 |
| 20.1 | 5.3 | -133 | 8% right | 13.6 |
| 22.0 | 5.7 | -131 | 77% right | 14.0 |

The maiden flight stalled at 8.2 to 10.0 m/s indicated in level flight. On the same sensor, 11 to 14 m/s would support only about 1.2 to 2.9 g before stalling. The measured peaks are above that, so the left wing dropping in an accelerated stall fits the pattern well. It is not proven: airspeed is logged once a second, and angle of attack is not measured.

### Comparison With the Maiden Flight

| | Maiden flight, 2026-10-11 | This flight |
|---|---|---|
| Propellers | Same direction | Counter-rotating inwards: 12x6E left, 12x6EP right |
| Right motor bearing | Found bad in the post-flight inspection | Not repaired |
| Roll tendency | Left | Left |
| Roll rate with the stick centred, Manual mode | 18°/s left, at 65 to 85% throttle | 40°/s left at full throttle (1.3 s of data, includes the snaps above); 11°/s left at reduced throttle |
| Worse with throttle | Yes, per the pilot and partly supported by the log | Yes |

The tendency is in the same direction on both flights. Propeller torque, the suspected cause after the maiden flight, should largely cancel with counter-rotating propellers, so it is unlikely to be the main cause.

**The detailed investigation of the left roll is in the maiden flight report**, under [Lateral Control and Propulsion Effects](2026-10-11-maiden-flight.md#lateral-control-and-propulsion-effects), because nearly all the evidence comes from that flight's log. It found that power yaws the nose left, and the resulting sideslip rolls the aircraft left. The effect is strongest at high power and low airspeed, which is how this aircraft was flown after leaving the dolly.

This flight fits that pattern: sideways acceleration shows the nose left of the flight path in 8 of the 10 one-second averages between t = 12 and 22 s, and the dolly also turned left under power. The flight was in Manual mode with no rudder after about t = 15 s, so nothing was correcting the yaw. The flight is too short, and the manoeuvring too rough, to separate the effect of power from the yaw caused by the right aileron being held.

Both motors received identical commands on this flight, and no control-mixing, trim or PWM setting changed between the two flights. Any thrust difference would therefore come from the motors, ESCs or propellers.

Two known differences between the sides have not been measured. The right motor flew with its bad bearing, and the two propellers are different models. A dragging bearing would be expected to reduce thrust on the right and pull the aircraft right, so on its own it does not explain a tendency to the left.

Per-motor current and speed are not logged. Pack current was normal for two motors, at 23 to 34 A at full throttle; a 76 A spike at impact is consistent with the propellers striking the ground.

### Airspeed

PX4 marked the airspeed sensor as failed at t = 21.3 s and accepted it again at t = 31.8 s. The new `ASPD_FS_T_START` setting therefore works: on the maiden flight the sensor was never accepted again. Manual mode does not use airspeed, so this did not affect control.

The sensor appears to read low. Fitting the maiden flight's 1,370 airspeed samples to GPS velocity, with one scale factor and a constant wind, gives a best match when airspeed is multiplied by 1.32. That halves the mismatch, from 3.6 to 1.8 m/s. This flight is too short for its own estimate but points the same way. True stall speed could be roughly 30% above the figures in the maiden flight report. The stall comparison above is unaffected because it uses the same sensor on both sides.

### Telemetry, Mission and Geofence

- The aircraft reported losing the ground station twice during the ground runs, for about 32 s and 6 s, and again after the crash. The ground station received the aircraft's telemetry throughout (`docs/operations/backups/GCS Telemetry Log Backup/2026-12-14 21-45-05.tlog`), so only the ground-to-aircraft direction failed. Two of the three long dropouts on the maiden flight were the same.
- No mission, geofence polygon or rally points were loaded on the flight controller. This did not affect a Manual flight at this height and distance, but `GF_MAX_HOR_DIST` is 0, so there was no horizontal limit. The only geofence in force was the 120 m height limit.

### Damage

Initial visual inspection only. Photographs: TBD, to be added here.

| Area | Condition |
|---|---|
| Tail | Separated from the fuselage |
| Nose | Split |
| Wing roots and motor nacelles | Damaged |
| Aft carbon-fibre wing joiner | Snapped near its midpoint, inside the fuselage. The pilot attributes this to the impact |
| Forward wing joiner | Appears intact |
| Avionics, battery and propulsion electronics | Appear intact. Not tested. The flight controller kept logging until it was disarmed 28 s after impact |

### Club Feedback on the Dolly

- The tall leading-edge lip may have delayed release. Review it before another launch.
- Lower priority, to save weight: carbon-fibre frame members and axles, and polystyrene wheels.
- Club members considered the airframe repairable.

## Conclusions and Limitations

**Shown:** the dolly carries the aircraft over uneven grass without tipping, and can launch it. The aircraft has a left roll tendency that increases with throttle and is not cured by counter-rotating propellers.

**Not shown:** clean separation from the dolly, repeatability, the cause of the left roll, whether the wing stalled, or whether the repaired airframe would be airworthy.

**Test planning.** Deciding to fly during the session took the test beyond its planned scope. Future ground tests should state the stopping point in the briefing and end there. Flight should be a separate decision, with its own readiness review and an agreed flight mode. The operating manual already specifies Stabilized as the normal launch mode, and the pilot also proposed evaluating it for future launches.

## Actions Taken

- Onboard logs and parameters backed up (`docs/operations/backups/`).
- No repairs or other corrective actions are recorded yet.

## Outstanding

**Required before the next flight:**

- Photograph the aircraft as recovered (joiner fracture and mounts, wing roots, tail, nose, nacelles), then assess whether it can be repaired. Recovering the existing airframe is preferred.
- Measure the thrust of the left and right drives separately, each with its own motor, ESC and propeller.
- Repair or replace the right motor's bad bearing. It was due before this flight and was not done.
- Check lateral balance, aileron neutral positions and wing alignment, including for damage that predates the crash.
- Review the dolly's leading-edge lip and release, and check both dolly and wing for contact marks.
- Test the avionics, battery and propulsion electronics before reuse.
- Check the pitot-static system against a reference airspeed.
- Load and verify a horizontal geofence, or set `GF_MAX_HOR_DIST`.

**Investigation, not blocking:**

- The pilot's account of the left stick inputs at t = 26 and 30 s.

Full detail and task tracking: [`docs/engineering/build-checklist.md`](../build-checklist.md). Provenance and decision history: [`AI-context/project-notes.md`](../../../AI-context/project-notes.md).
