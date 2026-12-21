---
name: system-requirements
description: Write, revise or review Believer system requirements documents (SRDs) under docs/engineering/requirements/, using aerospace practice (NASA, ECSS, INCOSE, EARS) tailored to the QUTAS team. Use this whenever the user asks to write, add, change, tighten, review or upgrade requirements, a spec or an SRD for any Believer subsystem or the custom airframe, to set acceptance or pass criteria for a design, or asks "what should X be required to do", even if they never say "SRD".
---

# System Requirements (Believer)

The job is a requirement set that a test or analysis can close. Every requirement ends up with an ID, one measurable "shall", a rationale with its source, and a verification method with a pass criterion written now, before any test. Test reports later give a verdict against those IDs, so a requirement nobody can verify is a dead end in the record.

## Read first

1. `AI-context/requirements-format.md` - the house SRD structure, table columns and Verification Status rules. It is authoritative: if this skill and that file disagree, follow the file.
2. `AI-context/style-guide.md` - house writing rules (no em-dashes, no provenance in `docs/`, `TBD` handling).
3. Context for the subsystem. Never infer purpose or loads from file or folder names; read the project's own record:
   - the existing SRD, and the related ones (`custom-airframe-requirements.md` often holds the parent requirement);
   - `docs/engineering/ICD.md`, `docs/operations/manual.md`, the subsystem's design record and analysis folder;
   - `AI-context/project-notes.md` and `AI-context/open-items.md` for decisions and known gaps;
   - test reports that exercised the subsystem (`grep -l "REQ-<SUB>" docs/engineering/test-reports/` and by subject).

## Pick the mode

| Request | Mode | What to do |
|---|---|---|
| "Write requirements for X" with no SRD yet | New SRD | Full template from `requirements-format.md`, revision 0.1, Status Draft |
| Add or change a few requirements | Edit | Change only those rows. Bump the revision and name the IDs in the Revision History |
| "Review", "check", "tighten" an SRD | Review | Report findings first (table below). Edit only when asked |
| Bring an older SRD to the current format | Upgrade | Convert the whole document in one revision: four-column tables, Verification Status, renumbered sections with fixed cross-references |
| Remove a requirement | Delete | Remove the row and renumber the rest of its group, per *Requirement IDs* below |

Older SRDs (written before `requirements-format.md`) use two-column tables. When an edit lands in one of those, ask once whether to upgrade the whole document in this revision. If not, keep its format for now but still apply the wording rules.

## Write each requirement

1. **Find the need.** What goes wrong without it? Who or what imposes it: a parent requirement, a hazard, a regulation, the project lead (a project decision), or a design decision (derived)? If nothing does, it is probably not a requirement.
2. **Choose the sentence pattern** (EARS). Put conditions first, then one subject, "shall", one response:

   | Pattern | Form | Example |
   |---|---|---|
   | Always | The `<item>` shall `<response>`. | The dolly shall weigh no more than 1.5 kg (TBD). |
   | State | While `<state>`, the `<item>` shall ... | While carrying the aircraft, the dolly shall ... |
   | Event | When `<trigger>`, the `<item>` shall ... | When RC link is lost for more than 2 s, the aircraft shall ... |
   | Unwanted | If `<fault>`, then the `<item>` shall ... | If the 5 V auxiliary output is short-circuited, then the board shall ... |
   | Option | Where `<feature fitted>`, the `<item>` shall ... | Where the camera mount is fitted, the aircraft shall ... |

3. **Quantify.** A number, units, a tolerance or limit direction, and the conditions that make it measurable (mass with or without battery, indicated or ground speed, throttle, surface, temperature). Do not invent numbers: take them from the record, derive them from an analysis you can show, or propose one with its basis and ask. A best estimate that is still open is written `value (TBD)`.
4. **Rationale and source.** One to three sentences on why, ending in `Source: ...`. Assumptions behind the number go here. The rationale never contains "shall".
5. **Verification.** Method letter and pass criterion, per `references/examples.md` (method selection). If you cannot write a pass criterion, the requirement is not ready: tighten it, or move it to "Requirements Not Yet Written" with what blocks it.
6. **Check it** against `references/checklist.md`: the per-requirement checks and the flag-word list. A flagged word may stay only if it is defined in the requirement.

