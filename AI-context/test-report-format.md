# Test Report Format - Believer Project

How to write a report under `docs/engineering/test-reports/`. Read this with [`style-guide.md`](style-guide.md), which still applies. Every test, flight, inspection or review session gets one report.

## Files

- Report: `docs/engineering/test-reports/YYYY-MM-DD-<descriptive-slug>.md`. Use the local (Brisbane) date of the session, not the log's UTC date.
- Plots, photos and videos: `docs/assets/test-reports/<same name as the report>/`, with the date in each filename.
- Drafts, Word files and debrief notes are sources only. Take the facts from them and do not add them to the repo.

## Template

```markdown
# Test Report - <Title>

| | |
|---|---|
| **Date** | YYYY-MM-DD, local time range (UTC range if logs are used) |
| **Location** | |
| **Attendees** | Name (role), separated by semicolons |
| **Purpose** | What the session set out to do |
| **Status** | Outcome in one or two sentences, and what the report is based on |

<Time reference, if the report quotes log times>

## Summary

## Test Setup

## Findings

## Conclusions and Limitations

## Actions Taken

## Outstanding

Full detail and task tracking: [`docs/engineering/build-checklist.md`](../build-checklist.md) <task IDs>. Provenance and decision history: [`AI-context/project-notes.md`](../../../AI-context/project-notes.md).
```

## Sections

| Section | Required | Content |
|---|---|---|
| Header table | Yes | The five rows above, in that order. Write `TBD` for anything not known, including attendees |
| Summary | Yes | Two to five short paragraphs: what happened, the main results, what must happen next. Must make sense on its own |
| Test Setup | When the configuration matters | Equipment and configuration table, and a table of the logs used |
| Findings | Yes | One `###` subsection per topic, or an Area / Observation table for a short review or inspection |
| Conclusions and Limitations | For any test with measurements | What was shown, what was not shown, and limits of the data |
| Actions Taken | Yes | What was changed in or after the session. Write "None" if nothing was |
| Outstanding | Yes | Follow-up work. For flights, split into "Required before the next flight" and "Investigation, not blocking" |

Add a section only when the content does not fit one of these. Keep the order.

## Writing Findings

- Keep three things apart: what someone reported, what the data shows, and what is inferred. Say which is which.
- When a log contradicts someone's account, state both and what the log shows.
- Do not name a cause as fact unless the evidence rules out the alternatives. Otherwise say it is possible or open.
- Give units, and the sign convention for angles and stick inputs.
- State sample size or logging rate when it limits a result.
- Name the log file and parameter names in backticks. Put repeated measurements in tables.
- Link the test video. Every test should be filmed (`docs/operations/manual.md`, Section 8), so if there is none, say so and why.
- Embed plots next to the finding they support, with alt text. Link videos rather than embedding them.
- Record test-conduct lessons, such as departures from the plan, plainly and without blame.

## After Writing

Update these in the same commit, where the report affects them:

- `AI-context/CHANGELOG.md` (always)
- `AI-context/open-items.md` and `docs/engineering/build-checklist.md` for new, changed or closed items
- `docs/governance/timeline-and-roadmap.md` for a milestone
- `docs/operations/backups/` for new logs and parameters, and `parameter-change-log.md` for any parameter that changed
- `AI-context/project-notes.md` for decisions and their reasons

Earlier reports keep the headings they were written with. Do not reformat them.
