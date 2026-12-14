# Custom Airframe - System Requirements

| | |
|---|---|
| **Document** | SRD-BELIEVER-AIRFRAME-001 |
| **Revision** | 1.5 |
| **Date** | 2026-12-15 |
| **Status** | Draft |

## 1. Scope

This document defines the requirements for a new, custom-designed airframe to replace the currently-fitted commercial MakeFlyEasy "Believer" airframe. It covers structural configuration, maintainability and modularity, avionics/EMI integration, propulsion integration, power and battery accommodation, ground operations, camera/payload provisions, and top-level mass/performance targets.

It does not cover the flight controller software or parameter configuration (`docs/engineering/ICD.md`, `docs/operations/manual.md`), the custom power distribution board (separate document, `power-distribution-board-requirements.md`), or the launch dolly (separate document, `launch-dolly-requirements.md`) - those remain their own subsystem documents. Their relationship to this new airframe is noted where relevant.

## 2. Purpose and Concept of Operations

The current Believer airframe is a commercial hobby platform not designed around this project's specific avionics fit, mission payload, or maintainability needs. A custom airframe is intended to address several limitations that recur through the project's build history: difficult access to internals for inspection and repair, no standardised way to add future hardware, no quick way to remove the wings for transport or maintenance, avionics packed close enough together to raise RF/EMI risk, dependence on an external launch method and belly landing, and no dedicated, swappable payload camera provision.

The new airframe is intended as an endurance-focused observation platform for remote sensing applications (`README.md`) - a specific mission has not yet been selected - prioritising range/loiter time, stability, and aerodynamic efficiency over manoeuvrability.

**Design philosophy**: requirements in this document shall be derived primarily from the mission need, not from the current Believer airframe's specifications. The current Believer is referenced throughout only as engineering context - lessons learned (Section 2 above), a structurally comparable reference point where no mission-derived alternative exists (e.g. CG target, REQ-AF-43), or an order-of-magnitude sanity check - and is called out explicitly wherever it is used that way, rather than treated as a design target in its own right.

Requirements state the capability, performance, operating envelope, or interface the aircraft must provide. A particular mechanism, component, material, or layout is not mandatory unless the requirement explicitly identifies it as a stakeholder constraint. Examples and candidate components are design guidance only.

**Operating design basis**: routine observation missions are expected to operate at 60-100m AGL, with 120m AGL as the baseline maximum under CASA's standard RPA operating conditions. These altitudes define the reference mission environment; they are not airframe design solutions. Performance verification shall use an approved reference mission configuration and profile once the payload, battery, and reserve policy are defined.

## 3. Reference Documents

- `README.md` - project purpose and mission
- `AI-context/project-notes.md` - current Believer airframe manufacturer specs (baseline reference only)
- `docs/engineering/ICD.md` - current avionics interfaces; most currently-fitted avionics are candidates to carry over (Section 3a)
- `docs/engineering/requirements/power-distribution-board-requirements.md` - custom PDB, expected to carry over onto the new airframe
- `docs/engineering/requirements/launch-dolly-requirements.md` - existing ground-roll launch cart concept for the current Believer airframe. The new airframe shall take off and land under its own power without depending on this dolly (REQ-AF-50); the dolly remains specific to the current Believer
- `docs/engineering/requirements/underslung-camera-mount-requirements.md` - existing modular camera-interface philosophy (fixed female base, swappable male carrier), retained as design guidance rather than a prescribed airframe solution
- `AI-context/open-items.md`

## 3a. Candidate Carried-Over Components (Reference Only)

Recorded here as a starting point for the new design - none of it is itself a requirement, and any item may be reconsidered if the new airframe's sizing or layout doesn't suit it.