Show the user each new or changed requirement as its full table row, so the rationale and criterion get reviewed together with the wording.

## Requirement IDs

IDs are numbered in blocks of ten per group (4.1 uses 01-09, 4.2 uses 10-19 ...). A new requirement takes the next free number at the end of its group.

**Deleting renumbers.** QUTAS does not reserve deleted IDs. The research behind this skill (`aerospace-practice-research.md`) recommends never reusing an ID, which is standard on large programmes where many documents, contracts and tools cite requirements. This project is small enough that updating every reference is cheap, so the team chose gap-free numbering instead. Do not reintroduce *Deleted.* placeholder rows or a retired-ID list.

To delete a requirement:

1. Remove its row from the requirement table and from Verification Status.
2. Move every later requirement in the same group up one number. Other groups keep their numbers.
3. Write the old-to-new mapping down before editing, for example `REQ-AF-53 -> 52, 54 -> 53`. Apply it in a single pass (a script that looks each ID up in the mapping), not as a chain of find-and-replace edits: replacing 53 with 52 and then 54 with 53 one at a time turns some references into the wrong number.
4. Update every reference to a moved ID across the repo: `grep -rn "REQ-<SUB>-" --include=*.md` over `docs/`, `AI-context/` and `.claude/`. That covers the SRD's own text, other SRDs, test reports and their verdict tables, test plans, the build checklist, open items and project notes. Leave earlier Revision History rows and CHANGELOG entries as written: they describe the document as it was then.
5. Add a Revision History row naming the deleted ID, the reason, and the full mapping.
6. Bump the revision of every other SRD whose text changed, with its own Revision History row.

## Check the set

After the individual rows, check the whole document (set checks in `references/checklist.md`): every phase in the ConOps is covered, no two requirements conflict or duplicate, each parent requirement allocated to this subsystem has a child here, mass-affecting items respect the 7 kg MAAA heavy-model limit, and every `TBD` has an Open Items line.

## Review mode output

Lead with a short verdict, then one table, worst problems first:

| ID | Problem | Rule | Suggested rewrite |
|---|---|---|---|

Order the problems: cannot be verified, compound, missing value or tolerance, missing pass criterion, design-as-requirement, wording. Offer the rewrites; do not apply them unasked.

## After writing

In the same commit (commit and push are standing authorities in this repo):

- Header Revision and Date bumped; Revision History row naming the IDs added, changed or deleted.
- After a deletion, the steps in *Requirement IDs* done in full: group renumbered, mapping recorded, every reference updated.
- Verification Status: a row for each new requirement (`Open`); a changed requirement that had passed goes back to `Open` unless the evidence still covers its new wording.
- Section 7 Open Items and `AI-context/open-items.md` updated for every new or closed `TBD`.
- `AI-context/project-notes.md` for why a number or decision was chosen (provenance stays out of `docs/`).
- `AI-context/CHANGELOG.md` entry, as `directives.md` describes.

## Do not

- Put "shall" in Reference Only sections, the ConOps or a rationale.
- Let Reference Only sections grow into research write-ups. Keep the figures the requirements use, in a table, with one or two lines of conclusion and the sources; move anything longer to `docs/engineering/analysis/` and link it.
- Write operator actions as requirements ("the pilot shall ..."): they go in `docs/operations/manual.md`.
- Keep *Deleted.* placeholder rows, or renumber for any reason other than closing a gap left by a deletion.
- Leave a reference to a moved ID pointing at its old number.
- Narrate provenance in the SRD ("per user confirmation", "was previously X"); the Revision History and `AI-context/` carry it.
- Label requirements in the Requirement column (for example "Stakeholder constraint."). A design choice the team has made shows in the rationale as `Source: project decision`.
- Use em-dashes. Use " - ".

## References

- `references/checklist.md` - per-requirement and set checks, the flag-word list with replacements.
- `references/examples.md` - before-and-after rewrites of real Believer requirements, and how to choose a verification method.
- `references/aerospace-practice-research.md` - the research behind both this skill and the `test-report` skill: NASA, ECSS, DoD, ISO 29148, INCOSE, flight-test and ATSB practice, with sources and confidence levels. Read it when a user asks why a rule exists or wants a heavier practice than this skill uses.
