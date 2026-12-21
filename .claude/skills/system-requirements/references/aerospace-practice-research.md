# Borrow aerospace's documentation core, not its ceremony

> **QUTAS tailoring note.** This is the research record behind the `system-requirements` and `test-report` skills. Where it recommends something the team has decided against, `AI-context/requirements-format.md` and `AI-context/test-report-format.md` win. Decided so far: requirement IDs are renumbered when a requirement is deleted, not reserved; verification status lives in each SRD's Verification Status table, not a separate generated matrix.

NASA, ESA/ECSS, the US DoD, ISO/IEC/IEEE 29148, INCOSE and the flight-test and accident-investigation communities lay their documents out differently, but they share one core. **A requirement is a uniquely numbered, singular "shall" statement with a measurable value and tolerance. It carries a rationale, a trace to its parent, and a verification method chosen when the requirement is written.** **A test report is evidence that points back to those IDs.** It records exactly what was tested, in what configuration and with which calibrated instruments. It states pass/fail criteria that were fixed before the test, logs deviations from the plan (or says "none"), keeps anomalies separate from failures, and gives a verdict for each requirement that updates a verification matrix. Flight testing and investigation add three things:

- incremental build-up, with a hazard analysis and termination criteria;
- a chain in which data supports a finding, the finding supports a conclusion, and the conclusion supports a recommendation;
- the ICAO/ATSB separation of facts, analysis and graded findings.

QUTAS's Markdown already does the hard cultural part. Reports are dated, cite ULog timestamps, say what "the log shows" separately from what is inferred, and include Limitations sections. SRDs keep revision histories and keep reference data out of the requirements. **What is missing is the link between the two sets of documents.** No test report in the Believer repo cites a REQ ID. SRD requirement rows hold only an ID and text, with no rationale, parent, method or criterion. Several REQ-DOL statements depend on words nobody can test, such as "stable", "cleanly" and "reliably". So the two skills should enforce a small schema that a script can check, not import heavyweight process:

- about eight fields per requirement;
- a list of words to flag;
- one test-report core with three variants;
- a verification matrix generated from the IDs.

The structural claims below mostly rest on primary texts read directly. INCOSE rule definitions, ARP4754A, the ISO 29148 attribute clause, the USAF report author's guide and the US Navy deficiency scheme rest on secondary summaries or search snippets, and are labelled as such.

## Evidence base: what was read and what was not

The research behind this report read a substantial set of primary standards directly. Several important documents could only be reached through tables of contents, search snippets or secondary summaries. The table below sets the confidence level used in the rest of the report. Claims in the last row are leads to check before they are encoded in a skill. They are not findings.

| Evidence tier | Sources | Used for |
|---|---|---|
| **Primary, read directly** | NASA SE Handbook SP-2016-6105 Rev 2 (§3.11, 4.2, 5.3, 6.2, App. C, D); ECSS-E-ST-10-06C (2009); ECSS-E-ST-10-02C (2009); ECSS-E-ST-10-03C (2012); ECSS-Q-ST-10-09C Rev.1 (2018); DI-IPSC-81431A SSS DID (scanned, some pages); DI-NDTI-80809B (poor OCR); MIL-HDBK-831A; GSFC-STD-7000B (GEVS); MIL-STD-810H Method 503.7; NASA AFRC airworthiness annex (NTRS 20180002148); ATSB terminology pages; EARS (Mavin); Femmer et al. requirements-smells study; AUVSI SUAS 2024 and AIAA DBF 2024-25 rules; MAAA MOP015; 14 CFR 21.35 | Document outlines, per-requirement fields, wording rules, test report/procedure/VCD/NCR contents, review gates, hazard scales, finding taxonomy |
| **Primary, table of contents or snippets only** | ISO/IEC/IEEE 29148:2018 (TOC); FAA REMH DOT/FAA/AR-08-32 (TOC); 412TW-TIH-22-02 Test Report Author's Guide (snippets); FAA Orders 8110.4C and 4040.26C (snippets); CASA education/drone pages (search summaries) | SyRS outline, rationale rules, USAF report principles, THA risk timing, regulatory context |
| **Secondary** | INCOSE GtWR v4 (quick-reference card, Jama, arXiv meta-model paper); ARP4754A (Jama guide); ICAO Annex 13 report format (ICAO workshop slides, SKYbrary); IEEE 829 (Wikipedia); DOORS attribute practice (slide snippets) | R1–R42 rule list, derived-requirement handling, accident-report structure, test log/anomaly report concept |
| **Unverified background (flagged in notes)** | MIL-STD-961E six-section layout and MIL-STD-490 spec types; 29148 §5.2.8 attribute list; ARP4754A §5.3 requirement types; USAF recommendation numbering, rating scales and DR Category I/II; USN Part I/II/III deficiencies; Cooper-Harper level boundaries; ATSB report section layout; NPR 8621.1 mishap report; CASA standard operating conditions (≤120 m AGL, 30 m from people, etc.) | Not relied on. Listed for later checking |

Some of the ECSS texts that were read have newer revisions. ECSS-E-ST-10-02C Rev.1 (2018) and ECSS-E-ST-10-03C Rev.1 (2022) were not compared against the 2009 and 2012 texts used here. No check was made for a revision of ECSS-E-ST-10-06C newer than 2009.

## Every tradition fixes the outline and pushes verification out of the prose

