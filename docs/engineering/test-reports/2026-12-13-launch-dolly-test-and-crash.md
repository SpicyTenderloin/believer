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

The dolly carried the approximately 4 kg Believer over uneven grass through two ground runs and a third run that the pilot extended into a takeoff. The aircraft left the dolly after about 16 m, dropped by about 0.2 m, then climbed away at about t = 11.5 s. The log shows a sharp jolt at the bottom of the drop, possibly a brief touch on the ground. It stayed banked to the left for the whole full-throttle climb, reached about 33 m, and hit the ground at t = 32.2 s about 46 m from where it started.

The log shows the roll was to the left and worst at full throttle. The pilot held right stick for most of the climb and could only bring the wings level after reducing throttle. The maiden flight had the same left tendency, so the change to counter-rotating propellers did not cure it. The dolly also turned left under power on each ground run and straightened once the throttle closed. The maiden flight log shows that power yaws the nose left and the sideslip then rolls the aircraft left. Unequal thrust is the more likely cause than misaligned motors, but neither has been measured. The full investigation is in the [maiden flight report](2026-10-11-maiden-flight.md#lateral-control-and-propulsion-effects).

The log is consistent with repeated stalls during hard pull-ups, as the pilot suspected, but does not prove them.

The dip after release came from leaving the dolly at about stalling speed and then letting the elevator go to neutral. Up elevator applied just before release probably triggered the early departure. Throttle was already full, and the log shows no sign of the dolly catching the aircraft.

The aircraft had enough thrust to accelerate itself and the dolly, despite club members' doubts. It started rolling at 60 to 74% throttle and reached 8.9 m/s in 15.9 m. That was too slow to fly away cleanly, and reaching 12 m/s needs an estimated 31 m at full throttle. The 109 m main strip has room for that and for stopping, if the run starts near one end. See *Takeoff Performance on the Dolly*.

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
| Maximum ground speed on the dolly | 5.3 m/s | 8.4 m/s | 8.9 m/s |
| Distance under power | 12.1 m | 15.8 m | 15.9 m, to leaving the dolly |
| Heading change under power | 32° left | 51° left | 6° left, then 31° right with right rudder |
| Heading change after throttle closed | 4° left over 9 m | 18° left over 19 m | - |
| Sideways deviation from the initial line | 2.4 m left at throttle close, 7.6 m left at stop | 2.7 m left at throttle close, 19.5 m left at stop | 1.0 m left at most |
| Rudder | None | Small inputs, up to 26% right | Up to 54% right |

![Heading change against distance rolled for the three runs](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/ground-run-heading-2026-12-13.png)

The pilot suspected uneven grass. That may have contributed, but runs 1 and 2 started in nearly opposite directions (346° and 185°) and both turned left at about 3° per metre under power, falling to 1° per metre or less afterwards. A misaligned wheel or sloping ground would be expected to keep turning the dolly after the throttle closed. This points to something that depends on power, such as unequal thrust. Right rudder was enough to overcome it on run 3.

### Takeoff Performance on the Dolly

Before the runs, club members thought the dolly was too heavy for the aircraft to accelerate. They also advised that a takeoff should not need 100% throttle. The pilot's view is that the aircraft accelerated itself and the dolly well enough, and that leaving within about 15 m is acceptable.

| Claim | What the log shows |
|---|---|
| Not enough thrust to accelerate the dolly | Not supported. It rolled from 60 to 74% throttle and reached about 3.3 m/s² at full throttle |
| Takeoff should not need 100% throttle | Less throttle works but needs much more room: an estimated 70 m to reach 12 m/s at 80% throttle, against 31 m at 100% |
| The aircraft can reach a sufficient takeoff speed within about 15 m | Partly supported. It left after 15.9 m, but at 8.9 m/s ground speed, which was too slow: it dipped by about 0.2 m. Reaching 12 m/s needs an estimated 31 m |

![Throttle, acceleration, speed and distance for the three ground runs](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/ground-run-acceleration-2026-12-13.png)

Runs 1 and 2 are shown until the throttle was reduced, and run 3 until the aircraft left the dolly. Distances are measured from first movement to those points, so they are shorter than the distances under power in the table above.

| | Run 1 | Run 2 | Run 3 (takeoff) |
|---|---|---|---|
| Throttle when it first moved | 60% | 63% | 74% |
| Estimated thrust when it first moved | 1.7 kgf | 1.7 kgf | 2.5 kgf |
| Average throttle while rolling | 70% | 92% | 97% |
| Average acceleration | 1.3 m/s² | 2.5 m/s² | 2.6 m/s² |
| Peak acceleration | 1.7 m/s² | 3.3 m/s² | 3.4 m/s² |
| Speed reached | 5.0 m/s | 8.0 m/s | 8.9 m/s |
| Distance | 8.9 m | 11.2 m | 15.9 m |
| Time | 3.8 s | 3.1 s | 3.4 s |

**Getting it moving.** Breaking away took about 45% of full static thrust on runs 1 and 2, and about 65% on run 3. Throttle percentage overstates this, because thrust rises faster than throttle: 60% throttle gives only about 40% of full thrust. Why run 3 needed more is not known; the wheels may have been sitting in a dip. Once rolling, about 1.1 kgf was enough to keep it moving, or roughly 50% throttle.

**Mass and rolling resistance are estimates.** Neither was measured directly. They were fitted to the acceleration under power and the slowdown after the throttle closed on runs 1 and 2, using the [U5 thrust stand data](2026-09-30-u5-kv400-thrust-stand-characterisation.md):

| Estimate | Value | Check |
|---|---|---|
| Aircraft and dolly together | About 7.8 kg | The parts estimate is 7.1 kg: 4.0 kg aircraft and 3.1 kg dolly without tyres |
| Dolly, without tyres | 3 to 4 kg | Weigh it to confirm |
| Rolling resistance on bare rims | 0.14 of the weight on the wheels | The dolly concept analysis assumed 0.20 |
| Resistance to first movement | 0.2 to 0.3 of the weight | From the thrust when each run first moved |

With these values the model gives 15.2 m for run 3, against 15.9 m measured. It underestimates run 1, giving 7.2 m against 8.9 m, so its reduced-throttle distances are probably too long.

**Estimated ground roll on bare rims, level ground and no wind:**

| Throttle | To 8.9 m/s | To 11 m/s | To 12 m/s |
|---|---|---|---|
| 100% | 15 m | 25 m | 31 m |
| 90% | 20 m | 34 m | 43 m |
| 80% | 31 m | 54 m | 70 m |

A headwind shortens these: 3 m/s would cut the 31 m to about 18 m.

**Dolly weight.** The members' concern has some basis. The dolly is nearly half the total mass, and removing 1 kg would shorten the roll to 12 m/s from about 31 to 25 m. That is worth having, but it is not needed for the aircraft to take off.

**Throttle.** Full throttle gives the shortest roll, and the motors were within their current rating. It has two costs: there is no thrust in reserve, and the left yaw is strongest at full power and low speed. The yaw is a better reason than the dolly's weight to want less throttle, and the fix is to correct its cause (CTL-11).

**Tyres.** The dolly ran on bare 144 mm rims. The design has 220 mm tyres, which should roll more easily over grass and bumps. They also add about 0.74 kg, so the estimated roll to 12 m/s is about 33 m if they cut rolling resistance by 20%, and 37 m if they do not cut it at all. They would need to cut it by roughly 30% to shorten the roll. The likelier benefits are easier starting and a smoother run. This needs a test.

**Is the distance acceptable?** Yes, if the run starts near the end of the main strip and uses full throttle. The runway was measured from the [aerial image of the field](../../operations/site-imagery/bnemac-field-aerial-2026-06-22.jpg):

![Mown runway area with measured lengths and the three ground runs](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/runway-measurement-2026-12-13.png)

Nearmap image, 2026-06-22. The dashed line is the mown edge, traced by eye. Arrows show the straight run with 5 m clear on each side. Circles mark where each run started. Headings are true. A [copy without the runs, with headings marked](../../operations/site-imagery/bnemac-runway-headings.png), is kept with the site imagery.

| | Value |
|---|---|
| Main strip, straight run | 109 m, on about 351° or 171° |
| Main strip width | About 34 m at the northern end and 25 to 29 m at the southern end |
| Cross strip, straight run | 58 m, on about 252°, away from the clubhouse only. Starts 5 m in front of the fence |
| Mown grass ahead of run 3 at its start | 55 m |

The test for a safe takeoff is room to reach flying speed and still stop if something goes wrong. Stopping from 12 m/s takes up to an estimated 57 m with the throttle closed, since the dolly has no brakes. The model overestimates the stop on run 2, so the real distance may be shorter.

| Takeoff at 12 m/s, no wind | To reach 12 m/s | To reach 12 m/s, then stop | Fits the 109 m strip? |
|---|---|---|---|
| 100% throttle | 31 m | 88 m | Yes, from near the end |
| 90% throttle | 43 m | 100 m | Barely |
| 80% throttle | 70 m | 127 m | No |

The 58 m cross strip has room to reach 12 m/s at full throttle, but not to stop from that speed afterwards.

Run 3 started partway along the strip and crossed it diagonally. It had room to reach 12 m/s, but not to stop from that speed before the mown edge. Start the next run near one end of the main strip and point along it, if the wind allows. The dolly must also track straight, because it drifted up to 2.7 m sideways under power on these runs, and run 2 stopped about 5 m from the fence in front of the clubhouse.

### Separation

| t (s) | Event |
|---|---|
| 7.2 | Dolly starts to roll |
| 8.0 | Full throttle, held until the start of the flight's climb |
| 10.25 to 10.6 | Elevator goes from neutral to 15 to 18% up. Nose rises from 5° to 6° |
| 10.4 | Leaves the dolly at 8.9 m/s ground speed and about 8 m/s indicated. Forward acceleration jumps from 0.33 to 0.65 g and wheel vibration fades |
| 10.5 | Nose starts to fall at about 12°/s |
| 10.7 to 10.8 | Elevator back to neutral. The nose falls faster, reaching 33°/s |
| 10.9 to 11.0 | Nose 4° down. Wing lift is down to 38% of the aircraft's weight and it is sinking at more than 1 m/s |
| 11.0 | Full up elevator |
| 11.1 | Sharp jolt of about 10 g upward, lasting about 0.03 s. The sinking stops. A smaller jolt of about 4 g follows 0.1 s later |
| 11.5 | Starts to climb at about 13 m/s ground speed, still with full back stick |
| 12.0 | 23° nose up, already banked 45° left |

#### Cause of the Dip

![Throttle, elevator, pitch, forward acceleration and load at separation](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/separation-2026-12-13.png)

Forward acceleration and load are smoothed over about 0.1 s, so the jolt's peak of about 10 g appears lower here.

The height lost was only about 0.2 m. The aircraft left the dolly too slowly, probably because up elevator was applied early, and the elevator then went to neutral when it was still needed.

| Possible cause | Finding |
|---|---|
| Throttle | Not a cause. It was full from t = 8.0 s, 2.4 s before release, and motor current was steady at 32 A. The pilot recalled climbing after increasing throttle, but the recovery came from full up elevator |
| Elevator before release | Probably triggered the early release. The elevator was neutral for the whole roll until about 0.15 s before release, then went to 17% up. The nose rose about 1° and the aircraft left the dolly |
| Elevator after release | Main cause. The nose fell steadily with 18% up elevator and faster once the elevator went to neutral. On the maiden flight the autopilot held 8 to 15% up elevator on average in level flight at 11 to 14 m/s, and close to neutral only above about 16 m/s |
| Speed | Main cause. The aircraft left at about 8 m/s indicated, against 8.2 to 10.0 m/s for the maiden flight's power-off stalls and a design target of 11 to 13 m/s. It had just enough lift at 5 to 6° nose up, so losing 10° of pitch removed most of it |
| Dolly | Probably contributed. The aircraft stayed at its resting angle of about 5°, rather than settling at a lower angle as the design assumes, so it was already close to lifting off before the elevator was applied |

**Without the early elevator** the aircraft would probably have stayed on the dolly only a few tenths of a second longer and left about 1 m/s faster. This is an estimate from the dolly design data: lift at 5° is about 84% of that at 6.4°, so it needs about 9% more airspeed. That would still be near or below the bottom of the 11 to 13 m/s target, so the tray angle matters as well as the elevator. Run 2 does not settle it: the elevator stayed neutral and the aircraft stayed on the dolly at up to 8.3 m/s ground speed, but that is slower than the 8.9 m/s release and throttle was already being reduced.

**Ramp lip.** Club members suggested the lip delayed release. The log does not support that: release was early, and forward acceleration rose smoothly with no sign of the aircraft catching. The nose did start to fall within 0.1 s of release, so a light touch cannot be ruled out. Check the lip for marks before changing it.

**The jolt at t = 11.1 s.** The aircraft may have briefly touched the ground. The pilot does not recall it dropping all the way to the ground, but considers it possible. The log fits a touch of the rear belly or tail on the grass:

- The aircraft was sinking at about 1.5 m/s and stopped within about 0.05 s. GPS shows the same change, from 1.2 m/s down to 0.5 m/s up between its readings either side.
- The jolt was upward and rearward together (about 10 g and 3 g), and ground speed dipped slightly. Wing lift at that speed could not produce this.
- Height then stayed level for about 0.3 s, about 0.2 m below its height on the dolly. The belly's height on the bare rims is estimated at 0.16 to 0.2 m, not measured.

A strike on the dolly is unlikely. The pilot does not think it happened, and the aircraft was by then an estimated 0.8 to 1.7 m ahead of where the dolly would have been. Motor current did not rise, so there is no sign of a propeller strike.

This cannot be settled now. No video was taken, and any marks from a ground touch could not be told apart from the crash damage.

**The recovery caused the next problem.** Full up elevator was held for about 0.5 s. The nose reached 25° up at only about 12 m/s indicated, and the aircraft was banked 45° left by t = 12.0 s.

**For the next launch:**

- Keep the 5° trays. Changing the angle means reprinting them, and a lower angle needs more runway: an estimated 50 m to lift off at 3°, against 33 m at 5°. That is right at the 50 m abort point.
- Let the aircraft leave the dolly on its own, rather than pulling it off.
- Use Stabilized, holding about 5° nose up from the start of the roll (see below). In Manual, a natural separation would still need the pilot to add up elevator at the right moment.

The procedure is in the [flight manual](../../operations/manual.md), Section 8.

#### What Stabilized Would Have Done

The run was flown in Manual. Feeding its recorded motion through PX4's Stabilized control calculations, with the current gains, shows what that mode would have commanded:

| t (s) | What was happening | Used in Manual | Stabilized, stick centred | Stabilized, holding 5° nose up |
|---|---|---|---|---|
| 10.5 | Just left the dolly, 6° nose up | 18% up elevator | 31% down | 1% up |
| 10.7 | Nose falling | 2% up | 12% down | 21% up |
| 10.9 | 2° nose down | 33% up | 17% up | 52% up |
| 11.7 | 14° left bank | 3% right aileron | 100% right | 100% right |

- Holding 5° nose up would have put in up elevator as soon as the nose fell, when the pilot had returned to neutral.
- A centred stick would have made the dip worse, because it commands level pitch.
- It would have opposed the left roll with full aileron straight away. Whether that would have been enough is not known.
- **Steering is the weak point.** The dolly ran straight with about 40% right rudder at 6 m/s. Full rudder stick in Stabilized would have given about 44% at that moment.

This shows the commands only. With different commands the aircraft would have moved differently, so it does not show that the crash would have been avoided.

### Loss of Control

![Height, roll, stick, throttle and load through the flight](../../assets/test-reports/2026-12-13-launch-dolly-test-and-crash/flight-time-series-2026-12-13.png)

**Full throttle, t = 11.5 to 22.5 s.** The aircraft was banked left for the entire climb, by 36° on average and up to 67°. The roll stick was never left of centre and averaged 42% right.

**Reduced throttle, from t = 22.6 s.** With throttle cut to about 72% and right stick held, the aircraft rolled from 55° left to 34° right in 3 s. This was the only time the wings came level. The pilot then applied left stick from about t = 25.7 to 27.3 s. The aircraft passed through level at about t = 26.3 s and rolled on to about 80° left by t = 28 s, with the stick near centre for the last part of the roll. The first part of this input fits levelling the wings. The pilot does not remember the reason for it.

**Final descent, from t = 28.4 s.** Height peaked at about 33 m with indicated airspeed near 8 m/s. The nose fell to 45° down. The stick was fully left from about t = 30.3 to 30.9 s, when the aircraft was already banked steeply left. The pilot does not remember this input, so the reason is not known. Full back stick and then full right stick followed, but the aircraft rolled rapidly left through inverted and hit the ground at t = 32.2 s (31 g recorded).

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

- The tall leading-edge lip may have delayed release. Review it before another launch. (The log does not support a delay - see *Cause of the Dip*.)
- The dolly looked too heavy for the available thrust, and a takeoff should not need 100% throttle. (See *Takeoff Performance on the Dolly*.)
- Lower priority, to save weight: carbon-fibre frame members and axles, and polystyrene wheels.
- Club members considered the airframe repairable.

## Conclusions and Limitations

**Shown:** the dolly carries the aircraft over uneven grass without tipping, and can launch it. The aircraft has enough thrust to accelerate both. The aircraft has a left roll tendency that increases with throttle and is not cured by counter-rotating propellers.

**Not shown:** clean separation from the dolly, repeatability, the cause of the left roll, whether the wing stalled, or whether the repaired airframe would be airworthy.

**Test planning.** Deciding to fly during the session took the test beyond its planned scope. Future ground tests should state the stopping point in the briefing and end there. Flight should be a separate decision, with its own readiness review and an agreed flight mode. The operating manual already specifies Stabilized as the normal launch mode, and the pilot also proposed evaluating it for future launches.

**Video.** No video was taken, so the release, the possible ground touch and the crash can only be reconstructed from the logs and from memory. Every future test should be filmed, however small.

## Actions Taken

- Onboard logs and parameters backed up (`docs/operations/backups/`).
- Filming every test is now a requirement in the [flight manual](../../operations/manual.md), Section 8.
- No repairs or other corrective actions are recorded yet.

## Outstanding

**Required before the next flight:**

- Photograph the aircraft as recovered (joiner fracture and mounts, wing roots, tail, nose, nacelles), then assess whether it can be repaired. Recovering the existing airframe is preferred.
- Measure the thrust of the left and right drives separately, each with its own motor, ESC and propeller.
- Repair or replace the right motor's bad bearing. It was due before this flight and was not done.
- Check lateral balance, aileron neutral positions and wing alignment, including for damage that predates the crash.
- Test the avionics, battery and propulsion electronics before reuse.
- Check the pitot-static system against a reference airspeed.
- Load and verify a horizontal geofence, or set `GF_MAX_HOR_DIST`.

**Investigation, not blocking:**

- Weigh the dolly, with and without tyres. Repeat a ground run with the tyres fitted and compare the throttle at first movement, acceleration and slowdown.

Full detail and task tracking: [`docs/engineering/build-checklist.md`](../build-checklist.md). Provenance and decision history: [`AI-context/project-notes.md`](../../../AI-context/project-notes.md).
