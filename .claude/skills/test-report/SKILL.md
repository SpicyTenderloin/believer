---
name: test-report
description: Write or revise Believer test reports under docs/engineering/test-reports/ - flights, ground runs, launch dolly runs, thrust-stand and battery characterisation, bench and failure tests, inspections, reviews, and crashes or other incidents - from PX4 ULog logs, videos, debrief notes and measurements, using aerospace test-reporting practice tailored to the QUTAS team. Use this whenever the user asks to write up, report, document or record a test, flight, session or crash, to turn log analysis into a report, or to give verdicts against requirements, even if they never say "test report".
---

# Test Report (Believer)

A test report is evidence. It says exactly what was tested, in what configuration, against which pass criteria set beforehand, what was measured, and what that means for each requirement, keeping what someone reported, what the data shows and what is inferred visibly apart. The house format already does most of this. This skill adds the link to requirements, the configuration and instrument record, and a disciplined structure for incidents.

## Read first

1. `AI-context/test-report-format.md` - the house template, section rules, Requirement Verdicts table and incident structure. It is authoritative: if this skill and that file disagree, follow the file.
2. `AI-context/style-guide.md` - house writing rules (no em-dashes, `TBD` for unknowns).
3. The record around the test:
   - the test plan in `docs/engineering/test-plans/`, if one exists;
   - the SRDs whose requirements the test exercises: their Verification column holds the pass criteria;
   - the previous report on the same subject, and its Outstanding list (did this test close any of it?);
   - the procedure in `docs/operations/manual.md`, the parameter backup and `parameter-change-log.md`;
   - `AI-context/open-items.md` and `AI-context/project-notes.md`.
4. The evidence: logs, video, photos, measurements, debrief notes. Notes and drafts are sources only; they are not added to the repo.

## Establish before writing

Settle these with the user before drafting, in one batch of questions. Anything still unknown is written `TBD`:

- **Objectives** and the **requirement IDs** exercised, with each pass criterion as it stood before the test. If none was set, judge against the requirement text only where it is a yes/no condition ("shall not contact the airframe"); otherwise the verdict is Inconclusive and Outstanding recommends a pass criterion for the SRD (the `system-requirements` skill writes it). Never write a criterion after the event to fit the result.
- **Configuration**: weighed mass and CG, firmware, parameter file, motors, propellers, ESCs, battery, known defects, and anything different from the plan or the flight configuration.
- **Instruments** for any measurement: what, range or resolution, calibration status.
- **Conduct**: attendees and roles, local time, weather (measured or estimated - say which), video.
- **Variant**: bench or characterisation, ground or flight test, or incident. A session can be more than one (a ground test that became a flight that ended in a crash uses all of the flight and incident parts). See `references/variants.md`.

## Write

Follow the house section order. On top of the format file's rules:

- **Summary** stands alone: what was tested, the headline results with numbers, the verdicts, and what must happen next.
- **Findings** are organised by objective or requirement, then other observations. With a plan, the first subsection is *Departures From the Plan* ("None" if none). Every claim cites its evidence: log file, topic or parameter in backticks, and the `t` window.
- **Evidence language** follows `references/evidence-and-findings.md`: "the log shows" for facts, then "consistent with", "likely" and "possible" for decreasing confidence. Pilot and witness accounts are labelled as such, and a log that contradicts an account is stated alongside it.
- **Prediction vs result**: compare with the powertrain model, an analysis, or an earlier test, and explain any difference.
- **Incidents** use the *Sequence of Events*, analysis, *Contributing Factors* structure. No new facts in Contributing Factors; several factors rather than a single root cause unless the evidence rules the others out.
- **Conclusions and Limitations** say what was and was not shown, then the *Requirement Verdicts* table.
- **Outstanding**: each item is an imperative with the finding it comes from. For flights, split into "Required before the next flight" and "Investigation, not blocking". Anything that leaves an unexplained loss of control, unassessed damage or a failed safety-critical requirement goes in "Required before the next flight".

## After writing

In the same commit (commit and push are standing authorities in this repo), update everything the format file's *After Writing* list names that the report affects. In particular:

- each SRD with a verdict: its Verification Status row (status and link to the report section), revision and Revision History;
- `AI-context/open-items.md` and `docs/engineering/build-checklist.md` for new, changed or closed items;
- `AI-context/CHANGELOG.md`, always.

If the test plan for the next session is being written, carry this report's "Required before the next flight" items into it as entry conditions.

Earlier reports keep the headings they were written with: do not reformat them. Adding a verdict table or a correction to an old report is fine when the user asks.

## Do not

- State a cause as fact unless the evidence rules out the alternatives.
- Smooth over a result that contradicts the conclusion: address it.
- Assign blame. Record conduct lessons plainly.
- Fill gaps with plausible values: weather, mass, attendees and instrument details are `TBD` until someone supplies them.
- Use em-dashes. Use " - ".

## References

- `references/evidence-and-findings.md` - evidence tiers, how to word findings and Outstanding items, the contributing-factor grades, and examples from Believer reports.
- `references/variants.md` - what bench and characterisation tests, ground and flight tests, and incident reports each add, with checklists.
- `../system-requirements/references/aerospace-practice-research.md` - the research behind both skills (MIL-HDBK-831A, ECSS test and verification documents, NASA, USAF test reporting, ICAO and ATSB), with sources and confidence levels.