The four document traditions agree more than their numbering suggests. The **DoD System/Subsystem Specification (DI-IPSC-81431A)** uses a fixed numbered outline. §1 is Scope, §2 Referenced documents, and §3 Requirements, which splits into eighteen sub-paragraphs from 3.1 *Required states and modes* through capabilities, external and internal interfaces, safety, environment, design and construction constraints, and 3.18 *Precedence and criticality*. §4 is Qualification provisions, §5 Traceability and §6 Notes. **A tailored-out paragraph keeps its number and the words "This paragraph has been tailored out", and an empty paragraph states "there are no requirements"**, so numbering stays stable across documents ([DI-IPSC-81431A](https://everyspec.com/DATA-ITEM-DESC-DIDs/DI-IPSC/download.php?spec=DI-IPSC-81431A.003758.pdf)). The same DID makes three further rules:

- Every requirement gets a project-unique identifier "to support testing and traceability".
- Only characteristics that are conditions for acceptance belong in §3.
- Characteristics of an external interfacing system must be written as assumptions or "When [the other entity] does this, the system shall…", never as requirements on that other entity.

Paragraphs 3.4–3.11 were inferred from the DID's own cross-references, not read page by page.

**ECSS-E-ST-10-06C is the most explicit public standard on per-requirement attributes.** Its normative Technical Specification outline runs:

1. Introduction
2. Applicable and reference documents
3. User's need
4. Selected concept
5. **Life profile**, with an ID for each situation
6. **Environment and constraints**, with an ID for each environment
7. Requirements

Each requirement must be quantified, justified, and assigned a **named responsible entity**. It must be backward- and forward-traceable, unambiguous, unique, singular and self-contained, and verifiable by approved methods. It needs **"a tolerance … specified for each parameter/variable"** and an identifier that "should reflect the requirement type" and its life-profile situation. Requirements are grouped by type, and **informative clauses may not contain requirements** ([ECSS-E-ST-10-06C](https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-10-06C6March2009.doc)). ECSS defines twelve requirement types: functional, mission, interface, environmental, operational, human factor, logistics support, physical, product assurance, configuration, design and verification.

ISO/IEC/IEEE 29148:2018 adds the most complete category checklist for a system specification. From its table of contents, its SyRS outline runs from purpose, scope and system overview through functional, usability, performance and interface requirements, then operations, modes and states, physical characteristics, environmental conditions, security, policy and regulation, sustainment, and packaging and transport. It ends with **§9.5.18 Verification and §9.5.19 Assumptions and dependencies** ([ISO 29148 TOC via DIN](https://www.din.de/de/mitwirken/normenausschuesse/nia/veroeffentlichungen/wdc-beuth:din21:299567544/toc-3025650/download)). The attribute clause (§5.2.8) is paywalled. The attribute list commonly attributed to it is unverified.

NASA does not mandate an SRD template. It does define the clearest **per-requirement metadata record** in its Table 4.2-2:

1. Requirement ID
2. Rationale
3. Traced from
4. Owner
5. Verification method
6. Verification lead
7. Verification level

([NASA SEH Rev 2, p.60](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)). One researcher read this table directly. Another found it unreadable as an image, so treat the exact wording as primary but transcribed once.

NASA says rationale should record four things ([NASA SEH 4.2](https://www.nasa.gov/reference/4-2-technical-requirements-definition/)):

- the reason, citing the parent requirement or trade study;
- assumptions;
- the relationship to the ConOps;
- design constraints, including why any prescribed method was chosen.

The **TBD/TBR rule** is the most practical idea in the whole set. Minimise TBDs. Instead, give a best estimate marked **TBR**, with its rationale, the closing action, a responsible owner and a due date, all tracked in a maintained list. Confirm assumptions before baselining ([NASA SEH App. C](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement)).

Traceability is bidirectional. A requirement with no valid parent is either marked "self-derived" or treated as possible gold-plating ([NASA SEH 6.2](https://www.nasa.gov/reference/6-2-requirements-management/)).

**The traditions disagree mainly on where the verification matrix lives**, and that choice matters for a Git repo:

- **DoD**: in §4 of the specification, as a table or as per-requirement annotations.
- **NASA**: the Requirements Verification Matrix sits in the V&V Plan, not the SRD ([NASA SEH App. D](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)).
- **ECSS**: in a separate, living Verification Control Document.

Civil aviation adds one concept worth keeping. Under ARP4754A, **derived requirements**, those not directly traceable to a parent, are fed back to the safety assessment so that new failure conditions get evaluated ([Jama ARP4754A guide, secondary](https://www.jamasoftware.com/requirements-management-guide/aerospace-and-defense/arp4754a/)). The full DAL machinery is irrelevant at Believer's scale. A "Derived" flag with a source, such as a hazard ID or design decision, costs nothing.

## One shall, one number, one tolerance: five sources agree on wording

The wording rules converge strongly. NASA App. C sets the verbal forms: **"shall" = requirement, "will" = fact or purpose, "should" = goal**. Its template is "The [product] shall [action verb] [observable result]". It also says:

- write tolerances on every performance value;
- state what, not how;
- put operator actions ("the operator shall…") in the ConOps, not the requirement;
- write positively and avoid "shall not";
- give one subject and one predicate per requirement;
- keep the rationale separate from the statement.

The validation checklist bans unverifiable words: "flexible, easy, sufficient, safe, adequate, user-friendly, fast, robust, minimize, maximize" and "-ly"/"-ize" words generally. It adds two tests that are useful for a student team. **Ask "what is the worst that happens if it is left out?"**, and ask whether the tolerance could double or triple without harm ([NASA SEH App. C](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement)).

ECSS §8.3 defines shall / should / may / can and publishes a banned list ([ECSS-E-ST-10-06C](https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-10-06C6March2009.doc)). The list includes "and/or, etc., goal, relevant, necessary, appropriate, as far as possible, optimize, minimize, maximize, typical, rapid, user friendly, easy, sufficient, enough, suitable, satisfactory, adequate, quick, best possible, great, small, large, state of the art". ECSS also adds a rule that matters for a UAS: **where a value could be read more than one way, the measurement method belongs in the requirement**. Mass needs "with or without battery"; endurance needs airspeed, mass and reserve.

INCOSE's Guide to Writing Requirements v4 (2023) gives 15 quality characteristics and 42 rules in 14 categories. The highest-value rules for a small team are:

- **R1** structured statements;
- **R2** active voice;
- **R7–R9** vague terms, escape clauses and open-ended clauses;
- **R18–R20** single thought, no combinators, purpose phrases go in the rationale;
- **R24** no pronouns;
- **R27** explicit conditions;
- **R31** solution-free;
- **R33/R34** tolerances and measurable performance.

The rule names come from a secondary quick-reference card that matches the v3 numbering ([GtWR v4 quick reference, secondary](https://ssaleem74.github.io/incose-requirements-workbench/quick-reference-card.pdf); [Jama summary](https://www.jamasoftware.com/requirements-management-guide/writing-requirements/incose-requirements-writing-guide/)). INCOSE's own summary sheet refused automated fetch, so the one-line definitions are paraphrases. **Sources conflict on whether R16 permits "shall not".** The safe rule is to allow it only for genuine prohibitions, such as safety interlocks.

**EARS gives the sentence template that satisfies several of those rules at once.** It came out of Rolls-Royce's work on jet-engine airworthiness requirements and is used by Airbus, Honeywell, NASA and others. It allows zero or more preconditions, at most one trigger, exactly one system name, "shall", and one or more responses, always in that order. Its five patterns are ([EARS, Mavin](https://alistairmavin.com/ears/)):

| Pattern | Template |
|---|---|
| Ubiquitous | The <system> shall … |
| State-driven | While <state>, the <system> shall … |
| Event-driven | When <trigger>, the <system> shall … |
| Optional feature | Where <feature is included>, the <system> shall … |
| Unwanted behaviour | If <fault>, then the <system> shall … |

The patterns can be combined. EARS suits behavioural requirements such as failsafes, modes and release mechanisms. Physical and constraint requirements stay ubiquitous.

The FAA Requirements Engineering Management Handbook (TOC only) separates requirements from **environmental assumptions**, says not to put rationale inside requirements, and says not to put requirements inside rationale ([FAA AR-08-32](https://www.faa.gov/sites/faa.gov/files/aircraft/air_cert/design_approvals/air_software/AR-08-32.pdf)).

On automation, Femmer et al. turned the ISO 29148 language criteria into detectable "smells": subjective language, ambiguous adverbs, loopholes, open-ended terms, superlatives, comparatives, negatives, vague pronouns and incomplete references. They found **59% precision at 82% recall**, useful as a supplement to review but not a replacement ([Femmer et al.](https://arxiv.org/pdf/1611.08847)). For a skill, flagged words should prompt a rewrite with justification. They should not be rejected automatically.

## Test documents layer as: plan, criteria, as-run, verdict, matrix

ECSS gives the cleanest conceptual model of ground and bench test documentation, in five layers ([ECSS-E-ST-10-03C](https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-10-03C1June2012.pdf); [ECSS-E-ST-10-02C](https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-10-02C6March2009.pdf)):

1. **Test plan (AITP).**
2. **Test Specification (TSPE)**: the requirements under test, extracted from the VCD, with **"pass/fail criteria with tolerance … error budgets and confidence levels"**.
3. **Test Procedure (TPRO)**: step-by-step instructions with expected results. It is filled in during execution and becomes the **"as-run" procedure**. It carries placeholders for "procedure variations, together with justification" and "anomalies", and records the item's configuration **"including deviations from the specified standard and the software version"**.
4. **Test Report (TRPT)**: results with the as-run procedure, an **Anomalies** section, and Conclusions that list requirements "in correlation with the VCD" with a verification close-out judgement.
5. **Verification Control Document (VCD)**: a ten-column living matrix, covered below.

**For simple tests, ECSS explicitly allows the TSPE and TPRO to be merged.** That is the licence for a single QUTAS test card.

ECSS ranks verification methods in precedence order: test (including demonstration), analysis (including similarity), review-of-design, inspection. **All safety-critical functions must be verified by test**, and requirements verified only by analysis or review-of-design need a risk assessment. ECSS also sets a quantitative rule a team can use directly: **measurement accuracy at least one third of the tolerance being verified**, with measured values used for verdicts "account[ing] for test inaccuracies and tolerances".

NASA's Table 5.3-1 gives matching lists of what a procedure and a report must contain ([NASA SEH 5.3](https://www.nasa.gov/reference/5-3-product-verification/); [SEH PDF](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)). The report must cover:

- the degree to which objectives were met;
- deviations and discrepancies;
- **the test configuration and its differences from flight configuration**;
- the result of each activity, with **the location of the data**;
- nonconformance summaries with dispositions and planned retest;
- conclusions and recommendations;
- **a copy of the as-run procedure, which may include redlines**;
- authentication.

NASA also asks the report to record **the version of the requirement set, the version of the product, and the version of tools and equipment**, which maps cleanly onto a git commit, a PX4 parameter file and a firmware tag. NASA defines a discrepancy as "any variance, lack of agreement, or contradiction with the required or expected outcome". When one is seen, the test stops, a report is raised, and analysis decides whether **the product, the procedure or the conduct** is at fault. Verification is complete only when there is documented objective evidence (or a waiver) **and all discrepancy and nonconformance reports are closed**.

The GEVS sample report form is the lightest "official" format found ([GSFC-STD-7000B](https://standards.nasa.gov/sites/default/files/standards/GSFC/B/0/gsfc-std-7000b_signature_cycle_04_28_2021_fixed_links.pdf)):

- a header block with item, serial number, level of assembly, **hardware type (engineering model, prototype, protoflight, flight)**, **initial test or retest**, procedure number and revision, and test-log reference;
- a continuation log of deviations and discrepancies, with the instruction **"state if there were no deviations"**.

The DoD documents add the most about instrument and certification detail. **DI-NDTI-80809B** wants several things ([DI-NDTI-80809B](https://everyspec.com/DATA-ITEM-DESC-DIDs/DI-NDTI/DI-NDTI-80809B_4269/)):

- a test-equipment table with model, serial number, **calibration status and accuracy**;
- results that include **matrices comparing results against requirements**;
- anomalies discussed with impact, cause and corrective action, including **discrepancies between the design and the tested configuration**;
- conclusions that keep objective and subjective findings distinct;
- recommendations that include the **pass/fail acceptability and disposition of the tested item**;
- certification statements, including one on requirements "not tested but previously validated" and by what means.

**MIL-HDBK-831A** asks for enough procedural detail for "separate formulation of conclusions by interested parties not witnessing the test", **success/failure criteria stated after each test**, tolerance brackets drawn on plots, and **exact measured values even for tests to destruction** ([MIL-HDBK-831A](https://everyspec.com/MIL-HDBK/MIL-HDBK-0800-0999/MIL-HDBK-831A_47112/)).

MIL-STD-810H splits each method's information into **pretest, during test and post-test**. It requires deviations and "procedural anomalies" to be recorded and gives explicit restart rules ([MIL-STD-810H Method 503.7](https://www.trentonsystems.com/hubfs/mil-std-810h-temp-shock.pdf)). If the facility undertests, resume. If it overtests, inspect before continuing. If the item fails, restart, preferably with a new item.

The anomaly vocabulary is consistent across regimes and worth adopting as three distinct things:

- **Deviation / procedure variation / redline**: a planned step that was changed during the run. It is recorded with a justification.
- **Discrepancy / anomaly**: an unexpected result. It is triaged as product, setup, procedure or conduct.
- **Nonconformance / failure**: the product does not meet a requirement. ECSS gives it a numbered NCR, classed minor or major. Minor NCs are disposed as return to supplier, use as-is, rework, repair or scrap, and a waiver is required for a major use-as-is or repair ([ECSS-Q-ST-10-09C Rev.1](https://ecss.nl/wp-content/uploads/2018/03/ECSS-Q-ST-10-09C-Rev.1%281March2018%29.pdf)).

IEEE 829 frames the anomaly report as something that **does not presume the product is at fault**. The expected result, the execution or the requirement may be wrong instead ([IEEE 829 summary, secondary](https://en.wikipedia.org/wiki/Software_test_documentation)).

No standard defines a "pass with deviation" verdict. ECSS expresses it as compliance **Yes/No/Partial** plus close-out **Open/Closed** with a reason and an evidence reference: report, NCR, waiver.

Two small ideas from certification practice carry over cheaply:

- **DO-160 Environmental Qualification Form:** lists every candidate environment and marks the untested ones "X", so "not tested" is explicit rather than silent ([FAA AC 21-16G](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_21-16G.pdf)).
- **FAA conformity inspection:** checks the test article and setup against drawings and the plan *before* a witnessed test ([FAA Order 8110.4C Chg 7, snippet](https://www.faa.gov/documentLibrary/media/Order/Order_8110.4C_CHG_7.pdf)). At QUTAS scale this becomes "photograph and record the as-tested configuration before arming".

## Flight test adds build-up, hazards and a data-to-recommendation chain

The USAF flight-test community codifies report writing in the **412th Test Wing Test Report Author's Guide (412TW-TIH-22-02, November 2022)**. It was seen only as search excerpts. Its confirmed principles are three. **"Substantiate conclusions and recommendations with data."** Results that seem to point the other way must be addressed, not ignored. Conclusions, ratings and recommendations are the report's key products, and **specific recommendations sit inside the results for the test objective they come from**, or in "Additional Findings", with an optional consolidated list ([412TW-TIH-22-02](https://apps.dtic.mil/sti/trecms/pdf/AD1188696.pdf)). The Executive Summary has five paragraphs and must state whether the overall objective was met. The paragraph names were not confirmed.

Four conventions are commonly described but **unverified** in this research:

- R1, R2… recommendation numbering in the imperative;
- satisfactory/marginal/unsatisfactory ratings;
- USAF Deficiency Report Category I/II;
- US Navy Part I/II/III deficiencies, and Cooper-Harper handling-qualities levels.

The confirmed point is narrower. Deficiency reporting is the central product. The DR is "the sole Air Force action document" for deficiencies ([EDWARDSAFBI 99-104, snippet](https://static.e-publishing.af.mil/production/1/edwardsafb/publication/edwardsafbi99-104/edwardsafbi99-104.pdf)). Severity schemes rank deficiencies by consequence and tie each rank to an urgency of correction. In civil certification, 14 CFR 21.35 requires flight testing to **stop where noncompliance is found until corrective action is shown** ([14 CFR 21.35](https://www.govinfo.gov/content/pkg/CFR-2010-title14-vol1/pdf/CFR-2010-title14-vol1-sec21-35.pdf)).

NASA Armstrong's airworthiness and flight safety process applies explicitly to sUAS and is the best model of scaling review effort ([NASA AFRC, NTRS 20180002148](https://ntrs.nasa.gov/api/citations/20180002148/downloads/20180002148.pdf)). It has four review levels, from a **Chief Engineer review alone for "low risk, simple, non-critical tests"** up to a fully independent Flight Readiness Review Board. Before each flight phase a Tech Brief must review **"data analysis results from previous flights … with particular emphasis on envelope expansions or any unexpected results"**, which links each flight report's open items to the next flight's go decision.

Residual risk sits on a probability × severity matrix:

- **Probability**: five levels, from Frequent to Improbable, each tied to the quality of controls.
- **Human-safety severity**: four classes, Catastrophic to Negligible.
- **Asset severity**: dollar thresholds, with an extra rule. **An unexpected departure from controlled flight counts as Catastrophic** unless it was pre-briefed.

The flight-test **Test Hazard Analysis** is a row per hazard: test or manoeuvre, hazard, causes, effect, minimising procedures aimed at breaking the cause-to-hazard link, corrective or emergency actions, and a risk level ([AFFTC SRB guide, snippet](https://flighttestsafety.setp.org/images/stories/best-practices/afftcsrb1.docx)). Organisations disagree on when to rate risk. FAA Order 4040.26C rates before mitigation to set the approval level, while Textron rates after ([FAA 4040.26C, snippet](https://www.faa.gov/documentLibrary/media/Order/4040.26C.pdf); [Textron EFTSW 2022](https://flighttestsafety.org/images/Textron_Aviation_Flight_Test_Safety_Risk_Management_EFTSW_Oct_2022_Mark_Purvis.pdf)). Rating both is cheap.

Incident reporting has the most rigorous evidential grammar. **ICAO Annex 13's Final Report runs Factual information → Analysis → Conclusions (findings and causes) → Safety recommendations, with the drafting rule "Do not introduce new facts in the findings or safety recommendations"** ([ICAO AIG workshop slides](https://www2023.icao.int/NACC/Documents/Meetings/2015/ACCINV/D1-P15.pdf); [SKYbrary](https://skybrary.aero/articles/investigation-final-report)). The ATSB grades findings into four classes ([ATSB terminology](https://www.atsb.gov.au/node/12656)):

- **Contributing factor**: existed and influenced the occurrence. The standard of proof sits between balance of probabilities and beyond reasonable doubt.
- **Other factor that increased risk**: existed, but its influence on this occurrence was not shown.
- **Other finding.**
- **Safety issue**: a factor carrying ongoing risk.

Findings sit in their own section, supported by a separate safety analysis ([ATSB About investigation reports](https://www.atsb.gov.au/node/180)). This vocabulary matches QUTAS's existing habit of separating "the log shows" from "consistent with" and "likely". It also gives a principled reason **not to name a single "root cause"**.

Student competitions confirm what evaluators reward. AUVSI SUAS scores "Requirements and Acceptance Criteria" separately. It requires quantified statistics per subsystem, such as waypoint miss error and the 90th-percentile drop distance, plus **flight-count and flight-hour tables** and proof-of-flight video ([SUAS 2024 rules](https://suas-competition.org/s/suas-202403-rules.pdf)). AIAA DBF scores a Testing Plan and Performance Results, and requires teams to **"compare test results to predictions and explain any differences and improvements made"** ([AIAA DBF rules](https://aiaa.org/wp-content/uploads/2025/05/Rules_2025.pdf)).

## Believer's documents have the culture but not the links

A review of the repo shows where the skills need to intervene. `SRD-BELIEVER-DOLLY-001` (Rev 0.18, Draft) already follows several practices the standards recommend:

- its Scope states exclusions;
- it has a Purpose and ConOps section;
- Reference Documents are listed;
- **reference data is quarantined as "Reference Only"**, matching ECSS's rule that informative clauses contain no requirements;
- requirements are grouped by type (Functional, Physical/Structural, Environmental, Interface, Maintainability/Operations);
- IDs leave gaps (01–03, 10–14, 20, 30–31, 40–41) so new requirements fit in without renumbering;
- a "Requirements Not Yet Written" section is an unusually honest completeness check;
- Open Items and a detailed revision history are kept.

The gaps match the standards' checklists closely:

- **Requirement tables have only ID and text.** There is no rationale, parent, verification method or success criterion, so nothing records how REQ-DOL-01 would be shown to pass.
- **Several statements fail the wording rules:**
  - REQ-DOL-01 compounds four negatives ("without inducing porpoising, yaw wander, a tendency to nose over, or tipping sideways") behind the unquantified "stable".
  - REQ-DOL-02 relies on "cleanly".
  - REQ-DOL-12 asks for "dynamic loading from an uneven grass surface" with no factor.
  - REQ-DOL-20 relies on "reliably".
  - REQ-DOL-30 says "not necessarily a mandatory replacement", which is intent, not a verifiable requirement.
- **Open items carry no owner or due date**, so they are TBDs, not NASA-style TBRs.

On the test side, the ten dated reports share a strong habit set. All have a metadata table, a Summary, findings and an Outstanding list. Most add Test Setup and Actions Taken, and the more recent ones carry explicit **"What This Does and Does Not Show" / "Limitations"** sections. The flight and ground-run reports cite a ULog file and a time window for their claims. The 2026-12-13 dolly report even reconciles local time with the aircraft's UTC clock. **But no test report cites a REQ ID.** So the 2026-12-13 run, which directly exercised REQ-DOL-01, -02 and -14, produced no verdict against them. The SRD instead absorbed its results as narrative in Open Items. The same report contains a crash with substantial damage, written within a test-report structure rather than with ICAO/ATSB-style factual, analysis and findings separation. The maiden-flight plan (`docs/engineering/test-plans/2026-10-11-maiden-flight-test-plan.md`) shows that a plan/report pair already exists. But its one stated success criterion is qualitative (Phase A: control response "matched expectations with no surprises"), and its wind limits and abort criteria were deliberately left to be set on the day. So the report has no quantitative criteria or termination limits to close against.

Regulatory context explains why internal practice, not a regulator, has to supply this discipline. According to a search summary of a CASA page that refused direct fetch, flying under 7 kg for education or research at a recognised institution counts as "flying for fun", with no RePL, ReOC or registration ([CASA drones in education](https://www.casa.gov.au/drones/drone-rules/drones-education)). The MAAA heavy-model permit applies above **7 kg** ([MAAA MOP015](https://mail.maaa.asn.au/images/2024/2024-UPDATED-MOPS/_MOP015-Heavy-Model-Aircraft-Inspection-and-Operation-Procedure_3_1.pdf)). With the Believer SRD quoting a 5.5 kg MTOW, **mass growth past 7 kg is a regulatory cliff edge**. It deserves a hard, inspection-verified system requirement whose rationale cites both thresholds.

## Design inputs for the two skills

Each table below gives the basis for its rows. **P** = primary source read. **S** = secondary or snippet. **I** = inference or synthesis for QUTAS, not a published rule.

### SRD outline (requirements skill)

This outline keeps the existing QUTAS section order and adds the missing pieces, so current SRDs can be upgraded without renumbering.

| § | Heading | Content | Basis |
|---|---|---|---|
| – | Document control table | Document ID, Revision, Date, Status (Draft / In review / Baselined / Superseded), Author, Reviewer/approver, Parent document (e.g. Believer system SRD), Baseline git tag | P (DI-IPSC ¶4; ECSS admin info); I (git tag) |
| 1 | Scope | Item covered, explicit exclusions, place in the specification tree (parent and sibling SRDs, ICD) | P (ECSS <3>; SSS 1.1–1.3) |
| 2 | Purpose and ConOps | User need, concept, **life profile with situation IDs** (e.g. LP-STO storage, LP-TRN transport, LP-ASY field assembly, LP-GND ground roll/launch, LP-CLB, LP-CRZ, LP-LND, LP-MNT), states and modes if relevant | P (ECSS <3>–<5>; SSS 3.1; 29148 9.5.10) |
| 3 | Applicable and Reference Documents | Split *applicable* (binding) from *reference* (informative); give the revision or commit of each | P (ECSS 7.2.4; NASA IRD) |
| 3a… | Reference Data (Reference Only) | Keep the existing pattern: tables of airframe data and parameters, explicitly non-binding | P (ECSS 7.2.7) |
| 3x | Environment and Constraints | Environments per life-profile situation with IDs (temperature, wind, surface, transport); imposed constraints CON-nn (budget, CASA/MAAA 7 kg, club field rules) | P (ECSS <6>; NASA 4.2); I (IDs) |
| 3y | Assumptions | ASM-nn, each with source, and whether it has been confirmed before baseline | P (NASA C.3; 29148 9.5.19; FAA REMH TOC) |
| 4 | Requirements | Grouped by type: Functional, Performance, Interface, Environmental, Physical/Structural, Safety, Maintainability/Operations, Regulatory. **Empty groups say "None"**. Each requirement uses the record format below | P (SSS "none" rule; ECSS 7.2.3) |
| 5 | Requirements Not Yet Written | Keep: known gaps with blocking open items | I (existing QUTAS practice; matches NASA C.4 completeness) |
| 6 | Open Items and TBR Register | Table: TBR-ID, affected REQ, best estimate, closure action, owner, due date or milestone, status | P (NASA App. C) |
| 7 | Verification Cross-Reference | Either a pointer to the generated VCRM, or method and success criterion per REQ; results live in test reports, not here | P (NASA App. D keeps matrix outside SRD); I |
| 8 | Glossary and Acronyms | Defined terms used in requirements | P (SSS §6; INCOSE R4, S) |
| 9 | Revision History | Rev, Date, Description, **affected REQ IDs** | P (MIL-HDBK-831A 5.7); I |

### Per-requirement record fields

Recommended Markdown form: one `#### REQ-XXX-nn – short title` block per requirement, so a script can parse it. The block holds the statement on its own line, a one-row attribute table, and a rationale paragraph. The current two-column table cannot hold rationale and criteria legibly.

| Field | Required? | Allowed values / format | Basis |
|---|---|---|---|
| ID | Required | `REQ-<SUB>-nn`; never reused or renumbered; retired IDs stay with status Deleted. **Not adopted by QUTAS:** deleting a requirement renumbers the rest of its group (`AI-context/requirements-format.md`) | P (SSS §3; ECSS 8.2.6; NASA C.4) |
| Statement | Required | One "shall", EARS pattern, value + units + tolerance or limit direction + conditions | P (EARS; NASA C.2; ECSS 8.2.10) |
| Type | Required | Functional / Performance / Interface / Environmental / Physical / Safety / Operational / Regulatory / Design constraint | P (ECSS §6; INCOSE R29, S) |
| Rationale | Required | Why; source or derivation; assumptions (ASM-nn); ConOps link; why any prescribed design. Never contains "shall" | P (NASA 4.2; FAA REMH TOC) |
| Parent / Source | Required | Parent REQ ID, stakeholder need, regulation, hazard ID, or `Derived: <design decision>` | P (NASA 6.2); S (ARP4754A derived) |
| Verification method | Required | I / A / D / T (primary), optional secondary | P (NASA 5.3; SSS §4) |
| Success criterion | Required | Pass/fail condition written now; if none can be written, the requirement is not verifiable yet | P (NASA App. C, App. D) |
| Status | Required | Draft / Baselined / Deleted (verification status lives in VCRM). **Not adopted by QUTAS:** status is per document, and verification status is the SRD's Verification Status table | I (from NASA matrix separation) |
| Owner | Optional (default: SRD author) | Name or subteam | P (NASA Table 4.2-2; ECSS 8.2.2) |
| Verification level | Optional | Component / Subsystem / Aircraft | P (NASA Table 4.2-2) |
| Life-profile tag | Optional | LP-xx IDs from §2 | P (ECSS <5>) |
| Safety-critical flag | Optional | Y if failure could injure or cause loss of aircraft; forces method T | P (ECSS 10-02 safety-critical by test; SSS 3.18) |

### Requirement-writing checklist

| # | Check | Basis |
|---|---|---|
| 1 | Exactly one "shall"; one subject (a named system element, not "it" or "the system" if ambiguous), one active verb, one object | P (NASA C.4; ECSS 8.2.7); S (INCOSE R2, R18) |
| 2 | Fits an EARS pattern; conditions (state, mode, environment, mass) stated in a While/When/If/Where clause | P (EARS); S (INCOSE R27) |
| 3 | Every number has units and a tolerance or limit direction ("at least", "or less", "± x") | P (ECSS 8.2.10; NASA C.2) |
| 4 | Ambiguous quantities carry their measurement method or conditions (mass with or without battery; airspeed IAS or EAS; endurance at what speed, mass and reserve) | P (ECSS 8.2.1) |
| 5 | No word from the flag list below, or the flagged word is justified | P (NASA C.4; ECSS 8.3.3); P (Femmer) |
| 6 | States *what*, not *how*; any imposed design is typed "Design constraint" with rationale | P (NASA C.2; ECSS 8.3.1); S (INCOSE R31) |
| 7 | Not an operator action or task ("the pilot shall…" goes to the ops manual or checklist) | P (NASA C.2/C.4) |
| 8 | Positive wording; "shall not" only for genuine prohibitions | P (NASA C.3); S (R16, sources conflict) |
| 9 | No purpose clause ("in order to", "so that"); purpose goes in the rationale | S (INCOSE R20); P (FAA REMH TOC) |
| 10 | Reads correctly without its section heading; defined terms used consistently | S (INCOSE R25, R36) |
| 11 | Rationale present and answers "why?" and "what is the worst outcome if it were omitted?" | P (NASA C.4, 4.2) |
| 12 | Parent or "Derived" source present; derived safety-relevant requirements reviewed against the hazard list | P (NASA 6.2); S (ARP4754A) |
| 13 | Method chosen and success criterion written; "Test" is chosen for safety-critical items | P (NASA App. C; ECSS 10-02) |
| 14 | Unknown values written as a best estimate with `[TBR-nn]` and a register entry (owner, action, due), never a bare TBD | P (NASA App. C) |
| 15 | Tolerance sanity: would doubling it matter? If not, loosen it | P (NASA C.4) |
| 16 | Set-level: no duplicates or conflicts; every life-profile situation (storage, transport, field assembly, launch, flight, landing, maintenance) considered; empty groups say "None" | P (NASA C.4; SSS); S (INCOSE C10–C15) |
| 17 | Characteristics of external systems (PX4, the airframe, the club field) written as assumptions or "When <other> does X, the <item> shall…" | P (DI-IPSC-81431A §3.3) |
| 18 | Mass-affecting requirements checked against the 7 kg regulatory threshold | P (MAAA MOP015); S (CASA summary) |

### Flag-word list for the requirements linter

Flag these, ask for a rewrite, and allow an override with justification. Automated detection is only about 59% precise ([Femmer et al.](https://arxiv.org/pdf/1611.08847)).

| Category | Words and phrases | Replace with | Basis |
|---|---|---|---|
| Vague or subjective adjectives | adequate, sufficient, enough, suitable, satisfactory, appropriate, relevant, necessary, typical, user-friendly, easy, flexible, robust, safe, stable, clean(ly), reliable/reliably, fast, quick, rapid, small, large, great, light/lightweight, strong, significant, minimal, efficient, cost-effective, high-quality, state of the art, best possible | A number with units and tolerance under stated conditions | P (NASA C.4; ECSS 8.3.3); S (INCOSE R7); I ("stable", "cleanly", "reliably" added from REQ-DOL review) |
| Optimisation verbs | minimise, maximise, optimise, (and other "-ise/-ize" verbs) | A threshold ("≤ x") | P (NASA; ECSS) |
| Escape clauses | where possible, if practicable, as far as possible, as appropriate, as applicable, as required, if necessary | Delete, or state the exact condition | P (NASA; ECSS); S (R8) |
| Open-ended | etc., and so on, including but not limited to, such as | Enumerate, or point to a table or ICD row | P (ECSS; NASA); S (R9, R22–R23) |
| Connectors and symbols | and/or, "/" between alternatives, "and"/"or" joining two requirements, unless, but | Split into separate requirements | P (ECSS; NASA); S (R17, R19) |
| Absolutes | always, never, all, any, 100 %, every | "each"; finite trials or bounds | S (R26, R32) |
| Pronouns | it, they, this, that, which (unclear referent) | Repeat the noun | P (NASA C.4); S (R24) |
| Superfluous infinitives | be able to, be capable of, be designed to | "shall <verb>" | S (R10) |
| Purpose phrases | in order to, so that | Move to rationale | S (R20) |
| Temporal vagueness | immediately, promptly, quickly, eventually, in a timely manner | "within x s of <event>" | S (R35) |
| Comparatives and superlatives | better, faster, more accurate, improved, highest, best | Value relative to a stated reference | P (Femmer) |
| Non-binding verbs used as requirements | should, will, may, must, can | "shall" (requirement); "should" only in a Goals table; "will" for facts | P (NASA C.1; ECSS 8.3.2) |
| Goal language | goal, aim, target, ideally, desirable | Goals table (GOAL-nn) or a firm "shall" | P (ECSS lists "goal") |

### Verification method selection

| Method | Definition (NASA) | Typical Believer use (illustrative) | Basis |
|---|---|---|---|
| Inspection (I) | Visual examination of the product, drawings or records | Connector types, labels, CG mark present, dimensions, mass on scales, parameter file contents | P (NASA 5.3); I |
| Analysis (A) | Models, calculations, simulation; includes similarity to a proven item | Structural margins, CG envelope, stall speed prediction, dolly tipping (existing `launch-dolly-stability` analysis), link budget | P (NASA 5.3; ECSS 10-02); I |
| Demonstration (D) | Operating the product to show capability, without detailed data gathering | Single-person carry and stow, RTL engages on switch, assembly time | P (NASA 5.3); I |
| Test (T) | Detailed data at discrete points under controlled conditions; most resource-intensive | Thrust stand, battery endurance, static wing load, dolly release speed from ULog, ESC temperature rise | P (NASA 5.3); I |

Rule set for the skill: choose the cheapest method that gives objective evidence. **Safety-critical requirements default to T**, and analysis alone on such items needs a written risk note (P, ECSS 10-02). Analysis may precede test, recorded as primary plus secondary method.

### Test-report outline with variants (test-report skill)

The core keeps every existing QUTAS section and adds what the standards consistently require. Columns show what each variant adds or changes.

| Section | Core content (all reports) | Bench / characterisation adds | Flight test adds | Incident / crash adds | Basis |
|---|---|---|---|---|---|
| Metadata table | Existing Date, Location, Attendees, Purpose, Status, **plus** Report ID and revision, test plan or card reference and revision, **REQ IDs under test**, overall verdict, author, reviewer | Item hardware type (dev / prototype / flight-standard), retest flag (initial / partial / full) | Pilot in command, observers and roles, takeoff mass and CG as weighed, wind and temperature (measured or estimated, say which) | Occurrence class (e.g. damage only / loss of aircraft / injury), whether a termination criterion was reached | P (DI-NDTI 10.2.1; GEVS form; NASA 5.3) |
| Summary | Objective, headline result, verdicts per requirement, key deviations and anomalies, open actions; state if the overall objective was met | – | Build-up step reached | One-paragraph sequence and damage; stated before any analysis | P (DI-NDTI 10.2.4); S (412TW five-para summary) |
| Requirements and acceptance criteria | Table: REQ ID, criterion with tolerance (copied from SRD or plan **before** the test), method | Uncertainty target (accuracy ≤ 1/3 tolerance) | Planned test points: ID, target, tolerance, termination criteria | – (may be absent if unplanned) | P (ECSS TSPE <4>/<9>, 4.4.3); P (SUAS) |
| Test article and configuration (as-run) | Item IDs and serials, **git commit, PX4 firmware, parameter file and hash**, prop/motor/ESC/battery IDs, known defects, **differences from flight configuration or plan** | Fixture and mounting | Mass, CG, flight modes enabled, geofence/failsafe settings | Configuration at the time of the occurrence, any deferred defects (e.g. the unrepaired bearing) | P (NASA 5.3; ECSS TPRO <5>; DI-NDTI) |
| Setup and instrumentation | Diagram or photo; instrument table: item, model/S-N, range, resolution or accuracy, **calibration status or date (or "uncalibrated – checked against X")**, sample rate; log file table | Load-cell calibration, PSU, ambient density | Airspeed sensor calibration state, GPS, logging rate, video sources | Same, plus witness and video sources | P (MIL-HDBK-831A 5.6.10; DI-NDTI 10.2.6.1; ECSS 4.4.3) |
| Procedure and as-run log | Plan or card reference; timestamped log; **Deviations from plan with justification, or "None"** | Step results against expected values | Sortie timeline by flight phase (ULog t windows) | – (moves to Factual information) | P (ECSS TPRO <13>; GEVS "state if none"; MIL-STD-810H) |
| Results and analysis | Organised **by objective or requirement**; exact measured values; plots with tolerance bands; "log shows" vs "inferred" wording; data that contradicts the conclusion addressed | Uncertainty applied to each verdict; repeat counts and statistics (mean, spread) | Planned-vs-achieved test-point table (in tolerance Y/N, ULog window); counts and statistics (e.g. stall IAS from three breaks) | **Factual information** (timeline table: ULog t, UTC/local, source, event; aircraft state; weather; damage), then a separate **Analysis** | P (MIL-HDBK-831A; ECSS 4.4.2; ICAO Annex 13 via slides, S); S (412TW) |
| Comparison with prediction | Measured vs predicted (model, earlier test) and an explanation of the difference | Model update | Performance model update | Comparison with earlier flights | P (AIAA DBF) |
| Anomalies | Table: AN-ID, description, triage (product / setup / procedure / conduct), impact, disposition (use as-is / rework / repair / scrap / retest / investigate), status | Retest scope | Whether a termination criterion was hit | – (replaced by Findings) | P (NASA discrepancy; ECSS-Q-ST-10-09; IEEE 829, S) |
| Findings | Numbered F-n, each citing data | – | Additional Findings: things seen outside the objectives | **Graded findings**: Contributing factor / Other factor that increased risk / Other finding / Safety issue; **no new facts introduced** | P (ATSB); S (ICAO, 412TW) |
| Conclusions and limitations | Per-objective conclusion; keep the existing "What this does and does not show"; objective and subjective kept distinct | – | Objective met / partially met / not met | Probable sequence; unresolved questions stated as such | P (DI-NDTI 10.2.6.5); I |
| Requirement verdicts and VCRM update | Table: REQ ID, measured result, verdict (Pass / Pass with deviation / Fail / Not tested / Inconclusive), evidence (log, window, plot), anomaly or waiver reference; list of VCRM rows updated | – | – | Requirements implicated, e.g. a failsafe that did or did not trigger | P (ECSS TRPT <6>, VCD); I (verdict vocabulary) |
| Actions taken | Already done, with date or commit | – | – | **Safety actions taken** (grounding, part replaced) | P (ATSB safety actions) |
| Outstanding / recommendations | R-n, imperative, owner, due or milestone, **traced to F-n**; becomes the input checklist for the next test plan or brief | Further characterisation points | Clearance for next build-up step or not | Return-to-flight conditions | S (412TW placement); P (NASA AFRC Tech Brief) |
| Sign-off | Author and second-person reviewer; "Performed per <plan rev> except as noted under Deviations" | – | Pilot concurrence with the debrief | Reviewer independent of the pilot where possible | P (DI-NDTI 10.2.7; MIL-HDBK-831A 4.1.4) |
| Data appendix | Log files with repo paths, photos, video, the redlined card | Raw data tables | ULog list (existing practice) | Damage photos, witness statements | P (NASA as-run; GEVS logs retained) |

For a flight test **plan** (the companion document), the minimum is:

- objectives tied to REQ IDs;
- build-up order;
- test cards with initial conditions and tolerances;
- **termination criteria** per point (e.g. RC link loss > N s, battery below X V, an unexpected mode change);
- a THA table with these columns: ID, phase, hazard, causes, effect, minimising procedures, emergency actions, severity, probability, risk before and after mitigation, approver;
- a review level chosen by risk: Chief Engineer sign-off for routine work, a small panel for a first flight or envelope expansion.

Basis: P (NASA AFRC); S (AFFTC SRB, FAA 4040.26C).

### Verification matrix (VCRM) columns

Generate the matrix by script from SRD requirement blocks and test-report verdict tables. Do not hand-edit it. This follows the docs-as-code pattern in which StrictDoc, Doorstop, OpenFastTrace and sphinx-needs all derive trace matrices from IDs in plain text under Git ([StrictDoc traceability matrix](https://strictdoc.readthedocs.io/en/latest/traceability_matrix.html); [RTEMS tooling evaluation](https://docs.rtems.org/docs/6.2/eng/req/tooling.html)).

| Column | Content | Basis |
|---|---|---|
| REQ ID | Unique ID | P (NASA App. D; ECSS VCD 1) |
| Requirement (short) | Shall text or title | P (NASA; ECSS VCD 2) |
| Source document and revision | SRD ID and rev or commit | P (NASA "Document"; ECSS) |
| Parent | Trace up | P (ECSS VCD 3) |
| Method | I / A / D / T | P (NASA; ECSS VCD 5) |
| Level | Component / subsystem / aircraft | P (ECSS VCD 4; NASA) |
| Success criterion | From the SRD | P (NASA App. D) |
| Planned activity | Test plan or card ID, analysis ID | P (ECSS VCD 6) |
| Evidence | Report IDs with section, analysis IDs, anomaly or waiver IDs | P (ECSS VCD 7; GEVS report refs) |
| Compliance | Yes / No / Partial / Not yet verified | P (ECSS VCD 8) |
| Close-out | Open / Closed | P (ECSS VCD 9) |
| Reason / notes | Why closed or open; what remains | P (ECSS VCD 10) |
| Suspect flag | Set when the requirement text changed after the evidence was produced | I (from Doorstop fingerprinting, P via RTEMS) |

Two consistency checks the generator should run: **orphans**, meaning requirements with no planned activity and test reports that cite no REQ ID; and **"Test" requirements with no evidence**.

### Finding, conclusion and recommendation conventions

**Evidence language.** Four tiers:

1. **Fact**: "The log shows…", citing the topic and the t-window or measurement.
2. **Strong inference**: "This is consistent with…".
3. **Probable**: "It is likely that…".
4. **Possible**: "It is possible that…".

A *contributing factor* label requires tier 1 or 2 evidence that the factor existed **and** plausibly influenced the outcome. Otherwise use "other factor that increased risk" or list the question in Outstanding. Basis: P (ATSB proof standard); I (mapping to the existing QUTAS "log shows / inferred" split).

**The chain.** Each finding F-n is one observation with data. Each conclusion C-n states what it means for an objective or requirement. Each recommendation R-n is imperative, starts with a verb, has an owner and due point, and names the F-n it comes from. Recommendations sit under their finding and are collected in Outstanding. Basis: S (412TW); I (numbering).

**Discipline rules:**

- Address results that contradict a conclusion. Basis: S (412TW).
- Introduce no new facts in Findings or Recommendations. Basis: S (ICAO via slides).
- List multiple factors instead of a single "root cause". Basis: P (ATSB).
- Analyse while the configuration is intact. Basis: P (NASA 5.3).

**Severity for deficiencies and anomalies.** Use a three-level scheme sized for the team:

- **1 Safety of flight**: no flight until closed.
- **2 Mission-degrading**: fix before the next dependent test.
- **3 Improvement.**

Treat an unplanned departure from controlled flight as level 1 regardless of damage. Basis: I (structure); P (NASA AFRC on departure from controlled flight). The US Navy Part I/II/III scheme it resembles is unverified.

**Stop rule.** A level-1 anomaly or a requirement failure on a safety-critical item stops the test sequence until a disposition is recorded. Basis: P (NASA 5.3 discrepancy stop; 14 CFR 21.35).

**Verdict vocabulary.** Use Pass, Pass with deviation (criterion met but the plan was not followed exactly, with the deviation referenced), Fail, Not tested (listed explicitly, after the DO-160 EQF "X"), and Inconclusive (data insufficient). Basis: I, built on P (ECSS Yes/No/Partial plus close-out; DO-160 EQF via AC 21-16G).

### Keep versus tailor away for a team of QUTAS's size

NASA's own tailoring guidance licenses this cut. Small projects can describe plans "in just a few paragraphs or pages", fold reviews into a tabletop meeting "with a few stakeholders, with actions recorded in a simple document", and record tailoring decisions in a compliance matrix ([NASA SEH 3.11](https://www.nasa.gov/seh/3-11_tailoring_and_customization)).

| Keep (cheap, high value) | Tailor down | Drop |
|---|---|---|
| Unique IDs (**QUTAS tailoring:** renumbered on deletion rather than never reused) | ECSS 12-type taxonomy → about 8 type values in one column | DAL/IDAL assignment, FHA/PSSA formalism |
| Per-requirement rationale, parent, method and success criterion | TSPE + TPRO → one test card (ECSS permits this for simple tests) | Separate Requirement Justification File; separate validation matrix |
| Tolerance on every number; measurement conditions | TRR/PTR/TRB boards → 5-minute pre-test checklist (config recorded, instruments checked, criteria and abort limits agreed) and a post-test debrief section | Formal CCB → reviewer approval in a pull request; git history as change log |
| TBR with owner and due date; open-items register | NCR/NRB → anomaly table in the report plus a repo-level anomaly log | Contract, CDRL, CLIN, CAGE, distribution and security markings |
| Assumptions and constraints as numbered items | Formal uncertainty budgets (EA-4/02) → stated accuracy and the 1/3-of-tolerance rule | Government or customer countersignature; 30-day report deadlines |
| "None" stated for empty sections and for no deviations | NASA AFRC four review levels → two: Chief Engineer sign-off for routine work, small panel for first flight or envelope expansion | Page-level revision marking (git covers it) |
| Configuration snapshot (commit, firmware, params, serials, mass and CG) in every report | Multiple matrices (validation, verification, environmental) → one generated VCRM | DOORS-style link modules (Markdown IDs and a script suffice) |
| Instrument table with calibration status | THA risk matrices → L/M/H with QUTAS-specific asset thresholds | |
| Per-requirement verdict table and VCRM update | Executive summary → existing Summary section | |
| ATSB/ICAO fact–analysis–finding separation for crashes | | |
| Second-person review before Final status | | |
| Cumulative flight log (sorties, hours, autonomous time, incidents) | | |
| Separate interface document once two subteams share a boundary | | |

### Items to verify before hard-coding into the skills

Several conventions that are tempting to encode rest only on background knowledge or snippets:

- the exact INCOSE v4 R1–R42 definitions and the R16 "shall not" position;
- the ISO 29148 §5.2.8 attribute list;
- USAF recommendation and rating conventions, and the Executive Summary paragraph names;
- USN Part I/II/III definitions and Cooper-Harper level boundaries;
- the ATSB report section layout;
- CASA standard operating conditions and whether a student club's research counts as an institution's education or research;
- ATSB/MAAA incident-reporting obligations for this category;
- whether ECSS-E-ST-10-02C Rev.1 or ECSS-E-ST-10-03C Rev.1 changed the DRD contents cited here.

The skills should present these as team conventions, not as standards, until they are checked.

## Conclusion

Aerospace documentation does not get its rigour from long templates. It gets it from **traceable identifiers, pre-committed criteria and disciplined evidential language**, and all three cost almost nothing in a Git-hosted Markdown repo. QUTAS already has the hardest of the three, evidential language: its habit of citing log windows and separating observation from inference is closer to ATSB practice than most student teams manage. What it lacks is the IDs threaded through both document sets. So the highest-leverage design decision for both skills is the same: **make the REQ ID the join key**. The requirements skill must not let a requirement through without a method and a success criterion. The test-report skill must not let a report reach Final without a verdict table that names those IDs. A small script then turns the two into a verification matrix and an orphan list.

The second insight is about sequencing, not format. NASA's Tech Brief rule, the ECSS TSPE and the DBF "compare to prediction" rubric all say the same thing: **criteria and predictions must exist before the test, and the unexpected results of one test must gate the next.** The 2026-12-13 dolly run shows the cost of skipping this. It became an unplanned flight and a crash, and its results entered the SRD as narrative open items rather than as verdicts against REQ-DOL-01, -02 and -14. A test-report skill that also writes the next plan's entry checklist from the previous report's Outstanding list will deliver more safety value than any additional template section.