| Component | Current role |
|---|---|
| Holybro Pixhawk 6X | Flight controller |
| Custom PDB (in development) | Power distribution and servo rail supply, once built - see `power-distribution-board-requirements.md` |
| u-blox NEO-M8N | Primary GPS |
| SparkFun ZED-F9P | RTK GPS (secondary) |
| Radiomaster DBR4 / GX12 Crush | RC link |
| RFD900x | Long-range telemetry |
| MS4525DO | Airspeed sensor |
| T-MOTOR MN3110 KV700 + T-Motor AIR 40A ESC | Propulsion (x2) |
| Hitec HS-5125MG / Emax ES3054 | Control surface servos - contingent on tail configuration (Section 5) |

## 3b. RF/EMI Separation - Research Findings (Reference Only)

Researched 2026-08-20 against PX4 and ArduPilot's official documentation, per Julian's request. Recorded here as reference data - none of it is itself a requirement (the actual requirements are REQ-AF-21 to REQ-AF-23).

- **No fixed numeric minimum separation distance exists in official PX4 or ArduPilot documentation.** Both projects' guidance for GPS/compass placement relative to ESCs, power wiring, motors, and other RF/EMI sources is qualitative only - "mount as far away from motor/ESC power lines and other sources of EMI as possible" (PX4, [Mounting a Compass (or GNSS/Compass)](https://docs.px4.io/main/en/assembly/mount_gps_compass)) and "use a mast up and away from magnetic sources" / "keep wires between the PDB, ESCs and battery as short as possible" (ArduPilot, [Magnetic Interference](https://ardupilot.org/copter/docs/common-magnetic-interference.html)). Neither document gives a target distance in mm/cm/inches. ArduPilot's [Cable Design Guidelines](https://ardupilot.org/plane/docs/common-cabling-guide.html) similarly say to "separate UART cables from high-power wires and sensitive sensors" without a number.
- **Physical basis for "as far as possible"**: ArduPilot's documentation notes magnetic field strength falls off with the cube of distance from the source - so even a modest increase in separation gives a disproportionately large reduction in interference. This is the underlying reason the official guidance is "maximise practical separation" rather than a fixed minimum: past a certain point the returns diminish sharply, but there's no single distance at which interference becomes "safe."
- **Antenna-to-antenna separation** is a different, better-quantified problem, governed by general RF antenna design practice rather than UAV-specific documentation: same-band antennas benefit from at least one wavelength of separation for good diversity/pattern independence - roughly 12cm at 2.4GHz. This is a general RF engineering principle, not a PX4/ArduPilot-specific figure.
- A third-party FPV build guide (not an official PX4/ArduPilot source) cites 15mm of physical separation between signal and power wiring as reducing coupled noise by roughly 90% - included here for context, but treated as a lower-confidence, non-authoritative figure rather than a design target.

**Practical implication for this airframe**: design to the qualitative principle (maximum practical separation between the FC/compass/GPS and every RF/EMI-emitting component), rather than trying to hit a specific number - there isn't an authoritative one to hit. The one place a real number applies is antenna-to-antenna spacing on the same band (~12cm at 2.4GHz).

Sources:
- [Mounting a Compass (or GNSS/Compass) - PX4 Guide](https://docs.px4.io/main/en/assembly/mount_gps_compass)
- [Magnetic Interference - ArduPilot Copter documentation](https://ardupilot.org/copter/docs/common-magnetic-interference.html)
- [Cable Design Guidelines - ArduPilot Plane documentation](https://ardupilot.org/plane/docs/common-cabling-guide.html)

## 3c. Operating Altitude - Research Findings (Reference Only)

Researched 2026-08-26 per Julian's request. Recorded here as reference data supporting the operating design basis in Section 2. A specific mission has not yet been selected for this project; the three mission types below are candidate remote-sensing applications used to bound a sensible altitude range, not a confirmed mission set.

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

The current Believer's airspeed figures are recorded below purely for order-of-magnitude context. **They are not used to derive REQ-AF-73 or REQ-AF-75.** The Believer is a different, smaller commercial airframe not designed around this project's mission, and its tuned parameters reflect that airframe's own wing loading and drag - not this project's mission needs. Cruise and top speed for the new airframe instead come from the mission-based trade study called for in REQ-AF-73/75 (endurance, area-coverage rate, sensor motion-blur tolerance, and wind penetration) - see Section 5 for what that study still needs.

| Source | Speed | Notes |
|---|---|---|
| Current Believer `FW_AIRSPD_TRIM` (as-flown) | 15 m/s | Context only |
| Current Believer `FW_AIRSPD_MAX` | 20 m/s | Context only |
| Original airframe manufacturer's recommended cruise speed | 20 m/s | Published spec (en.makeflyeasy.com, `AI-context/project-notes.md`) - context only; notably disagrees with the as-flown trim above, underlining that neither figure is a reliable stand-in for a mission-derived target |

## 3e. Design Cruise Speed - Trade Study

Conducted 2026-08-26 per Julian's request. This is the trade study REQ-AF-73/75 called for in Rev 1.2 - it does not use the current Believer as a reference (Section 3d); instead it benchmarks against comparable mission-class aircraft and cross-checks against sensor physics.

**Mission-class benchmarking.** Rather than an area-coverage-rate target or wind dataset that this project doesn't yet have, the most defensible near-term basis is published performance data from existing small fixed-wing survey/mapping UAS - aircraft actually built for this mission type, which is the right reference class per the design philosophy in Section 2 (unlike the Believer, an unrelated general-purpose hobby platform):

| Aircraft | MTOW | Wingspan | Cruise speed | Notes |
|---|---|---|---|---|
| Quantum Systems Trinity F90+ | 5.0 kg | 2.394 m | 17 m/s (optimal) | Closest match to this project's mass/wingspan targets (REQ-AF-02/03); wind tolerance in cruise flight rated to 12 m/s |
| WingtraOne | ~4.5 kg (VTOL, larger class) | - | 16 m/s (operational cruise) | VTOL hybrid, less directly comparable, but converges on the same speed |
| senseFly eBee X | 1.6 kg | 1.16 m | 11-30 m/s (wide range, smaller/lighter airframe) | Smaller aircraft, cruises toward the low end of its range for survey work |

The Trinity F90+ is the strongest comparison - it sits almost exactly in this project's target mass/wingspan class (REQ-AF-02: ≤4kg vs. its 5.0kg; REQ-AF-03: ≤3m vs. its 2.394m) and is a purpose-built mapping UAS, not a repurposed hobby airframe. Its 17 m/s optimal cruise, corroborated by WingtraOne's 16 m/s operational cruise on a different design, gives a **design cruise speed target of approximately 16 m/s** with reasonable confidence for this aircraft class.

**Motion-blur cross-check.** Using the IMX335 (the one candidate camera already on file, `AI-context/project-notes.md` - illustrative only, since the actual camera payload is unselected, REQ-AF-60 open item) as a stand-in sensor: pixel pitch ≈2.0µm, focal length 3.65mm. Ground sample distance (GSD) at altitude *h* is approximately `GSD = (pixel_pitch / focal_length) x h`, giving ≈3.3cm/pixel at 60m AGL and ≈5.5cm/pixel at 100m AGL (the Section 2 operating design basis). Motion blur distance is `groundspeed x exposure_time`; at 16 m/s cruise and a 1/500s exposure (a normal daylight shutter speed for outdoor UAV imaging), blur is ≈3.2cm - under one pixel of GSD at 60m AGL, and a fraction of a pixel at 100m AGL. Even at a slower 1/250s exposure, blur stays around 2 pixels, generally acceptable for visual detection tasks (though tighter for precision mapping/orthomosaic stitching). **Conclusion: 16 m/s is not motion-blur-limited** for any reasonable daylight shutter speed at the target altitude band - the mission-class benchmark and the sensor physics agree.

**Wind penetration.** The Trinity F90+ is independently rated for 12 m/s of wind tolerance in cruise flight at its 17 m/s cruise speed - i.e. it can make useful headway even when the wind is more than two-thirds of its cruise speed. Applying a similar margin to this project's ~16 m/s cruise target suggests a top speed on the order of 25 m/s (giving roughly 9 m/s of margin above cruise, comparable to Trinity's demonstrated performance with some added safety margin). This is a reasonable provisional target, but - unlike the cruise speed benchmark above - it has not been validated against actual wind conditions at this project's specific operating/flying sites, which remains a genuine gap (Section 5).

Sources:
- [senseFly eBee X - Drone Nerds Enterprise](https://enterprise.dronenerds.com/commercial-drone-platforms/sensefly-ebee-x/)
- [eBee X mapping drone - AgEagle Aerial Systems](https://www.sensefly.com/drones/ebee-x/)
- [WingtraOne Technical Specifications - Wingtra](https://wingtra.com/wp-content/uploads/Wingtra-Technical-Specifications.pdf)
- [Trinity F90+ eVTOL Fixed-Wing Mapping UAS - Quantum Systems technical datasheet](https://bdc.geospatial.d3e.fr/uploads/Fiche_technique_Quantum_Systems_Trinity_F90_52a4b763ad.pdf)
- [Quantum Systems Trinity F90+ - Synergy Positioning](https://www.synergypositioning.co.nz/products/gnss-equipment/led/quantum-systems-trinity-f90-plus)

## 4. Requirements

### 4.1 Functional / Mission

| ID | Requirement |
|---|---|
| REQ-AF-01 | The aircraft shall support endurance-focused remote-sensing and observation missions. Safe, controllable flight, endurance, stability, and aerodynamic efficiency take priority over manoeuvrability; aerobatic capability is not required. |
| REQ-AF-02 | Fully assembled, ready-to-fly mass in the approved reference mission configuration, including the operational battery and reference camera payload, shall not exceed 4kg. |
| REQ-AF-03 | **Stakeholder constraint.** Assembled wingspan shall not exceed 3m. |

### 4.2 Structural, Accessibility and Modularity

| ID | Requirement |
|---|---|
| REQ-AF-10 | Motors, ESCs, servos, and wing wiring shall be inspectable, adjustable, and replaceable without dismantling primary load-bearing structure or removing unrelated systems. |
| REQ-AF-11 | Each replaceable electrical or electronic component shall be independently removable and reinstallable without damage to the component or airframe. |
| REQ-AF-12 | The airframe shall provide defined equipment zones and mechanical interfaces for future hardware within allocated mass, volume, centre-of-gravity, power, and cooling limits. The interfaces and reserved capacity shall be baselined at PDR. |
| REQ-AF-13 | **Stakeholder constraint.** Each wing shall be removable and reinstallable without tools, within the assembly time specified by REQ-AF-91. |
| REQ-AF-14 | **Stakeholder constraint.** Each removable wing shall connect all electrical services through one connectorised interface at its wing root. The interface shall support the assembly time in REQ-AF-91 and prevent an incorrect or reversed connection. |
| REQ-AF-15 | The avionics, battery, and payload bays shall be accessible without tools and without removing unrelated equipment. |

### 4.3 Avionics Integration and RF/EMI

| ID | Requirement |
|---|---|
| REQ-AF-20 | The flight-controller installation shall comply with the selected controller's installation constraints and shall provide a documented position, orientation, and lever arm sufficient for accurate state estimation. |
| REQ-AF-21 | In all normal operating modes, propulsion, power, computing, and radio equipment shall not cause sensor errors, data loss, resets, or communication degradation beyond the acceptance limits defined in the system verification plan. |
| REQ-AF-22 | The antenna installation shall support simultaneous operation of all required radio links without unacceptable mutual interference and shall maintain the required link performance throughout the normal aircraft attitude envelope. Antenna placement and orientation shall be justified by RF assessment and ground test. |
| REQ-AF-23 | The GNSS installation shall provide reliable navigation performance throughout the normal aircraft attitude and operating envelope without unacceptable EMI or structural masking. Acceptance thresholds shall be defined for the selected receiver before CDR. |
| REQ-AF-24 | Airframe wiring interfaces shall conform to the system interface-control documentation and shall be unambiguous, maintainable, and compatible with the voltage, current, and signal requirements of the connected subsystems. |
| REQ-AF-25 | Wiring shall remain outside propeller arcs and the swept volume of control linkages under full control travel, vibration, and expected structural deflection. |
| REQ-AF-26 | Wiring shall be identifiable end-to-end, inspectable, and accessible for fault isolation and replacement. Signal and power wiring shall be segregated where required to satisfy REQ-AF-21. |
| REQ-AF-27 | Vibration at the flight-controller IMUs shall remain within the controller manufacturer's and flight software's acceptable limits throughout the normal operating envelope. |

### 4.4 Propulsion Integration

| ID | Requirement |
|---|---|
| REQ-AF-32 | Throughout ground handling, takeoff, landing, and normal operation, the propeller or propellers shall not contact the airframe, ground, or vegetation in a manner that could cause damage or loss of control. Compliance shall account for the representative grass surface in REQ-AF-51, full structural deflection, and normal ground-attitude variation. |

### 4.5 Power and Battery

| ID | Requirement |
|---|---|
| REQ-AF-40 | The aircraft shall provide sufficient centre-of-gravity adjustment to achieve the approved CG range across all approved battery and payload configurations without modifying the airframe or adding supplementary ballast. |
| REQ-AF-41 | The battery shall remain secured at its selected position under all expected flight, landing, and ground-handling loads. |
| REQ-AF-42 | **Stakeholder constraint.** The airframe shall provide the space, mounting interface, cooling, wiring access, and electrical interfaces required by the approved custom PDB. |
| REQ-AF-43 | The aircraft shall have a defined, demonstrated stable and controllable CG envelope appropriate to its selected aerodynamic configuration. The approved CG limits and target shall be established by analysis before CDR, verified during test, and documented for operation. |
| REQ-AF-44 | CG adjustment shall provide sufficient range and resolution to place the aircraft within the approved envelope in REQ-AF-43 despite build tolerance and approved equipment, battery, and payload variation. |

### 4.6 Takeoff, Landing and Ground Operations

| ID | Requirement |
|---|---|
| REQ-AF-50 | The aircraft shall take off under its own power and land on a grass field, with neither operation requiring hand launch, a launch dolly, a catapult, or any other external launch or recovery device. The available runway length for each operation shall not exceed 100m. The landing gear is covered by REQ-AF-53. |
| REQ-AF-51 | The aircraft shall complete ground handling, takeoff, and landing on the representative grass surface without loss of directional control, propeller strike, or structural damage. The representative grass height and surface-unevenness envelope shall be defined before PDR. |
| REQ-AF-53 | The aircraft shall have landing gear that supports it during ground handling, takeoff and landing on the representative grass surface. The landing gear should ideally be retractable. Retraction is a preference, not a mandatory requirement, and fixed gear is acceptable. The wheel arrangement is left to the design team. |

### 4.7 Payload - Camera Systems

| ID | Requirement |
|---|---|
| REQ-AF-60 | The aircraft shall accommodate approved mission-camera payloads within a defined mass, volume, power, field-of-view, and stabilisation envelope. Approved payload modules shall be interchangeable through a defined interface without structural modification to the airframe. |
| REQ-AF-61 | The aircraft shall accommodate an FPV camera with an unobstructed forward field of view sufficient for safe operation. |
| REQ-AF-62 | The mission-camera payload and its attachment shall prevent ground contact during normal operations and shall protect the payload from damage under the approved normal- and hard-landing load cases. |

### 4.8 Performance

| ID | Requirement |
|---|---|
| REQ-AF-70 | At the 16 m/s design cruise point and in the approved reference mission configuration, the aircraft shall meet the aerodynamic-performance and cruise-power targets derived from the approved 30-minute mission energy budget. |
| REQ-AF-71 | The aircraft shall achieve at least 30 minutes airborne time in the approved reference mission configuration and mission profile while retaining the landing reserve defined by the operational safety plan. |
| REQ-AF-73 | The aircraft shall sustain steady, level flight at the provisional design cruise speed of 16 m/s in the approved reference mission configuration while meeting REQ-AF-71. The cruise point shall be confirmed against the final drag polar, propulsion selection, and payload before CDR. |
| REQ-AF-75 | The aircraft shall achieve a top speed of at least 25 m/s in the approved reference mission configuration while retaining adequate controllability and structural margin. The target remains provisional until validated against site wind data before CDR. |

### 4.9 Human Factors and Logistics

| ID | Requirement |
|---|---|
| REQ-AF-90 | In its transport configuration, the complete aircraft and required ground equipment shall fit within the nominated passenger-car cargo envelope without a roof rack, trailer, or van. The reference vehicle and usable cargo envelope shall be defined before PDR. |
| REQ-AF-91 | Two trained people shall be able to transition the aircraft from its transport configuration to mechanically assembled and electrically connected in less than 5 minutes without tools. Normal preflight inspection and functional checks are excluded from this assembly-time measurement. |

## 5. Open Items

- **Reference mission configuration and energy budget (REQ-AF-02/70/71/73/75)**: define the battery, payload mass, mission profile, atmospheric conditions, and landing reserve used for performance verification. The current Believer's manufacturer-quoted payload capacity is context only.
- **Serviceability acceptance criteria (REQ-AF-10 to REQ-AF-15)**: assign removal/access times and any permitted tools for the components that require quantitative maintenance targets.
- **Avionics and RF acceptance limits (REQ-AF-20 to REQ-AF-27)**: define the selected equipment, link-performance thresholds, GNSS thresholds, and acceptable IMU-vibration limits in the system verification plan and interface-control documentation.
- **Tail and aerodynamic configuration**: intentionally left to the team's design judgement. The current Believer's V-tail is reference only.
- **Structural concept**: a 3D-printed structure reinforced by carbon rods or tubes is the current baseline concept, not a mandatory solution. The team shall validate the print material, carbon load paths, joints, thermal/creep behaviour, structural allowables, repairability, and achievable mass before PDR.
- **Fabrication path**: confirm printer access, build-volume constraints, quality control, and whether any specialist fabrication or outsourced work is required.
- **Landing gear (REQ-AF-53)**: choose the wheel arrangement, and compare retractable with fixed gear on drag, mass, complexity and reliability. Automatic takeoff in PX4 steers with a wheel, not the rudder, so decide whether the gear needs a steerable wheel.
- **Ground surface definition (REQ-AF-32/50/51)**: define the representative grass height, surface unevenness, slope, and surface condition used for design and verification.
- **Camera payload envelope (REQ-AF-60/62)**: define approved camera mass, dimensions, power, required stabilisation, field of view, and normal/hard-landing load cases.
- **FPV field of view (REQ-AF-61)**: define the required viewing angle and whether in-flight or ground adjustment is needed.
- **Transport envelope (REQ-AF-90)**: nominate the representative passenger vehicle and usable cargo-space dimensions.
- **Regulatory weight class**: check the 4kg limit in REQ-AF-02 against the applicable CASA category and intended operating approvals once the design mass is firmer.
- **Design cruise speed (REQ-AF-73)**: 16 m/s remains provisional until checked against the actual drag polar, propulsion selection, payload camera, and mission area-coverage requirement.
- **Top speed and wind penetration (REQ-AF-75)**: validate the provisional 25 m/s target against wind data from the intended operating sites.
- **Airspeed envelope**: derive stall speed, manoeuvring speed, and the remaining controlled-airspeed envelope from the selected aerodynamic design.
- **CG envelope and adjustment (REQ-AF-40/43/44)**: derive the stable CG range, target, and required adjustment resolution from the selected aerodynamic configuration and approved equipment range.

Tracked in [AI-context/open-items.md](../../../AI-context/open-items.md).

## 6. Revision History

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
