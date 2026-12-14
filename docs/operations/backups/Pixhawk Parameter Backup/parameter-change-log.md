# PX4 Parameter Configuration

Parameters intentionally set from the PX4 stock build. Auto-calibration values (set by QGroundControl) are listed separately at the end.

Values reflect `believer-parameters.params` in this folder, refreshed 2026-12-14 from the SD card after the 2026-12-13 launch dolly test. The file is the parameter set embedded in the flight log `2026-12-12/22_27_13.ulg`, plus the five values PX4 updated automatically after it (three magnetometer offsets and two flight counters), taken from `parameters_backup.bson`. It matches a QGroundControl export taken on 2026-12-12, apart from automatic calibration values and flight counters. The previous refresh (2026-10-11) was built from the maiden flight log. Flight mode assignment (`COM_FLTMODEx`) is documented in `docs/operations/manual.md` and `docs/engineering/ICD.md` rather than here.

Four settings changed between the maiden flight and the 2026-12-13 test: `ASPD_FS_T_START`, `BAT1_V_EMPTY`, `MIS_TKO_LAND_REQ` and `NAV_ACC_RAD`. No control-surface, mixing, motor-output or rate-gain parameter changed.

---

## Airframe

| Parameter | Value | Notes |
|---|---|---|
| `SYS_AUTOSTART` | 2100 | Generic Fixed Wing airframe. |
| `WEIGHT_BASE` / `WEIGHT_GROSS` | 4.0 (kg) | Aircraft mass, used to scale `FW_AIRSPD_MIN`/`STALL`/`TRIM` when both are above zero (CTL-09). First set to 3.8 on 2026-09-26 against the measured all-up weight with the MN3110 KV700 motors (no export was taken at that value, so it does not appear in the parameter history below). Updated to 4.0 on 2026-10-02 following the T-Motor U5 KV400 motor swap (PROP-11): +0.19 kg calculated from both motors' official datasheet/store-page masses including the supplied leads (+192g for the pair, rounded), not an independent weighing of the installed pair. |

## Board

| Parameter | Value | Notes |
|---|---|---|
| `SENS_BOARD_ROT` | 4 (Yaw 180°) | Corrects Pixhawk 6X orientation relative to aircraft body frame. |

## Power and Battery

