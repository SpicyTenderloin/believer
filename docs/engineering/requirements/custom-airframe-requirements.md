# Custom Airframe - System Requirements

| | |
|---|---|
| **Document** | SRD-BELIEVER-AIRFRAME-001 |
| **Revision** | 1.7 |
| **Date** | 2026-12-21 |
| **Status** | Draft |

## 1. Scope

This document defines the requirements for a new, custom-designed airframe to replace the currently-fitted commercial MakeFlyEasy "Believer" airframe. It covers structure and structural loads, maintainability and modularity, avionics and RF/EMI integration, propulsion integration, power, battery and centre of gravity, ground operations, camera and payload provisions, performance and handling, the operating environment, and transport and assembly.

It does not cover the flight controller software or parameter configuration (`docs/engineering/ICD.md`, `docs/operations/manual.md`), the custom power distribution board (separate document, `power-distribution-board-requirements.md`), or the launch dolly (separate document, `launch-dolly-requirements.md`) - those remain their own subsystem documents. Their relationship to this new airframe is noted where relevant.

## 2. Purpose and Concept of Operations

The current Believer airframe is a commercial hobby platform not designed around this project's specific avionics fit, mission payload, or maintainability needs. A custom airframe is intended to address several limitations that recur through the project's build history: difficult access to internals for inspection and repair, no standardised way to add future hardware, no quick way to remove the wings for transport or maintenance, avionics packed close enough together to raise RF/EMI risk, dependence on an external launch method and belly landing, and no dedicated, swappable payload camera provision.

The new airframe is intended as an endurance-focused observation platform for remote sensing applications (`README.md`) - a specific mission has not yet been selected. **Design priority:** safe, controllable flight, endurance, stability and aerodynamic efficiency take priority over manoeuvrability; aerobatic capability is not required.

**Design philosophy**: requirements in this document are derived primarily from the mission need, not from the current Believer airframe's specifications. The current Believer is referenced only as engineering context - lessons learned (above), a structurally comparable reference point where no mission-derived alternative exists, or an order-of-magnitude sanity check - and is called out explicitly wherever it is used that way, rather than treated as a design target in its own right. The exception is the avionics suite, which is to be carried over (Section 3a, REQ-AF-18).

Requirements state the capability, performance, operating envelope, or interface the aircraft must provide. A particular mechanism, component, material, or layout is not mandatory unless the requirement explicitly identifies it as a stakeholder constraint. Examples and candidate components are design guidance only.

**Operating design basis**: routine observation missions are expected to operate at 60-100m AGL, with 120m AGL as the baseline maximum under CASA's standard RPA operating conditions. These altitudes define the reference mission environment; they are not airframe design solutions. Performance requirements are verified in the reference mission configuration and profile, once the payload, battery and landing reserve are defined (Section 7).

**Ground operations**: the aircraft takes off and lands on wheeled landing gear from grass strips of about 100 m, such as the 109 m main strip at BNEMAC, without hand launch or any launch or recovery equipment. Retractable gear is preferred for its lower drag, but fixed gear is acceptable.

**Life phases** the requirements cover: transport, field assembly, ground handling, take-off, cruise and mission, landing, maintenance, and storage between flying days.

## 3. Reference Documents

- `README.md` - project purpose and mission
- `AI-context/project-notes.md` - current Believer airframe manufacturer specs (baseline reference only)
- `docs/engineering/ICD.md` - current avionics interfaces, for the avionics suite carried over (Section 3a)
- `docs/engineering/requirements/power-distribution-board-requirements.md` - custom PDB, expected to carry over onto the new airframe
- `docs/engineering/requirements/launch-dolly-requirements.md` - existing ground-roll launch cart for the current Believer airframe. The new airframe takes off and lands under its own power without it (REQ-AF-50); the dolly remains specific to the current Believer
- `docs/engineering/requirements/underslung-camera-mount-requirements.md` - existing modular camera-interface philosophy (fixed female base, swappable male carrier), retained as design guidance rather than a prescribed airframe solution
- `docs/engineering/test-reports/2026-10-11-maiden-flight.md` - current Believer stall speeds and power-on roll behaviour (Section 3d, REQ-AF-74, REQ-AF-75)
- `docs/engineering/test-reports/2026-12-13-launch-dolly-test-and-crash.md` - roll stick needed at full throttle (REQ-AF-75)
- `docs/engineering/test-reports/2026-09-26-bench-simulated-flight-motor-failure.md` - motor failure and melted printed mount (REQ-AF-31, REQ-AF-81)
- `AI-context/open-items.md`

## 3a. Current Avionics Suite (Reference Only)

These items are the aircraft's current avionics suite. They are configured, tested and documented in `docs/engineering/ICD.md`, and the project intends to carry them over to the new airframe where possible. REQ-AF-18 requires the airframe to accommodate them. An item is replaced only if the new airframe's sizing or layout cannot accommodate it, and the reason is recorded.

| Component | Role | ICD |
|---|---|---|
| Holybro Pixhawk 6X | Flight controller | - |
| SparkFun GPS-RTK-SMA Breakout (u-blox ZED-F9P) | Primary GPS, RTK-capable | INT-05 |
| u-blox M8N GPS module | Secondary GPS | INT-06 |
| Radiomaster DBR4 | RC receiver (ExpressLRS dual-band, from the ground-side Radiomaster GX12) | INT-03, INT-08 |
| RFD900x | Long-range telemetry modem | INT-04 |
| MS4525DO | Airspeed sensor | INT-07 |

Power distribution is not part of the carried-over suite: the current Holybro PM03D power module and ZTW 10A UBEC (INT-01) are to be replaced by the custom PDB (REQ-AF-42).

Other current components, recorded as candidates only and not covered by REQ-AF-18:

| Component | Current role |
|---|---|
| T-Motor U5 KV400 + T-Motor AIR 40A ESC | Propulsion (x2) |
| Hitec HS-5125MG / Emax ES3054 | Control surface servos - contingent on tail configuration (Section 7) |

## 3b. RF/EMI Separation - Research Findings (Reference Only)

Recorded here as reference data against PX4 and ArduPilot's official documentation - none of it is itself a requirement. It informs REQ-AF-21 to REQ-AF-23, REQ-AF-28 and REQ-AF-29.

