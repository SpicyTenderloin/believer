# Evidence, Findings and Outstanding Items

Sources: ATSB investigation terminology and standard of proof, ICAO Annex 13 final report structure (from secondary summaries), USAF 412th Test Wing report guidance (from snippets), NASA SE Handbook (Section 5.3). Detail and confidence levels: `../../system-requirements/references/aerospace-practice-research.md`.

## Evidence tiers

Every finding carries one of these, and the wording shows which.

| Tier | Wording | Use when |
|---|---|---|
| Fact | "The log shows ...", "measured ...", "the video shows ..." | Read directly from a log, instrument, photo or video. Cite file, topic or parameter, and `t` window |
| Strong inference | "This is consistent with ...", "the log fits ..." | The data matches the explanation and nothing found contradicts it |
| Probable | "It is likely that ...", "probably ..." | The explanation is the best of the candidates, but alternatives are not ruled out |
| Possible | "It is possible that ...", "may have ..." | Plausible, with little direct support. Usually becomes an Outstanding investigation item |
| Account | "The pilot reported ...", "club members observed ..." | What a person said. Kept separate from the data, and compared with it where the data exists |

A cause is stated as fact only when the evidence rules out the alternatives. When a log contradicts an account, give both and what the log shows, without judgement.

Believer examples:

- Fact: "The log shows roll stayed within 5° of level on all three runs."
- Strong inference: "The log is consistent with repeated stalls during hard pull-ups, as the pilot suspected, but does not prove them."
- Probable: "Up elevator applied just before release probably triggered the early departure."
- Possible: "The log shows a sharp jolt at the bottom of the drop, possibly a brief touch on the ground."

## Findings

- One observation per finding, with its numbers and units, and its evidence.
- Organise by test objective or requirement first, then "other observations".
- State sample size and logging rate when they limit the result (three stall breaks are not a stall speed distribution).
- Give sign conventions for angles and stick inputs once, near the top.
- Results that cut against the conclusion are addressed, not left out.
- Compare with the prediction and say why they differ.

## Contributing factors (incidents)

Used in the *Contributing Factors* table of an incident (`test-report-format.md`, Incidents).

| Grade | Meaning |
|---|---|
| Contributing factor | Evidence shows it existed (Fact or Strong inference) and that it plausibly influenced the outcome |
| Other factor that increased risk | It existed and made an occurrence more likely or worse, but did not demonstrably contribute this time |
| Other finding | Worth recording (it clarifies the event or rules something out) but neither of the above |

```markdown
| Factor | Grade | Evidence |
|---|---|---|
| Release below the target airspeed | Contributing factor | Fact: 8.9 m/s ground speed at release (`22_27_13.ulg`, t = 10.4 s) |
| Right motor bearing not repaired | Other factor that increased risk | Fact: known defect at the time of the test |
```

- Every factor is supported in the Analysis above it. No new facts appear in this table.
- List as many factors as the evidence supports. A single root cause is named only when the evidence rules out the others.
- An unplanned departure from controlled flight is treated as safety-of-flight, whatever the damage.

## Outstanding items

- Start with a verb, say what done looks like, and name the finding it comes from: "Measure thrust from each motor at full throttle, to confirm or rule out unequal thrust (Loss of Control)."
- Name an owner or a build-checklist task ID where one exists.
- Flights split the list:
  - **Required before the next flight**: unexplained loss of control, damage not yet assessed, a failed or untested safety-critical requirement, any termination criterion that was reached.
  - **Investigation, not blocking**: everything else.
- These items become the entry conditions of the next test plan.

## Verdicts

| Verdict | Use when |
|---|---|
| Pass | The pass criterion was met, by the planned method |
| Pass with deviation | The criterion was met, but not exactly as planned. Say what differed in Departures From the Plan |
| Fail | The criterion was not met |
| Inconclusive | Exercised, but the data cannot decide it, or no criterion was set before the test and the requirement text is not a yes/no condition |
| Not tested | Planned for the session but not reached. Listed so the gap is visible |