| Parameter | Value | Notes |
|---|---|---|
| `SENS_EN_INA228` | 1 (Enabled) | Enables the INA228 driver for battery voltage and current telemetry via the Holybro PM03D. |
| `BAT1_N_CELLS` | 6 | Fitted battery is a 6S pack: a custom 6S4P Li-ion pack (24 NCR20700A cells) from 2026-09-26, previously a Turnigy 6S LiPo. `BAT1_CAPACITY` (-1) is still at the LiPo-style default and has not been reviewed for the Li-ion pack - set it from the measured capacity once a capacity test completes, not from the cell datasheet, as cell authenticity is unverified; `BAT1_V_CHARGED` (4.05V/cell) is the PX4 default and also its recommended Li-ion value, confirmed intentionally left unchanged 2026-09-26 after an earlier proposal to raise it was withdrawn. |
| `BAT1_V_EMPTY` | 3.0 (V/cell) | PX4's conservative no-load value for Li-ion. Changed from 3.2 on 2026-12-12, between 09:28 and 10:07 UTC (flight logs); 3.0 is considered a safe minimum for the Li-ion chemistry, and the previous value too conservative. Previously changed from the LiPo-style default (3.6) to 3.2 on 2026-09-26 for the Li-ion pack, deliberately above 3.0 because the pack has no BMS and cell group 2 is a resistance outlier. While `BAT1_CAPACITY` is unset, lowering this makes PX4 report more charge remaining at the same voltage, so the low-battery actions trigger later. |
| `BAT_CRIT_THR` | 0.100 (10%) | Critical battery threshold. PX4 default (7%) was raised to reduce risk of in-flight power loss. Now triggers Return via `COM_LOW_BAT_ACT` (below), not just a warning. |
| `BAT_LOW_THR` | 0.200 (20%) | Low battery warning threshold. PX4 default (15%) was raised to give more margin. Briefly lowered to 12% on 2026-08-19 to silence the warning during bench testing on a partially depleted pack; reset to 20% - the archived backup reflects the intended 20% value. |
| `COM_LOW_BAT_ACT` | 3 (Return/Land) | Action taken at the low/critical/emergency battery thresholds. Changed 2026-10-02 (PWR-04) from 0 (Warning, PX4's default) to 3 (Return at critical, Land at emergency) - PX4's own documented recommended setting, and more important given the custom Li-ion pack has no BMS. Confirmed applied via a direct QGroundControl parameter export. `COM_ARM_BAT_MIN` remains -1 (no arm-time minimum charge check) - deliberately deferred until the capacity test completes and `BAT1_CAPACITY` can be set from measured data, since a percentage-based minimum is not meaningful against an unset capacity. |

## Safety / Arming

| Parameter | Value | Notes |
|---|---|---|
| `COM_PREARM_MODE` | 2 (Always) | Set 2026-08-19 to allow actuating flight control surfaces while disarmed (e.g. from the Actuators page). |
| `COM_DISARM_LAND` | -1 (Disabled) | Auto-disarm on landing detection, disabled. A false landing-detector trigger was seen during bench full-throttle testing (2026-09-02) with the aircraft held still at high throttle - a state that resembles the pre-throw phase of the assisted hand launch. Julian decided, 2026-09-26, to keep this at -1 through the maiden flight rather than restore the PX4 default, with a manual disarm (CH5) after landing - see `docs/operations/manual.md` steps 23 and 51-53. To be revisited after the maiden flight. |

## RC/Data-Link Loss, Return, and Loiter

| Parameter | Value | Notes |
|---|---|---|
| `NAV_RCL_ACT` | 2 (Return) | RC-loss failsafe action. Already PX4's documented recommended setting; unchanged this session. |
| `NAV_DLL_ACT` | 0 (Disabled) | Data-link-loss (lost GCS telemetry) failsafe action. Changed 2026-10-02 (RF-06) from 0 (Disabled, PX4's default) to 2 (Return), matching `NAV_RCL_ACT`. **Reverted 2026-10-11, before the maiden flight, back to 0 (Disabled)** - the maiden flight's own log (`23_02_07.ulg`) confirms the aircraft launched with this already at 0, and shows why: the GCS link (RFD900x) dropped out at least 15 times over the 24.8-minute flight, three of them longer than `COM_DL_LOSS_T`'s 10-second timeout (39.8s, 27.9s, and 17.0s) - under the 2026-10-02 setting of 2 (Return), each of those three would have triggered an unwanted automatic RTL while the pilot still had full manual RC control throughout, exactly the failure mode Julian disabled this to prevent ("to stop it RTL if the laptop dies"). No RC-link loss occurred during the flight, so `NAV_RCL_ACT` (unchanged, still 2/Return) was never exercised either way. See `docs/engineering/test-reports/2026-10-11-maiden-flight.md`. |
| `RTL_TYPE` | 0 (Home/rally point return) | Changed 2026-10-02 from 1 (Mission landing/rally point return) to 0. With the maiden mission uploaded (`docs/operations/backups/Pixhawk Mission Backup/maiden-mission.plan`) containing no landing pattern or rally points, `RTL_TYPE` = 1 would likely cause PX4 to reject the mission ("Mission rejected: landing pattern required" - the mission-feasibility check only requires a landing pattern to exist when Return mode might need to use one). `RTL_TYPE` = 0 never relies on a mission landing pattern, resolving that. Behaviourally unchanged for this mission/field either way - with no rally points or mission landing pattern defined, `RTL_TYPE` = 1 would have fallen back to home anyway (per PX4's own documented fallback logic); `RTL_TYPE` = 0 reaches the same destination more directly. **Confirmed, 2026-10-10 (Julian): the mission uploaded successfully with no rejection message.** |
| `MIS_TKO_LAND_REQ` | 0 (No requirement) | Whether a mission must contain a takeoff or landing item. Changed from 2 (landing required) between 2026-10-11 and 2026-12-12 so that a mission without a landing is accepted, because the aircraft should not attempt an automatic landing. This setting only removes the requirement: a landing item in the uploaded mission would still be flown, so it must also be left out of the mission. |
| `NAV_ACC_RAD` | 5 (m) | Default waypoint acceptance radius. Changed from 10 (PX4 default) between 2026-10-11 and 2026-12-12 because the maiden flight cut corners at waypoints. **Not expected to fix that on this aircraft:** PX4 documents that fixed-wing aircraft use the path controller's (NPFG) switch distance for horizontal acceptance. On the maiden flight that distance was 23 to 46 m, and waypoints switched at 26 to 47 m, with this parameter at 10. The switch distance depends on `NPFG_SW_DST_MLT` (0.32) and `NPFG_PERIOD` (10 s), neither of which has been changed. |
| `RTL_LAND_DELAY` | -1 | Aircraft loiters indefinitely at the Return destination rather than landing automatically - auto-land is not yet configured for this airframe (hand-launch/hand-catch operations). Unchanged this session. |
| `RTL_LOITER_RAD` | 50 (m) | Loiter radius at the Return destination (home). Changed 2026-10-02 (NAV-08) from 80 to 50 - checked against bank-angle/stall-margin limits first: at `FW_AIRSPD_TRIM` (20 m/s) this needs about 39 degrees of bank, within `FW_R_LIM` (50 degrees), with in-turn stall speed (~12.5 m/s) still well under `FW_AIRSPD_MIN` (15 m/s). Confirmed applied via a direct QGroundControl parameter export. |
| `NAV_LOITER_RAD` | 50 (m) | Loiter radius for Hold/Position-Hold mode (and the default Mission loiter radius). Changed 2026-10-02 (NAV-08) alongside `RTL_LOITER_RAD`, same rationale. Confirmed applied. |
| `NAV_MIN_LTR_ALT` | 40 (m, provisional) | Minimum altitude, above the home position (not AMSL or terrain-following AGL - confirmed against PX4's own source parameter description), before Hold mode is allowed to loiter when engaged without a specified altitude. Changed 2026-10-02 (NAV-08) from -1 (disabled, PX4's default) to 40 provisional. Confirmed applied via a direct QGroundControl parameter export; pending a site survey confirming no obstacle in the flight test area exceeds this height (`docs/operations/manual.md` step 5). |

## Sensors

| Parameter | Value | Notes |
|---|---|---|
| `SENS_EN_MS4525DO` | 1 (Enabled) | Enables the MS4525DO differential pressure airspeed sensor driver. |
| `ASPD_FS_T_START` | 2 (s) | Airspeed-sensor re-enable delay after its validator checks pass again. PX4's default, -1, disables in-flight re-enabling entirely once the sensor is marked invalid. The maiden flight (2026-10-11) tripped this: the raw differential-pressure sensor itself read physically sane airspeeds for the entire flight, but PX4's validator flagged it invalid once at t=49.0s (16.4s after takeoff, during the high-G pull-up recovering from the launch sag - `check_load_factor()` in `AirspeedValidator.cpp` is the likely trigger) and, with `ASPD_FS_T_START` at its -1 default, never re-validated it for the remaining ~1400s of the flight. Changed to 2 (seconds) so a future transient trip can clear itself in flight rather than latching for the whole flight. See `docs/engineering/test-reports/2026-10-11-maiden-flight.md`. **Applied** by 2026-12-12 and exercised on 2026-12-13: the validator rejected the sensor at t=21.3s and accepted it again at t=31.8s. See `docs/engineering/test-reports/2026-12-13-launch-dolly-test-and-crash.md`. |

## GPS

| Parameter | Value | Notes |
|---|---|---|
| `GPS_1_CONFIG` | 202 (physical GPS2 UART port) | Assigns GPS driver instance 1 to the physical GPS2 port, where the ZED-F9P is wired - a deliberate instance/port swap so the RTK-capable receiver is the primary-numbered instance. First recorded 2026-09-02; the earliest log with this configuration is actually timestamped 2026-08-31. Physical wiring unchanged. |
| `GPS_1_PROTOCOL` | 1 (u-blox) | Matches the ZED-F9P (now instance 1). |
| `GPS_1_GNSS` | 31 | Constellation mask for instance 1 (ZED-F9P). |
| `GPS_2_CONFIG` | 201 (physical GPS1 UART port) | Assigns GPS driver instance 2 to the physical GPS1 port, where the M8N is wired. Enabled by the same change as `GPS_1_CONFIG` above (previously 0/Disabled, 2026-07-04 to about 2026-08-31, pending the ZED-F9P's mount and antenna). The M8N has not logged any data since this change - see NAV-06. |
| `GPS_2_PROTOCOL` | 1 (u-blox) | Matches the M8N (now instance 2). |
| `GPS_2_GNSS` | 0 | Constellation mask for instance 2 (M8N): bit 0 GPS+QZSS (1), bit 1 SBAS (2), bit 2 Galileo (4), bit 3 BeiDou (8), bit 4 GLONASS (16); 0 means PX4 sends no GNSS configuration command and the module runs its own default. **Fixed NAV-06, 2026-10-02:** previously 29 (GPS+Galileo+BeiDou+GLONASS, four systems concurrently) - the ZED-F9P's old value, carried over positionally by the 2026-08-31 instance swap rather than chosen for the M8N, a basic receiver that likely could not satisfy a four-constellation request. Reverted to 0, matching the M8N's last confirmed-working value (2026-07-03); confirmed fixed the same day - the M8N now logs a 3D fix with up to 15 satellites as instance 2. |
| `GPS_UBX_DYNMODEL` | 8 (Airborne <4g) | u-blox dynamic platform model. Prevents fixed-wing flight dynamics from being filtered as unrealistic. |

GPS driver instance numbers (1/2) are independent of, and as of 2026-09-02 deliberately decoupled from, the physical UART port numbers (GPS1/GPS2) - see `docs/engineering/ICD.md` INT-05/INT-06 for the full instance-vs-port cross-reference.

**Correction, 2026-10-02:** NAV-05 was closed 2026-09-02 on "both receivers confirmed achieving a GPS lock," but no log evidence supports this for instance 2 (the M8N) after the instance swap. The M8N worked correctly as instance 1 from installation through 2026-08-19; the swap to this port/instance arrangement took effect by 2026-08-31 (not 2026-09-02 as first recorded here); from the first post-swap log onward, instance 2 has never logged a single `sensor_gps` sample, through 2026-10-02. See the reopened NAV-06 (`docs/engineering/build-checklist.md`) and `AI-context/open-items.md`.

## Serial Ports

| Parameter | Value | Notes |
|---|---|---|
| `SER_TEL1_BAUD` | 460800 | Matches the Radiomaster DBR4 ELRS receiver baud rate. |
| `SER_TEL2_BAUD` | 57600 | Matches the RFD900x telemetry radio baud rate. |

## Telemetry (MAVLink)

### MAVLink instance 0 - TELEM2 (RFD900x, GCS link)

| Parameter | Value | Notes |
|---|---|---|
| `MAV_0_CONFIG` | 102 (TELEM 2) | Assigns MAVLink instance 0 to the RFD900x radio port. |
| `MAV_0_MODE` | 0 (Normal) | Standard GCS telemetry profile for QGroundControl. |
| `MAV_0_RATE` | 3000 B/s | Maximum MAVLink send rate. Raised from 1200 B/s (2026-07-06) - the link was bandwidth-starved, throttling every message to ~39% of its configured rate; `BATTERY_STATUS` also force-streamed at 5Hz via `mavlink stream` in `/fs/microsd/etc/extras.txt`. |
| `MAV_0_FLOW_CTRL` | 2 (Disabled) | RTS/CTS hardware flow control not connected on the RFD900x link. |
| `MAV_0_FORWARD` | 1 (Enabled) | Forward MAVLink packets received on this link to other instances. |
| `MAV_0_RADIO_CTL` | 1 (Enabled) | Enables MAVLink radio status reporting from the RFD900x. |

### MAVLink instance 1 - TELEM1 (DBR4/ELRS, transmitter telemetry)

| Parameter | Value | Notes |
|---|---|---|
| `MAV_1_CONFIG` | 101 (TELEM 1) | Assigns MAVLink instance 1 to TELEM1, sharing the port with the DBR4 ELRS receiver. |
| `MAV_1_MODE` | 0 (Normal) | Changed from 3 (OSD) on 2026-07-06. |
| `MAV_1_RATE` | 19200 B/s | Maximum MAVLink send rate for the ELRS uplink. Raised from 9600 B/s (2026-07-06); `BATTERY_STATUS` also force-streamed at 10Hz via `mavlink stream` in `/fs/microsd/etc/extras.txt` (device `/dev/ttyS6`). |

## RC

The DBR4 receiver operates in ELRS MAVLink mode - RC channel data is carried as MAVLink `RC_CHANNELS_OVERRIDE` messages over the TELEM1 link rather than as a separate serial RC stream. No dedicated RC serial port driver is required.

| Parameter | Value | Notes |
|---|---|---|
| `RC_MAP_ARM_SW` | 5 (CH5) | Arm switch - SD, latching, disarmed at startup. |
| `RC_MAP_KILL_SW` | 7 (CH7) | Emergency kill switch - SF, inverted in EdgeTX. |
| `RC_MAP_FLTMODE` | 6 (CH6) | Six-position flight mode selector (GR1). |
| `RC_MAP_LOITER_SW` | 8 (CH8) | Loiter / Hold override - SA, latching. |
| `RC_MAP_FLAPS` | 0 (unassigned) | Cleared 2026-09-02 (CTL-04) - PX4 no longer acts on any channel for Flaperon control. SB still drives CH9's `mixData` output unchanged in EdgeTX (inactive for maiden flight regardless) and also locally selects the aileron rate curve. |
| `RC_MAP_RETURN_SW` | 10 (CH10) | Return to Launch - SC, inverted in EdgeTX. |
| `RC_MAP_OFFB_SW` | 0 (unassigned) | Cleared 2026-09-02 (CTL-04) - PX4 no longer acts on any channel for Offboard mode; resolves the SB/SE dual-purpose overlap risk (flipping elevator rate in flight can no longer trigger Offboard). SE still drives CH11's `mixData` output unchanged in EdgeTX and also locally selects the elevator rate curve. |

## Rate Controller Gains (PID Auto-Tune)

| Parameter | Value | Notes |
|---|---|---|
| `FW_RR_P` | 0.1136 | Roll rate P. Was 0.05 (PX4 generic fixed-wing default, never tuned for the Believer per `docs/operations/manual.md` Section 9). |
| `FW_RR_I` | 0.1212 | Roll rate I. Was 0.10 (default). |
| `FW_RR_FF` | 0.6882 | Roll rate feedforward. Was 0.50 (default). |
| `FW_R_TC` | 0.8397 | Roll response time constant. Was 0.40 (default). |
| `FW_PR_P` | 0.1120 | Pitch rate P. Was 0.08 (default). |
| `FW_PR_I` | 0.1209 | Pitch rate I. Was 0.10 (default). |
| `FW_PR_FF` | 0.3225 | Pitch rate feedforward. Was 0.50 (default). |
| `FW_P_TC` | 0.4550 | Pitch response time constant. Was 0.40 (default). |

Set 2026-10-11 by PX4's in-flight auto-tune (Phase D of `docs/engineering/test-plans/2026-10-11-maiden-flight-test-plan.md`), run during the maiden flight. Two attempts are recorded in the flight log: the first (`FW_AT_START` at t=669.6s) aborted less than a second after starting (consistent with Phase D's step 5 - any flight-mode change aborts it), returning to idle at t=671.6s with gains unchanged; the second (t=1309.3s) ran for 14.9s and finished successfully at t=1324.2s, committing the values above. These are live, in-use values as of this flight - not yet independently reviewed against expected ranges for this airframe. See `docs/engineering/test-reports/2026-10-11-maiden-flight.md`.

## Actuator Outputs (PWM MAIN)

| Parameter | Value | Notes |
|---|---|---|
| `PWM_MAIN_FUNC1` | 203 (V-Tail Left) | MAIN 1 assigned to V-tail left surface. |
| `PWM_MAIN_FUNC2` | 204 (V-Tail Right) | MAIN 2 assigned to V-tail right surface. |
| `PWM_MAIN_FUNC3` | 201 (Left Aileron) | MAIN 3 assigned to left aileron. |
| `PWM_MAIN_FUNC4` | 101 (Motor 1) | MAIN 4 assigned to left motor. |
| `PWM_MAIN_FUNC5` | 202 (Right Aileron) | MAIN 5 assigned to right aileron. |
| `PWM_MAIN_FUNC6` | 102 (Motor 2) | MAIN 6 assigned to right motor. |
| `PWM_MAIN_MIN1` / `MIN2` | 1000 | V-tail left/right minimum PWM. Independently remeasured 2026-09-02 as the actual safe mechanical limit (CTL-06), superseding the 2026-08-19 value (1100), which had been chosen as part of an endpoint-based approximation of aerodynamic mixing rather than a genuine mechanical-limit measurement. |
| `PWM_MAIN_MIN3` / `MIN5` | 1100 | Left/right aileron minimum PWM. Remeasured 2026-09-02, see above - supersedes the previous asymmetric values (1200/1230). |
| `PWM_MAIN_MAX3` / `MAX5` | 2000 | Left/right aileron maximum PWM. Remeasured 2026-09-02, see above - supersedes the previous asymmetric values (1760/1900). |
| `PWM_MAIN_DIS1-3`, `DIS5` | 1500 | V-tail and aileron disarmed position, reset to plain neutral 2026-09-02 now that endpoints are no longer being used to approximate differential (previously 1520/1550 for the ailerons). |
| `PWM_MAIN_MIN4` / `MIN6` | 1000 | Motor min PWM (both motors). Set to a common 1000-2000us range following the MN3110 KV700/AIR 40A install (PROP-04): first seen in the flight logs on 2026-07-26 (minimum at 06:33 UTC, maximum at 06:35 UTC) and recorded in the 2026-08-19 export. |
| `PWM_MAIN_MAX4` / `MAX6` | 2000 | Motor max PWM (both motors). Lowered from 2000 to 1800 on 2026-09-02 (PROP-08) as a throttle ceiling to keep sustained current draw within the MN3110 KV700's 21A/motor continuous rating - based on a 2026-09-02 thrust-test log correlation showing ~42A total (~21A/motor) at ~1800-1809us PWM. Never confirmed via a dedicated sustained-run test at 1800us before the left MN3110 failed during a bench simulated flight on 2026-09-26, about 6s after the command reached 1800us (`docs/engineering/test-reports/2026-09-26-bench-simulated-flight-motor-failure.md`). Raised back to 2000 on 2026-10-02 following the T-Motor U5 KV400 motor swap (PROP-11), which has much greater current margin on this propeller; confirmed via a 2026-10-02 ground test showing 29.4 to 30.9A total (about 15.5A/motor) at full throttle, well under the U5's 30A rating (`docs/engineering/test-reports/2026-10-02-u5-first-ground-test.md`). |
| `PWM_MAIN_REV` | 6 (0b00000110) | Output reversal bitmask: bits 1 and 2 set = MAIN 2 (V-tail right) and MAIN 3 (left aileron) reversed. Changed from 5 (0b00000101, MAIN 1 + MAIN 3) on 2026-07-06 as part of the ruddervator direction fix. |

PWM limits and disarmed values per output are documented in `docs/engineering/ICD.md` (INT-02a through INT-02f).

## Control Surface Mixing

| Parameter | Value | Notes |
|---|---|---|
| `CA_SV_CS0_TRIM` | 0.05 | Left aileron mixer trim. Rechecked and updated 2026-09-02 following CTL-06's PWM endpoint recalibration - supersedes the 2026-08-19 TMAC-session value (-0.08). |
| `CA_SV_CS1_TRIM` | -0.05 | Right aileron mixer trim. Rechecked 2026-09-02, see above - supersedes the previous value (-0.03). |
| `CA_SV_CS2_TRQ_Y` | 0.50 | Left V-tail yaw torque. Restored 2026-09-02 to the PX4 type-default (CTL-06) - the 0.85 value set 2026-08-19 had been mistakenly treated as an "85% rudder mix" (a transmitter-mixer percentage), when this is actually an actuator-effectiveness coefficient for the control allocator; see `docs/engineering/build-checklist.md` CTL-06 for the full explanation. |
| `CA_SV_CS3_TRQ_Y` | -0.50 | Right V-tail yaw torque. Restored 2026-09-02, see above. |

Full roll/pitch/yaw torque and trim per surface documented in `docs/engineering/ICD.md` (Control Surface Mixing).

## Geofence

| Parameter | Value | Notes |
|---|---|---|
| `GF_ACTION` | 3 (Return) | Geofence breach action. Return is preferred over Hold - Hold would leave the aircraft loitering outside the fence boundary indefinitely. |
| `GF_MAX_VER_DIST` | 120 (m) | Maximum altitude above home. Set to the CASA standard operating limit of 120m AGL. |
| `GF_MAX_HOR_DIST` | 0 (disabled) | Horizontal cylinder fence radius. Deliberately left at PX4's default (disabled) - Julian chose to rely on the polygon fence instead (uploaded with the maiden mission, `docs/operations/backups/Pixhawk Mission Backup/maiden-mission.plan`), which can follow the BNEMAC Fitzgibbon field's actual boundary rather than an abstract circle. PX4 ANDs the cylinder check, the altitude check, and the polygon check together - leaving this at 0 does not weaken the polygon fence, it just means there is no separate circular constraint layered on top of it. Resolves NAV-07. **Not in force:** the flight controller reported no fence polygon loaded before the maiden flight, on 2026-12-12 and on 2026-12-13 (telemetry logs), so there was no horizontal limit on either flight. |

---

## Calibration values

Set automatically by QGroundControl calibration procedures or PX4's own in-flight bias estimation. Do not edit manually. Values below are from the 2026-12-14 refresh (see the note at the top of this document). The accelerometer, gyroscope, barometer and magnetometer values have all shifted since the maiden flight; whether any sensor was deliberately recalibrated in that time is not recorded.

### Accelerometers

| Parameter | Value |
|---|---|
| `CAL_ACC0_XOFF` | 0.030996 |
| `CAL_ACC0_XSCALE` | 1.000000 |
| `CAL_ACC0_YOFF` | -0.084459 |
| `CAL_ACC0_YSCALE` | 1.000000 |
| `CAL_ACC0_ZOFF` | 0.005125 |
| `CAL_ACC0_ZSCALE` | 1.000000 |
| `CAL_ACC1_XOFF` | 0.030424 |
| `CAL_ACC1_XSCALE` | 1.006686 |
| `CAL_ACC1_YOFF` | 0.013345 |
| `CAL_ACC1_YSCALE` | 1.008823 |
| `CAL_ACC1_ZOFF` | -0.427891 |
| `CAL_ACC1_ZSCALE` | 1.006260 |
| `CAL_ACC2_XOFF` | 0.006373 |
| `CAL_ACC2_XSCALE` | 1.000000 |
| `CAL_ACC2_YOFF` | -0.074559 |
| `CAL_ACC2_YSCALE` | 1.000000 |
| `CAL_ACC2_ZOFF` | 0.019194 |
| `CAL_ACC2_ZSCALE` | 1.000000 |

### Barometer

| Parameter | Value |
|---|---|
| `CAL_BARO0_OFF` | 17.570 |

### Gyroscopes

| Parameter | Value |
|---|---|
| `CAL_GYRO0_XOFF` | -0.003567 |
| `CAL_GYRO0_YOFF` | -0.000534 |
| `CAL_GYRO0_ZOFF` | 0.000158 |
| `CAL_GYRO1_XOFF` | 0.001345 |
| `CAL_GYRO1_YOFF` | -0.003667 |
| `CAL_GYRO1_ZOFF` | -0.012162 |
| `CAL_GYRO2_XOFF` | -0.005545 |
| `CAL_GYRO2_YOFF` | -0.022783 |
| `CAL_GYRO2_ZOFF` | -0.021250 |

### Magnetometers

Full 6-point calibration with soft-iron correction (odiag values non-zero). CAL_MAG0_PRIO = 0 (internal compass excluded from sensor fusion; external MAG1 on M8N GPS is primary).

| Parameter | Value |
|---|---|
| `CAL_MAG0_XOFF` | 0.051436 |
| `CAL_MAG0_XSCALE` | 0.992538 |
| `CAL_MAG0_XODIAG` | 0.002145 |
| `CAL_MAG0_YOFF` | -0.009498 |
| `CAL_MAG0_YSCALE` | 0.952398 |
| `CAL_MAG0_YODIAG` | 0.001746 |
| `CAL_MAG0_ZOFF` | -0.483485 |
| `CAL_MAG0_ZSCALE` | 1.053555 |
| `CAL_MAG0_ZODIAG` | 0.000519 |
| `CAL_MAG1_XOFF` | 0.037841 |
| `CAL_MAG1_XSCALE` | 0.991834 |
| `CAL_MAG1_XODIAG` | 0.016254 |
| `CAL_MAG1_YOFF` | -0.100337 |
| `CAL_MAG1_YSCALE` | 0.967848 |
| `CAL_MAG1_YODIAG` | 0.001022 |
| `CAL_MAG1_ZOFF` | -0.039492 |
| `CAL_MAG1_ZSCALE` | 1.100714 |
| `CAL_MAG1_ZODIAG` | 0.168101 |

### Board level

| Parameter | Value |
|---|---|
| `SENS_BOARD_X_OFF` | 0.921337 |
| `SENS_BOARD_Y_OFF` | -2.053439 |

### Airspeed

| Parameter | Value |
|---|---|
| `SENS_DPRES_OFF` | 50.373566 |