- **No fixed numeric minimum separation distance exists in official PX4 or ArduPilot documentation.** Both projects' guidance for GPS/compass placement relative to ESCs, power wiring, motors, and other RF/EMI sources is qualitative only - "mount as far away from motor/ESC power lines and other sources of EMI as possible" (PX4, [Mounting a Compass (or GNSS/Compass)](https://docs.px4.io/main/en/assembly/mount_gps_compass)) and "use a mast up and away from magnetic sources" / "keep wires between the PDB, ESCs and battery as short as possible" (ArduPilot, [Magnetic Interference](https://ardupilot.org/copter/docs/common-magnetic-interference.html)). Neither document gives a target distance in mm/cm/inches. ArduPilot's [Cable Design Guidelines](https://ardupilot.org/plane/docs/common-cabling-guide.html) similarly say to "separate UART cables from high-power wires and sensitive sensors" without a number.
- **Physical basis for "as far as possible"**: ArduPilot's documentation notes magnetic field strength falls off with the cube of distance from the source - so even a modest increase in separation gives a disproportionately large reduction in interference. This is the underlying reason the official guidance is "maximise practical separation" rather than a fixed minimum: past a certain point the returns diminish sharply, but there's no single distance at which interference becomes "safe."
- **Antenna-to-antenna separation** is a different, better-quantified problem, governed by general RF antenna design practice rather than UAV-specific documentation: same-band antennas benefit from at least one wavelength of separation for good diversity/pattern independence - roughly 12cm at 2.4GHz. This is a general RF engineering principle, not a PX4/ArduPilot-specific figure.
- A third-party FPV build guide (not an official PX4/ArduPilot source) cites 15mm of physical separation between signal and power wiring as reducing coupled noise by roughly 90% - included here for context, but treated as a lower-confidence, non-authoritative figure rather than a design target.

**Practical implication for this airframe**: design to the qualitative principle (maximum practical separation between the FC/compass/GPS and every RF/EMI-emitting component), rather than trying to hit a specific number - there isn't an authoritative one to hit. The one place a real number applies is antenna-to-antenna spacing on the same band (~12cm at 2.4GHz). The requirements therefore state the outcomes to be measured (resets, link quality, GNSS fix, heading error) rather than separation distances.

Sources:
- [Mounting a Compass (or GNSS/Compass) - PX4 Guide](https://docs.px4.io/main/en/assembly/mount_gps_compass)
- [Magnetic Interference - ArduPilot Copter documentation](https://ardupilot.org/copter/docs/common-magnetic-interference.html)
- [Cable Design Guidelines - ArduPilot Plane documentation](https://ardupilot.org/plane/docs/common-cabling-guide.html)

## 3c. Operating Altitude - Research Findings (Reference Only)

Recorded here as reference data supporting the operating design basis in Section 2. A specific mission has not yet been selected for this project; the three mission types below are candidate remote-sensing applications used to bound a sensible altitude range, not a confirmed mission set.

**Regulatory maximum:**
- Under CASR Part 101 standard operating conditions, RPA must not be flown higher than 120m (400ft) AGL; exceeding this requires a specific CASA approval, which is out of scope for this airframe's baseline design. This matches the project's current PX4 geofence configuration (`GF_MAX_VER_DIST`, `docs/operations/backups/Pixhawk Parameter Backup/parameter-change-log.md`).

**Typical altitude for candidate remote-sensing mission types:**
- **Shark spotting**: the Westpac Little Ripper/SharkSpotter program (developed with UTS, operated by Surf Life Saving NSW) flies its detection drones at approximately 60m above sea level, sufficient to visually detect sharks to around 2m water depth.
- **Ecosystem/vegetation monitoring**: published UAV remote-sensing research found the clearest spectral separation between vegetation and bare soil at 60m AGL (M-statistic 2.74), degrading noticeably by 80m and 100m AGL (1.86 and 1.55 respectively); Leaf Area Index correlation with NDVI peaked in the 80-100m AGL range in a separate study.
- **Agricultural observation**: typical precision-agriculture UAV surveys for row crops fly at 80-120m AGL (3-10cm ground sample distance); orchard/vineyard surveys fly higher, 120-150m AGL, to clear canopy height. A mid-altitude band of roughly 120-160m AGL is cited as a general accuracy/coverage balance point for broader-area agricultural surveys, though this exceeds the CASA ceiling above.

**Synthesis**: these three candidate mission types don't share one ideal altitude. Shark spotting and fine vegetation/soil discrimination favour the lower end (~60m AGL); broader agricultural or ecosystem-area coverage favours the upper end (~100m AGL, and would prefer more if the regulatory ceiling didn't cap it). All of this sits comfortably at or below the 120m regulatory limit, so the mission itself, not the regulation, sets the more restrictive altitude in most cases.

Sources:
- [Flight approvals and permissions - Civil Aviation Safety Authority](https://www.casa.gov.au/drones/flight-authorisations/flight-approvals-and-permissions)
- [Part 101 - Micro and Excluded RPA Operations, Plain English Guide - CASA](https://www.casa.gov.au/sites/default/files/2021-08/part-101-micro-excluded-rpa-operations-plain-english-guide.pdf)
- [Westpac Little Ripper takes shark patrol to the skies - Particle (Scitech)](https://particle.scitech.org.au/science-society/westpac-little-ripper-takes-shark-patrol-to-the-skies/)
- [Life-saving technology for Australian beaches - University of Technology Sydney](https://www.uts.edu.au/case-studies/life-saving-technology-australian-beaches)
- Quantifying the Effects of UAV Flight Altitude on the Multispectral Monitoring Accuracy of Soil Moisture and Maize Phenotypic Parameters, *Agronomy* (2025), [doi.org/10.3390/agronomy15092137](https://doi.org/10.3390/agronomy15092137)
- [Assessing Optimal Flight Parameters for Generating Accurate Multispectral Orthomosaicks by UAV to Support Site-Specific Crop Management - MDPI Remote Sensing](https://www.mdpi.com/2072-4292/7/10/12793)
- [Agriculture Drone Mapping & Field Analytics Guide - Skyebrowse](https://www.skyebrowse.com/news/posts/agriculture-field-analytics)

## 3d. Airspeed - Reference Data Only (Not a Design Basis)

The current Believer's airspeed figures are recorded below purely for order-of-magnitude context. **They are not used to derive REQ-AF-72, REQ-AF-73 or REQ-AF-74.** The Believer is a different, smaller commercial airframe not designed around this project's mission, and its configured parameters reflect that airframe's own wing loading and drag - not this project's mission needs. Cruise and top speed for the new airframe come from the mission-based trade study in Section 3e.

| Source | Speed | Notes |
|---|---|---|
| Current Believer `FW_AIRSPD_TRIM` (as configured) | 20 m/s | Context only |
| Current Believer `FW_AIRSPD_MAX` | 28 m/s | Context only |
| Original airframe manufacturer's recommended cruise speed | 20 m/s | Published spec (en.makeflyeasy.com, `AI-context/project-notes.md`) - context only |
| Current Believer measured stall speed | 8.15 to 9.95 m/s indicated | Three stall breaks at 4.0 kg on the maiden flight (`docs/engineering/test-reports/2026-10-11-maiden-flight.md`) - context only |

## 3e. Design Cruise Speed - Trade Study

This trade study sets the provisional values in REQ-AF-72 and REQ-AF-73. It does not use the current Believer as a reference (Section 3d); instead it benchmarks against comparable mission-class aircraft and cross-checks against sensor physics.

**Mission-class benchmarking.** Rather than an area-coverage-rate target or wind dataset that this project doesn't yet have, the most defensible near-term basis is published performance data from existing small fixed-wing survey/mapping UAS - aircraft actually built for this mission type, which is the right reference class per the design philosophy in Section 2 (unlike the Believer, an unrelated general-purpose hobby platform):

| Aircraft | MTOW | Wingspan | Cruise speed | Notes |
|---|---|---|---|---|
| Quantum Systems Trinity F90+ | 5.0 kg | 2.394 m | 17 m/s (optimal) | Closest match to this project's mass/wingspan targets (REQ-AF-01/02); wind tolerance in cruise flight rated to 12 m/s |
| WingtraOne | ~4.5 kg (VTOL, larger class) | - | 16 m/s (operational cruise) | VTOL hybrid, less directly comparable, but converges on the same speed |
| senseFly eBee X | 1.6 kg | 1.16 m | 11-30 m/s (wide range, smaller/lighter airframe) | Smaller aircraft, cruises toward the low end of its range for survey work |

The Trinity F90+ is the strongest comparison - it sits almost exactly in this project's target mass/wingspan class (REQ-AF-01: ≤4kg vs. its 5.0kg; REQ-AF-02: ≤3m vs. its 2.394m) and is a purpose-built mapping UAS, not a repurposed hobby airframe. Its 17 m/s optimal cruise, corroborated by WingtraOne's 16 m/s operational cruise on a different design, gives a **design cruise speed target of approximately 16 m/s** with reasonable confidence for this aircraft class.

**Motion-blur cross-check.** Using the IMX335 (the one candidate camera already on file, `AI-context/project-notes.md` - illustrative only, since the camera payload is not yet selected, Section 7) as a stand-in sensor: pixel pitch ≈2.0µm, focal length 3.65mm. Ground sample distance (GSD) at altitude *h* is approximately `GSD = (pixel_pitch / focal_length) x h`, giving ≈3.3cm/pixel at 60m AGL and ≈5.5cm/pixel at 100m AGL (the Section 2 operating design basis). Motion blur distance is `groundspeed x exposure_time`; at 16 m/s cruise and a 1/500s exposure (a normal daylight shutter speed for outdoor UAV imaging), blur is ≈3.2cm - under one pixel of GSD at 60m AGL, and a fraction of a pixel at 100m AGL. Even at a slower 1/250s exposure, blur stays around 2 pixels, generally acceptable for visual detection tasks (though tighter for precision mapping/orthomosaic stitching). **Conclusion: 16 m/s is not motion-blur-limited** for any reasonable daylight shutter speed at the target altitude band - the mission-class benchmark and the sensor physics agree.

**Wind penetration.** The Trinity F90+ is independently rated for 12 m/s of wind tolerance in cruise flight at its 17 m/s cruise speed - i.e. it can make useful headway even when the wind is more than two-thirds of its cruise speed. Applying a similar margin to this project's ~16 m/s cruise target suggests a top speed on the order of 25 m/s (giving roughly 9 m/s of margin above cruise, comparable to Trinity's demonstrated performance with some added safety margin). This is a reasonable provisional target, but - unlike the cruise speed benchmark above - it has not been validated against actual wind conditions at this project's specific operating/flying sites, which remains a genuine gap (Section 7).

Sources:
- [senseFly eBee X - Drone Nerds Enterprise](https://enterprise.dronenerds.com/commercial-drone-platforms/sensefly-ebee-x/)
- [eBee X mapping drone - AgEagle Aerial Systems](https://www.sensefly.com/drones/ebee-x/)
- [WingtraOne Technical Specifications - Wingtra](https://wingtra.com/wp-content/uploads/Wingtra-Technical-Specifications.pdf)
- [Trinity F90+ eVTOL Fixed-Wing Mapping UAS - Quantum Systems technical datasheet](https://bdc.geospatial.d3e.fr/uploads/Fiche_technique_Quantum_Systems_Trinity_F90_52a4b763ad.pdf)
- [Quantum Systems Trinity F90+ - Synergy Positioning](https://www.synergypositioning.co.nz/products/gnss-equipment/led/quantum-systems-trinity-f90-plus)

## 4. Requirements

The **reference mission configuration** used throughout is the aircraft with its operational battery and reference camera payload fitted, flown on the reference mission profile. Both are still to be defined (Section 7). Speeds are indicated airspeeds unless stated otherwise.

### 4.1 Mission and Mass

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-01 | In the reference mission configuration, the fully assembled, ready-to-fly aircraft shall weigh no more than 4.0 kg. | Mass sets wing loading, stall speed, field length and endurance. 4 kg leaves a wide margin below 7 kg, above which the MAAA heavy-model permit applies. Source: project mass target. | I - weighed in the reference mission configuration |
| REQ-AF-02 | **Stakeholder constraint.** The assembled wingspan shall not exceed 3.0 m. | Bounds transport, storage and handling. Source: stakeholder constraint. | I - measured tip to tip, assembled |

### 4.2 Structure, Accessibility and Modularity

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-10 | Each motor, ESC, servo and the wing wiring shall be accessible for inspection, adjustment and replacement within TBD min per component, without dismantling primary load-bearing structure or removing unrelated equipment. | Difficult access to internals is a recurring limitation of the current airframe (Section 2). Source: Derived from the ConOps. | D - each component accessed and replaced, timed against its target |
| REQ-AF-11 | Each replaceable electrical or electronic component shall be removable and refittable without damage to the component or the airframe. | Components must survive repeated maintenance and carry over between builds. Source: Derived from the ConOps. | D - each component removed and refitted, then inspected |
| REQ-AF-12 | The airframe shall reserve at least TBD g of mass capacity and TBD cm³ of volume, with mounting points, for future equipment. | There is no standardised way to add hardware to the current airframe (Section 2), and onboard object detection is planned for a later phase. Source: Derived from the ConOps. | I - reserved volume and mounts measured; A - CG with the reserve filled to its mass stays within the REQ-AF-43 envelope |
| REQ-AF-13 | **Stakeholder constraint.** Each wing shall be removable and refittable without tools, within the assembly time of REQ-AF-91. | Quick wing removal for transport and maintenance (Section 2). Source: stakeholder constraint. | D - within the REQ-AF-91 timing |
| REQ-AF-14 | **Stakeholder constraint.** Each removable wing shall connect all of its electrical services through one connector at its wing root that cannot be mated incorrectly or reversed. | One connector keeps assembly within REQ-AF-91 and prevents field miswiring. Source: stakeholder constraint. | I - one connector per wing root; D - an incorrect or reversed mating is physically prevented |
| REQ-AF-15 | The avionics, battery and payload bays shall be accessible without tools and without removing unrelated equipment. | The battery and payload are handled every flight. Source: Derived from the ConOps. | D |
| REQ-AF-16 | At the reference mission mass and speeds up to the REQ-AF-73 top speed, the structure shall carry limit loads at load factors of +TBD g and -TBD g without permanent deformation. | The structural concept is a 3D-printed structure with carbon reinforcement (Section 7), whose margins must be shown against defined loads. Source: Derived; load factors to be set from the flight envelope and gusts. | A, then T - wing static load test to limit load, no permanent set measured |
| REQ-AF-17 | The structure shall carry 1.5 (TBD) times the REQ-AF-16 limit loads without failure. | 1.5 is the conventional aircraft factor of safety; printed parts have wider material scatter, which may justify a higher factor. Source: Derived (standard aircraft practice). | A; T on a test article where printed-material allowables are not established |
| REQ-AF-18 | **Stakeholder constraint.** The airframe shall accommodate each item of the current avionics suite in Section 3a - its mass, envelope, mounting and ICD interfaces - without modification to the item. | Carrying over the suite keeps equipment that is already configured, tested and documented in the ICD, and avoids buying and integrating it again. Source: stakeholder constraint. | I - each Section 3a item fitted in its allocated position with its ICD interfaces connected, unmodified |

### 4.3 Avionics Integration and RF/EMI

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-20 | The flight controller shall be installed within its manufacturer's published installation constraints (orientation, vibration isolation and clearances). | The state estimate depends on the installation. Its position, orientation and lever arm are recorded in `docs/engineering/ICD.md`. Source: Derived. | I - installation checked against the manufacturer's guide, and its position and orientation recorded in the ICD |
| REQ-AF-21 | With all equipment powered, at any throttle setting, the flight controller and companion computer shall run without a reset or brown-out. | A reset in flight loses control or the mission. Segregating signal from power wiring is the expected means (Section 3b). Source: Derived. | T - ground run through the full throttle range with all equipment on, then flight logs: no reboot in the ULog |
| REQ-AF-22 | At ranges up to TBD m and bank angles up to 45° (TBD), with all transmitters operating, the RC link shall keep RSSI above TBD dBm. | Losing the RC link triggers the failsafe. Same-band antennas at least one wavelength apart (about 12 cm at 2.4 GHz, Section 3b) is the expected means. Source: Derived. | T - range test with logged RSSI, then flight logs across the bank-angle range |
| REQ-AF-23 | Throughout flight, the primary GNSS receiver shall hold a 3D fix with at least TBD satellites and HDOP no greater than TBD. | Navigation and position hold depend on it; EMI and structural masking are the threats (Section 3b). Source: Derived. | T - ULog `vehicle_gps_position` across flights |
| REQ-AF-24 | Airframe wiring shall follow the connector, pinout and wire-gauge assignments in `docs/engineering/ICD.md`. | The ICD is the single record of interfaces, and wire gauge sets current capacity. Source: Derived. | I - wiring checked against the ICD |
| REQ-AF-25 | Wiring shall stay clear of propeller arcs and of the swept volume of control linkages at full control travel and full structural deflection. | Wiring caught in a propeller or linkage can cause loss of control. Source: Derived (hazard). | I - full control travel on the ground; A - clearance under structural deflection |
| REQ-AF-26 | Each wire and harness shall be labelled at both ends with an identifier listed in the ICD. | End-to-end identification for fault isolation and replacement in the field. Source: Derived. | I |
| REQ-AF-27 | At full throttle in flight, PX4's accelerometer vibration metric (`vehicle_imu_status`) shall stay below TBD m/s². | High IMU vibration degrades the state estimate. PX4 publishes guidance on acceptable values. Source: Derived. | T - ULog review across flights |
| REQ-AF-28 | Across the full throttle range, the heading error caused by propulsion and power-system current shall not exceed TBD°. | Magnetic interference from high-current wiring corrupts the heading estimate (Section 3b). Source: Derived. | T - magnetometer heading compared at zero and full throttle on the ground |
| REQ-AF-29 | At ranges up to the REQ-AF-22 range, with all transmitters operating, the telemetry link shall lose no more than TBD% of packets. | Telemetry carries the ground station picture and commands. Source: Derived. | T - range test, QGroundControl `.tlog` link statistics |

### 4.4 Propulsion Integration

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-30 | With the landing gear at maximum compression and the aircraft at its maximum ground pitch attitude, each propeller tip shall clear the ground by at least TBD mm. | A propeller strike on grass damages the propeller and can cause loss of control on take-off or landing. Source: Derived (hazard). | I - measured on the aircraft at both conditions |
| REQ-AF-31 | Where more than one motor is fitted, the aircraft shall remain controllable and able to descend to a landing after any one motor stops, at any airspeed from 1.3 times the REQ-AF-74 stall speed upward. | The propulsion layout is open. A multi-motor layout adds an asymmetric-thrust failure case, and one of the current Believer's motors failed on the bench on 2026-09-26. Source: Derived (hazard). | A, then T - simulated motor stop at a safe height |
| REQ-AF-32 | Under full structural deflection, each propeller shall clear the airframe by at least TBD mm. | Propeller contact with the airframe destroys the propeller and damages structure. Source: Derived (hazard). | A - clearance under deflection; I - static clearance |

### 4.5 Power, Battery and Centre of Gravity

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-40 | For every approved battery and payload configuration, adjusting the battery position alone shall place the CG within the REQ-AF-43 envelope, without ballast, in steps of no more than TBD mm. | The current airframe needs supplementary ballast to reach its CG. Source: Derived from the ConOps. | I - CG measured at the extremes of the approved configurations |
| REQ-AF-41 | The battery shall stay in position under TBD g forward and TBD g vertical acceleration. | A battery that shifts moves the CG out of the envelope and can damage wiring. The values come from the hard-landing case (REQ-AF-55) and ground handling. Source: Derived. | T - retention loaded to the specified accelerations, no movement |
| REQ-AF-42 | **Stakeholder constraint.** The airframe shall provide the space, mounting points, cooling airflow and wiring access required by the custom PDB, as set out in `power-distribution-board-requirements.md`. | The custom PDB replaces the current power module. Source: stakeholder constraint. | I - against the PDB envelope once that document fixes it |
| REQ-AF-43 | The aircraft shall be statically stable in pitch and controllable at every CG position from TBD to TBD % MAC. | The range depends on the aerodynamic configuration: a conventional tail typically allows about 25-30% MAC, a flying wing much less. Source: Derived from the aerodynamic configuration. | A - stability analysis; then T - flights at the forward and aft limits |

### 4.6 Takeoff, Landing and Ground Operations

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-50 | The aircraft shall take off and land without hand launch, a launch dolly, a catapult or any other external launch or recovery device. | Dependence on an external launch method and belly landing is a limitation of the current airframe (Section 2). Source: Derived from the ConOps. | D |
| REQ-AF-51 | During take-off and landing on the representative grass surface, the aircraft shall stay within TBD m of the runway centreline. | Grass strips are narrow and directional control on the ground is a known problem on the current aircraft. Source: Derived from the ConOps. | T - ULog track over 3 take-offs and 3 landings |
| REQ-AF-52 | **Stakeholder constraint.** The aircraft shall take off and land on wheeled landing gear. | Wheeled gear enables REQ-AF-50 and removes the belly landing. Retraction is preferred but not required (Section 2). Source: stakeholder constraint. | I |
| REQ-AF-53 | At the reference mission mass, in nil wind, on the representative grass surface, the take-off distance to a height of 15 m (TBD) shall not exceed 100 m. | Typical club strips are about 100 m; the BNEMAC main strip is 109 m. Source: project field-length target. | T - distance from ULog over 3 take-offs, corrected to nil wind |
| REQ-AF-54 | At the reference mission mass, in nil wind, on the representative grass surface, the landing distance from a height of 15 m (TBD) to a stop shall not exceed 100 m. | As REQ-AF-53. Source: project field-length target. | T - distance from ULog over 3 landings, corrected to nil wind |
| REQ-AF-55 | At the reference mission mass, the aircraft shall withstand a landing at a sink rate of TBD m/s without damage. | Defines the hard-landing case for the gear, structure, battery retention and payload. Source: Derived. | A, then T - gear drop test at the specified sink rate |
| REQ-AF-56 | The aircraft shall take off and land with a crosswind component of up to TBD m/s. | Grass strips offer one or two directions, so the wind is rarely straight down the strip. Source: Derived from the ConOps. | T - take-offs and landings in measured crosswind |

### 4.7 Payload - Camera Systems

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-60 | The aircraft shall carry a mission camera payload of up to TBD g within a TBD x TBD x TBD mm envelope, and supply it with up to TBD W. | The camera is not yet selected; the envelope sizes the bay and power budget. Source: Derived from the ConOps. | I - envelope and mounts measured; T - power supplied at the limit |
| REQ-AF-61 | The FPV camera shall have at least TBD° horizontal and TBD° vertical field of view ahead of the aircraft, unobstructed by the airframe or propellers. | The pilot needs a clear forward view. Source: Derived from the ConOps. | I - camera image checked on the ground |
| REQ-AF-62 | With the landing gear at maximum compression, no part of the mission camera or its mount shall be the lowest point of the aircraft. | The camera is expected to be the most valuable single component and must not take ground contact. Source: Derived. | I |
| REQ-AF-63 | The mission camera and its mount shall withstand the REQ-AF-55 landing case without damage. | As REQ-AF-62. Source: Derived from REQ-AF-55. | A, then T - with REQ-AF-55 |
| REQ-AF-64 | Camera payload modules within the REQ-AF-60 envelope shall be interchangeable through one defined mechanical and electrical interface, without structural modification to the airframe. | Different missions need different cameras; the current airframe has no swappable payload provision. Source: Derived from the ConOps. | D - two payload modules exchanged |

### 4.8 Performance and Handling

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-70 | In steady level flight at 16 m/s (TBD) at the reference mission mass, the electrical power drawn by the propulsion shall not exceed TBD W. | Cruise power is the efficiency target that the 30-minute endurance (REQ-AF-71) depends on. The value comes from the mission energy budget (Section 7). Source: Derived from REQ-AF-71. | T - logged power over a level cruise leg flown in both directions |
| REQ-AF-71 | On the reference mission profile, in the reference mission configuration, the aircraft shall stay airborne for at least 30 minutes and land with at least TBD% of battery capacity remaining. | Endurance is the mission priority (Section 2). Source: project endurance target. | T - timed flight on the reference profile |
| REQ-AF-72 | At the reference mission mass, the aircraft shall sustain steady level flight at 16 m/s (TBD). | Design cruise speed from the trade study in Section 3e. Source: Derived (Section 3e). | T - level cruise leg |
| REQ-AF-73 | At the reference mission mass, in level flight at full throttle, the aircraft shall reach at least 25 m/s (TBD). | Wind penetration margin above cruise (Section 3e). Source: Derived (Section 3e). | T - level run at full throttle, flown in both directions |
| REQ-AF-74 | At the reference mission mass, the stall speed shall not exceed TBD m/s. | The stall speed sets the take-off and landing distances (REQ-AF-53, REQ-AF-54) and the margin at lift-off. Source: Derived from REQ-AF-53 and REQ-AF-54. | A, then T - three stall breaks, wings level, throttle at idle |
| REQ-AF-75 | At full throttle, at any airspeed from 1.3 times the REQ-AF-74 stall speed to the REQ-AF-73 top speed, the aircraft shall hold wings level with no more than TBD% roll stick. | The current Believer rolls left with power: in the full-throttle climb on 2026-12-13 it needed 42% right stick on average before the aircraft crashed. Source: Derived (test experience). | T - ULog roll stick and attitude in a full-throttle climb and level run |

### 4.9 Environmental

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-80 | The aircraft shall meet its performance requirements at ambient temperatures from TBD °C to TBD °C. | The aircraft flies in South East Queensland summers. Source: Derived from the ConOps. | A; T - flight at the hottest ambient available |
| REQ-AF-81 | After a full-throttle climb of TBD min at the REQ-AF-80 maximum ambient, the motor, ESC and battery temperatures shall stay within their manufacturers' ratings. | On 2026-09-26 a motor failure melted its printed PETG mount, and the current ESCs sit enclosed in the wing without airflow. Source: Derived (test experience). | T - temperatures logged or measured immediately after the climb |
| REQ-AF-82 | No printed or bonded structure shall deform permanently after TBD h at TBD °C, representing storage in a closed car in summer. | Printed thermoplastics soften and creep at temperatures a closed car reaches. Source: Derived from the structural concept. | T - heat soak of the airframe or representative parts, then a dimensional check |

### 4.10 Human Factors and Logistics

| ID | Requirement | Rationale | Verification |
|---|---|---|---|
| REQ-AF-90 | In its transport configuration, the complete aircraft and its ground equipment shall fit inside the cargo space of the reference passenger car (TBD), without a roof rack, trailer or van. | The team transports the aircraft in private cars. Source: Derived from the ConOps. | D - loaded into the reference car |
| REQ-AF-91 | Two trained people shall take the aircraft from its transport configuration to mechanically assembled and electrically connected in less than 5 minutes, without tools. Preflight inspection and functional checks are not included in this time. | Quick field assembly (Section 2). Source: Derived from the ConOps. | T - timed assembly by two people, 3 trials |

## 5. Verification Status

| ID | Method | Status | Evidence |
|---|---|---|---|
| REQ-AF-01 | I | Open | - |
| REQ-AF-02 | I | Open | - |
| REQ-AF-10 | D | Open | - |
| REQ-AF-11 | D | Open | - |
| REQ-AF-12 | I, A | Open | - |
| REQ-AF-13 | D | Open | - |
| REQ-AF-14 | I, D | Open | - |
| REQ-AF-15 | D | Open | - |
| REQ-AF-16 | A, T | Open | - |
| REQ-AF-17 | A, T | Open | - |
| REQ-AF-18 | I | Open | - |
| REQ-AF-20 | I | Open | - |
| REQ-AF-21 | T | Open | - |
| REQ-AF-22 | T | Open | - |
| REQ-AF-23 | T | Open | - |
| REQ-AF-24 | I | Open | - |
| REQ-AF-25 | I, A | Open | - |
| REQ-AF-26 | I | Open | - |
| REQ-AF-27 | T | Open | - |
| REQ-AF-28 | T | Open | - |
| REQ-AF-29 | T | Open | - |
| REQ-AF-30 | I | Open | - |
| REQ-AF-31 | A, T | Open | - |
| REQ-AF-32 | A, I | Open | - |
| REQ-AF-40 | I | Open | - |
| REQ-AF-41 | T | Open | - |
| REQ-AF-42 | I | Open | - |
| REQ-AF-43 | A, T | Open | - |
| REQ-AF-50 | D | Open | - |
| REQ-AF-51 | T | Open | - |
| REQ-AF-52 | I | Open | - |
| REQ-AF-53 | T | Open | - |
| REQ-AF-54 | T | Open | - |
| REQ-AF-55 | A, T | Open | - |
| REQ-AF-56 | T | Open | - |
| REQ-AF-60 | I, T | Open | - |
| REQ-AF-61 | I | Open | - |
| REQ-AF-62 | I | Open | - |
| REQ-AF-63 | A, T | Open | - |
| REQ-AF-64 | D | Open | - |
| REQ-AF-70 | T | Open | - |
| REQ-AF-71 | T | Open | - |
| REQ-AF-72 | T | Open | - |
| REQ-AF-73 | T | Open | - |
| REQ-AF-74 | A, T | Open | - |
| REQ-AF-75 | T | Open | - |
| REQ-AF-80 | A, T | Open | - |
| REQ-AF-81 | T | Open | - |
| REQ-AF-82 | T | Open | - |
| REQ-AF-90 | D | Open | - |
| REQ-AF-91 | T | Open | - |

## 6. Requirements Not Yet Written

- Payload stabilisation (fixed mount or gimbal, and the pointing stability it needs) - pending the camera selection.
- FPV camera adjustment, in flight or on the ground - pending the FPV field-of-view decision (REQ-AF-61).
- Propulsion requirements specific to the chosen layout (number and position of motors) - pending the configuration decision.
- Water and dust protection - pending a decision on whether operations in light rain or dusty conditions are wanted.

## 7. Open Items

- **Reference mission configuration and energy budget (REQ-AF-01, REQ-AF-70, REQ-AF-71, REQ-AF-72, REQ-AF-73)**: define the battery, payload mass, mission profile, atmospheric conditions and landing reserve used for performance verification, and the cruise power that follows from the 30-minute budget. The current Believer's manufacturer-quoted payload capacity is context only.
- **Serviceability (REQ-AF-10, REQ-AF-12)**: set the access time per component, and the reserved mass and volume for future equipment.
- **Avionics and RF thresholds (REQ-AF-22, REQ-AF-23, REQ-AF-27 to REQ-AF-29)**: set the RC range, bank angle and RSSI, telemetry packet loss, GNSS satellite count and HDOP, IMU vibration and heading-error limits.
- **Structural loads and concept (REQ-AF-16, REQ-AF-17, REQ-AF-55)**: set the limit load factors, confirm the factor of safety for printed parts, and set the hard-landing sink rate. A 3D-printed structure reinforced by carbon rods or tubes is the current baseline concept, not a mandatory solution: validate the print material, carbon load paths, joints, thermal and creep behaviour, structural allowables, repairability and achievable mass before PDR.
- **Fabrication path**: confirm printer access, build-volume constraints, quality control, and whether any specialist fabrication or outsourced work is required.
- **Tail and aerodynamic configuration**: intentionally left to the team's design judgement. The current Believer's V-tail is reference only.
- **Propeller clearances (REQ-AF-30, REQ-AF-32)**: set the minimum ground and airframe clearances.
- **Landing gear (REQ-AF-52)**: choose the wheel arrangement, and compare retractable with fixed gear on drag, mass, complexity and reliability. Automatic takeoff in PX4 steers with a wheel, not the rudder, so decide whether the gear needs a steerable wheel.
- **Ground surface and field operations (REQ-AF-30, REQ-AF-51, REQ-AF-53, REQ-AF-54, REQ-AF-56)**: define the representative grass height, unevenness, slope and condition; the centreline tolerance; the 15 m screen height; and the crosswind limit.
- **Camera payload envelope (REQ-AF-60, REQ-AF-62 to REQ-AF-64)**: define the approved camera mass, dimensions, power and interface.
- **FPV field of view (REQ-AF-61)**: define the required viewing angles.
- **Battery retention (REQ-AF-41)**: set the retention accelerations.
- **CG envelope and adjustment (REQ-AF-40, REQ-AF-43)**: derive the stable CG range and the adjustment step from the selected aerodynamic configuration and approved equipment range.
- **Airspeed envelope (REQ-AF-72, REQ-AF-73, REQ-AF-74)**: 16 m/s cruise remains provisional until checked against the drag polar, propulsion selection, payload camera and mission area-coverage need; validate the 25 m/s top speed against wind data from the intended operating sites; set the stall speed from the field-length requirements.
- **Handling (REQ-AF-75)**: set the roll-stick limit at full throttle.
- **Environment (REQ-AF-80 to REQ-AF-82)**: set the operating temperature range, the climb duration for the thermal check, and the storage soak temperature and time.
- **Transport envelope (REQ-AF-90)**: nominate the reference passenger car and its usable cargo-space dimensions.

Tracked in [AI-context/open-items.md](../../../AI-context/open-items.md).

## 8. Revision History

| Rev | Date | Description |
|---|---|---|
| 0.1 | 2026-08-20 | Initial draft, based on requirements supplied by Julian (accessibility/modularity, quick-release wings, connectorised wing roots, centralised FC, RF/EMI and GPS separation, contra-rotating props, component reuse, adjustable battery CG trim, endurance/stability/efficiency focus, mass/wingspan targets, tool-less access, grass-runway landing gear, gimbal camera pod, forward FPV mount) plus additional suggested requirements (standardised connector/wiring strategy, propeller-to-landing-gear clearance, positive battery retention, endurance/payload mass targets, transport/assembly-time consideration) - pending team review |
| 0.2 | 2026-08-20 | Resolved review feedback from Julian: softened the connector-standard requirement (REQ-AF-24) to reflect it's primarily an avionics-subsystem concern, not yet decided; added a signal-loom organisation/traceability requirement (REQ-AF-26); added Section 3b recording RF/EMI separation research against PX4/ArduPilot official documentation (no fixed numeric minimum exists in either - qualitative "maximum practical separation" is the actual guidance; added a quantified antenna-to-antenna wavelength-separation requirement, REQ-AF-22, since that is better-established RF practice); set an explicit 30-minute minimum mission-time target (REQ-AF-71); reworded the camera pod requirement (REQ-AF-60) to note the camera size/mass range it should support is not yet defined; added Section 4.9 (Human Factors and Logistics) with firm transport (fits a standard passenger car) and assembly-time (<5 minutes, no tools) requirements; reworded the propeller clearance requirement (REQ-AF-32) to specify no ground/airframe strike and no grass-cutting/uneven-terrain risk; clarified the launch dolly relationship - it continues supporting the current Believer independently, not superseded by this document; confirmed tail configuration is intentionally left open to the team |
| 0.3 | 2026-08-20 | Corrected the launch dolly relationship per Julian - the new airframe's landing gear will make the dolly obsolete once built, not a neutral separate decision as Rev 0.2 stated. Renamed Section 4.6 to "Launch, Landing Gear and Ground Operations" and added REQ-AF-52: a structural launch interface capable of accepting a catapult launch system, as a desirable additional departure method alongside grass-runway takeoff and hand-launch; added the catapult system's open items (system type, hard-point location, load rating, release mechanism) to Section 5 |
| 0.4 | 2026-08-20 | Corrected REQ-AF-52 per Julian - hand-launch is not a requirement for this airframe; removed it from the list of departure methods the catapult interface sits alongside, leaving only grass-runway takeoff (REQ-AF-50) |
| 0.5 | 2026-08-20 | Added REQ-AF-27 per Julian - the flight controller shall be mounted on vibration-damping isolation, attenuating motor/propulsion vibration to protect IMU sensor data quality |
| 0.6 | 2026-08-20 | Added REQ-AF-62 per Julian - the gimbal camera pod mount shall incorporate impact protection against hard-landing/belly-strike damage, given it is expected to be the airframe's highest-value single component |
| 0.7 | 2026-08-20 | Added REQ-AF-43 (CG target, 25-30% MAC, provisional pending a stability/tail-volume analysis on the new wing/tail) and REQ-AF-44 (battery slide adjustment travel, at least ±5% MAC) per Julian, to avoid repeating the current airframe's need for supplementary ballast |
| 0.8 | 2026-08-20 | Corrected REQ-AF-43/44 per Julian - the 25-30% MAC / ±5% MAC figures assumed a conventional tailed configuration and don't apply to a flying wing, which has no tail moment arm and typically needs a much narrower CG band and finer adjustment resolution. Reworded both requirements to derive the CG range/target and adjustment travel from a stability analysis matched to whichever tail configuration is chosen, with the conventional-tail figures kept only as a provisional reference point |
| 0.9 | 2026-08-26 | Added REQ-AF-72 (max operating altitude, 120m AGL, referenced against the project's existing geofence ceiling) and REQ-AF-73 (cruise airspeed target, 15-20 m/s, referenced against the current Believer's trim airspeed and manufacturer-recommended cruise speed) per Julian; flagged mission-specific operating altitude and the full stall/max airspeed envelope as open items pending the new wing's aerodynamic design |
| 1.0 | 2026-08-26 | Added Section 3c researching operating altitude against CASA's CASR Part 101 standard operating conditions and mission-specific remote sensing practice (shark-spotting precedent, vegetation/soil spectral discrimination studies, precision-agriculture survey altitudes), per Julian's request. Strengthened REQ-AF-72's regulatory citation; added REQ-AF-74, a 60-100m AGL typical mission operating altitude informed by that research. Resolved the mission-specific-altitude open item on this basis |
| 1.1 | 2026-08-26 | Split airspeed into two distinct requirements per Julian: reworded REQ-AF-73 as a single-point design cruise speed (15 m/s, the current Believer's actual as-flown trim) to optimise wing/propulsion efficiency around, rather than a range; added REQ-AF-75, a top-speed target (20 m/s) referenced against the current airframe's `FW_AIRSPD_MAX` and the original manufacturer's recommended cruise speed. Added Section 3d recording the airspeed reference data and the rationale for using the manufacturer's and as-flown figures for two different requirements rather than treating their disagreement as a contradiction |
| 1.2 | 2026-08-26 | Corrected methodology per Julian - requirements shall be derived primarily from mission need, not the current Believer airframe's specifications. Removed the Believer-derived 15/20 m/s figures as the basis for REQ-AF-73/75; both now call for a mission-based trade study (endurance, area-coverage rate, sensor motion-blur tolerance, regional wind conditions) not yet run, with the Believer's figures demoted to non-authoritative context only (Section 3d, reworded). Added a design-philosophy note to Section 2 stating this principle for the document going forward, and updated Section 5 with the specific mission inputs the airspeed trade study still needs |
| 1.3 | 2026-08-26 | Ran the design cruise speed trade study called for in Rev 1.2, per Julian's request. Added Section 3e benchmarking against comparable mission-class survey/mapping UAS (Quantum Trinity F90+, WingtraOne, senseFly eBee X - not the Believer), cross-checked against a motion-blur/GSD physics calculation using the IMX335 as an illustrative sensor stand-in. Resolved REQ-AF-73 to a provisional 16 m/s design cruise speed and REQ-AF-75 to a provisional 25 m/s top speed (informed by the Trinity F90+'s demonstrated 12 m/s in-cruise wind tolerance); both remain subject to final validation once the payload camera is chosen and site-specific wind data is gathered |
| 1.4 | 2026-12-08 | Reworked the requirements to state outcomes and interfaces rather than preferred design solutions. Removed the twin-motor/contra-rotating propulsion requirement (REQ-AF-30), component-reuse requirement (REQ-AF-31), and catapult-interface requirement (REQ-AF-52). Replaced the landing-gear prescription with a requirement for self-powered takeoff and landing from grass within 100m without hand launch or external launch/recovery equipment (REQ-AF-50). Moved altitude figures to the operating design basis; clarified deliberate stakeholder constraints; and rewrote serviceability, EMI, vibration, CG, payload, performance, transport, and assembly requirements for objective verification. |
| 1.5 | 2026-12-15 | Added REQ-AF-53 per Julian: the aircraft shall have landing gear, ideally retractable but not as a strict requirement. Reworded REQ-AF-50 to refer to it. Added a landing gear open item, including wheel steering for automatic takeoff. REQ-AF-52 is not reused, as it was the catapult interface removed in Rev 1.4 |
| 1.6 | 2026-12-19 | Converted to the house format (`AI-context/requirements-format.md`): each requirement now has a rationale, a verification method and a pass criterion; added Verification Status (Section 5) and Requirements Not Yet Written (Section 6); Open Items and Revision History are now Sections 7 and 8. Section 3a renamed Current Avionics Suite, updated to the fitted equipment (ZED-F9P primary GPS, M8N secondary), with propulsion (now the U5 KV400) and servos listed separately as candidates; added REQ-AF-18, the airframe accommodates the current avionics suite. Section 3d updated to the current parameters (20 and 28 m/s) and the measured stall speed. REQ-AF-01 deleted (now the design priority in Section 2); REQ-AF-44 merged into REQ-AF-40; deleted IDs REQ-AF-30, 31, 52, 72 and 74 shown as rows. Split REQ-AF-21, 22, 32, 50, 60 and 62, adding REQ-AF-28, 29, 34, 54, 55, 63 and 64. Rewrote REQ-AF-10, 12, 20, 23 to 27, 40, 41, 43, 51, 53, 70, 71, 73 and 75 with measurable values, many still TBD. Added structural loads (REQ-AF-16, 17), one-motor-out handling (REQ-AF-33), the hard-landing case (REQ-AF-56), crosswind (REQ-AF-57), stall speed (REQ-AF-76), roll trim at full throttle (REQ-AF-77) and the Environmental group (REQ-AF-80 to 82). Closed the regulatory weight-class open item: REQ-AF-02's 4 kg is well below the 7 kg heavy-model threshold |
| 1.7 | 2026-12-21 | Deleted requirements no longer keep placeholder rows: the rows for the IDs deleted in earlier revisions (REQ-AF-01, 30, 31, 44, 52, 72 and 74) are removed and each group renumbered to close the gaps. Mapping: REQ-AF-02 -> 01, 03 -> 02, 32 -> 30, 33 -> 31, 34 -> 32, 53 -> 52, 54 -> 53, 55 -> 54, 56 -> 55, 57 -> 56, 73 -> 72, 75 -> 73, 76 -> 74, 77 -> 75. Cross-references updated throughout. Earlier Revision History rows keep the numbers they were written with |
