# Requirements Format - Believer Project

How to write a system requirements document (SRD) under `docs/engineering/requirements/`. Read this with [`style-guide.md`](style-guide.md), which still applies. The test-report side of the same scheme is in [`test-report-format.md`](test-report-format.md): requirement IDs are the link between the two.

## Files and IDs

- One SRD per subsystem: `docs/engineering/requirements/<subsystem>-requirements.md`.
- Document ID `SRD-BELIEVER-<SUB>-001`. Requirement IDs `REQ-<SUB>-nn`, using the same `<SUB>` code (`DOL`, `AF`, `PDB`, `CAM` ...).
- Number requirements in blocks of ten per group (4.1 uses 01-09, 4.2 uses 10-19 ...), leaving gaps so new requirements fit without renumbering.
- When a requirement is deleted, its row is removed and the requirements after it in the same group move up one number, so a group has no gaps. Other groups keep their numbers. In the same commit, every reference to a moved ID is updated across the repo: the SRD itself, other SRDs, test reports, test plans, `docs/engineering/build-checklist.md` and `AI-context/`. The Revision History row lists the deleted ID, the reason, and each old-to-new mapping (for example `REQ-AF-53 -> REQ-AF-52`). Earlier Revision History rows and `AI-context/CHANGELOG.md` entries keep the numbers they were written with.
- Images go in `docs/assets/<subject>/`, per [`directives.md`](directives.md).

## Template

```markdown
# <Subsystem> - System Requirements

| | |
|---|---|
| **Document** | SRD-BELIEVER-<SUB>-001 |
| **Revision** | 0.1 |
| **Date** | YYYY-MM-DD |
| **Status** | Draft |

## 1. Scope

## 2. Purpose and Concept of Operations

## 3. Reference Documents

## 3a. <Reference data title> (Reference Only)

## 4. Requirements

### 4.1 <Group>

| ID | Requirement | Rationale | Verification |
|---|---|---|---|

## 5. Verification Status

## 6. Requirements Not Yet Written

## 7. Open Items

## 8. Revision History

| Rev | Date | Description |
|---|---|---|
```

## Sections

| Section | Required | Content |
|---|---|---|
| Header table | Yes | Document, Revision, Date, Status. Status is Draft, Baselined or Superseded. Revisions are 0.x while Draft; 1.0 is the first baseline |
| 1. Scope | Yes | What the item is, what is excluded, and where it sits among the other SRDs and the ICD |
| 2. Purpose and Concept of Operations | Yes | The need, how the item is used, and the phases it must survive (storage, transport, field assembly, ground roll or launch, flight, landing, maintenance) as relevant. Operator actions belong here or in `docs/operations/manual.md`, not in requirements |
| 3. Reference Documents | Yes | Repo paths of the documents the SRD depends on |
| 3a, 3b ... (Reference Only) | When needed | Data, measurements, trade studies and decided concepts the requirements draw on. Nothing in these sections is a requirement and none contains "shall". Keep them short: a table of the figures the requirements use, a line or two on what follows from them, and the sources. A longer study goes in `docs/engineering/analysis/` and is linked |
| 4. Requirements | Yes | Grouped by type, one table per group. Usual order: Functional, Performance, Physical and Structural, Electrical, Environmental, Interface, Safety, Maintainability and Operations, Regulatory. Use the groups the item needs. A group kept for completeness with nothing in it says "None." |
| 5. Verification Status | Yes, once any requirement has been verified | One row per requirement: how far it has been shown to be met, and the evidence. See below |
| 6. Requirements Not Yet Written | When needed | Requirements known to be needed but not yet specifiable, with what blocks them |
| 7. Open Items | Yes | Every `TBD` in the document, each with what will close it. Mirrored in `AI-context/open-items.md` |
| 8. Revision History | Yes | Rev, Date, Description. The description names the requirement IDs changed |

SRDs written before this format keep their section numbers until they are revised to it. When one is revised to this format, convert the whole document in that revision and fix its section cross-references.

## Requirement Tables

| Column | Content |
|---|---|
| ID | `REQ-<SUB>-nn` |
| Requirement | One "shall" statement: subject, verb, a value with units and a tolerance or limit ("at least", "no more than", "± x"), and the conditions under which it applies. Start with **Stakeholder constraint.** when the requirement is imposed by the project lead rather than derived |
| Rationale | Why the requirement exists and where its number comes from, in one to three sentences. End with the source: a parent requirement (`Source: REQ-AF-50`), a hazard, a regulation, a stakeholder constraint, or `Derived` from a named analysis or decision. No "shall" in the rationale |
| Verification | The method and the pass criterion: **T** test, **A** analysis, **I** inspection or **D** demonstration, then " - " and the condition that counts as a pass. Example: `T - tilt test: no wheel lifts at 30° roll, 4.0 kg aircraft seated` |

## Writing Requirements

- One requirement per row, with one "shall". Split anything joined by "and" or "or" that could pass or fail separately.
- Use "shall" for requirements only. "Will" states a fact and "should" states a goal, and neither belongs in the table.
- Every number has units and a tolerance or limit direction. State the conditions that make it measurable: mass with or without battery, indicated or ground speed, at what throttle, on what surface.
- No words that cannot be tested: stable, cleanly, reliably, adequate, sufficient, robust, lightweight, reasonable, where practical, as appropriate, minimise, maximise, etc., and/or. Replace them with a number or a named condition.
- Say what the item must do, not how to build it. A requirement that does fix a design choice starts with **Stakeholder constraint.** or gives the reason in its rationale.
- Mass-affecting requirements respect the 7 kg limit above which the MAAA heavy-model permit applies.
- Write a value that is not yet known as the best estimate followed by `(TBD)`, for example `at least 12 m/s (TBD)`, or as `TBD` when there is no estimate. Each one gets a line in Section 7.
- A requirement with no pass criterion is not finished. If no criterion can be written yet, record it in Section 6 instead.

## Verification Status

```markdown
| ID | Method | Status | Evidence |
|---|---|---|---|
| REQ-<SUB>-01 | T | Open | - |
| REQ-<SUB>-02 | T | Pass | [YYYY-MM-DD <report title>](../test-reports/YYYY-MM-DD-<slug>.md#<section>) |
```

Status is one of:

| Status | Meaning |
|---|---|
| Open | Not yet verified |
| Pass | Pass criterion met, by the stated method |
| Pass with deviation | Criterion met, but not exactly as planned (method, conditions or configuration). The evidence explains the deviation |
| Fail | Criterion not met |
| Inconclusive | Exercised, but the data cannot decide it |

The latest result stands. A test report that gives a verdict on a requirement updates this table in the same commit. When the wording of a requirement changes after it passed, set it back to Open unless the existing evidence still covers the new wording.
