# Requirement Checklist

Sources: NASA Systems Engineering Handbook SP-2016-6105 Rev 2 (Appendix C), ECSS-E-ST-10-06C, EARS (Mavin, Rolls-Royce), INCOSE Guide to Writing Requirements v4 (from secondary summaries). Detail and confidence levels: `aerospace-practice-research.md`.

## Each requirement

| # | Check | Fix when it fails |
|---|---|---|
| 1 | Exactly one "shall", one subject, one response | Split it. Anything joined by "and"/"or" that could pass or fail separately is two requirements |
| 2 | The subject is a named item (the dolly, the board, the aircraft), not "it", "the system" or "the pilot" | Name the item. A pilot action is an operating procedure, not a requirement |
| 3 | Conditions stated up front (While / When / If ... then / Where) | Add the state, event, fault or option the response depends on |
| 4 | Every number has units and a tolerance or limit direction | "at least", "no more than", "± x", "within x s of <event>" |
| 5 | Ambiguous quantities carry their conditions | Mass with or without battery; IAS or ground speed; at what throttle, surface, temperature, mass |
| 6 | No flag words (list below), or the word is defined in the requirement | Replace with a number or a named condition |
| 7 | States what, not how | Move the design to a Reference Only concept section, or, if the team has decided the design, keep it and give the reason in the rationale with `Source: project decision` |
| 8 | Positive wording; "shall not" only for a real prohibition | Rephrase as what must happen |
| 9 | No purpose clause ("in order to", "so that") | Move the purpose to the rationale |
| 10 | Reads correctly on its own, out of its section | Repeat the noun; give the referenced section or ID |
| 11 | Rationale answers "why?" and "what happens if it is left out?" | Add the consequence and the basis of the number |
| 12 | Rationale ends with a source | `Source: REQ-AF-nn` / hazard / regulation / project decision / `Derived` from a named analysis or decision |
| 13 | Verification method chosen and a pass criterion written | See method selection in `examples.md`. No criterion means the requirement is not ready |
| 14 | Safety-critical requirements (failure could injure someone or lose the aircraft) are verified by test | Analysis alone needs a stated reason in the rationale |
| 15 | Unknown values are a best estimate with `(TBD)`, or `TBD`, and have an Open Items line | Add the line, with what will close it |
| 16 | Tolerance is no tighter than it needs to be: would doubling it matter? | If not, loosen it |
| 17 | Behaviour of things outside the item (PX4, the airframe, the field) appears only as a condition or an assumption | "When PX4 commands RTL, the ..." rather than requirements on PX4 |

## The whole set

| Check | What to look for |
|---|---|
| Phase coverage | Each phase in the ConOps (storage, transport, field assembly, ground roll or launch, flight, landing, maintenance) is covered or deliberately excluded in Scope |
| Parent coverage | Each requirement in a parent SRD that applies to this item has a child here, or the gap is in "Requirements Not Yet Written" |
| No conflicts | Two requirements cannot both be met (mass vs strength margins, clearance vs track width) |
| No duplicates | The same need stated twice in different words |
| Mass | Anything that adds mass keeps the aircraft below 7 kg, the MAAA heavy-model permit threshold, with margin |
| Open items | Every `TBD` in the document appears in Section 7 and in `AI-context/open-items.md` |
| Reference sections | No "shall" anywhere outside the requirement tables |

## Flag words

Flag these for a rewrite. Automatic detection is only about 60% precise, so a flagged word is a prompt to look, not an automatic rejection.

| Category | Words and phrases | Replace with |
|---|---|---|
| Vague qualities | adequate, sufficient, enough, suitable, appropriate, reasonable, robust, stable, clean(ly), reliable/reliably, safe, easy, simple, user-friendly, flexible, compact, lightweight, small, large, strong, fast, quick, efficient, minimal, significant, typical, normal, standard | A number with units and a tolerance under stated conditions |
| Optimisation verbs | minimise, maximise, optimise, reduce, improve | A threshold: "no more than x" |
| Escape clauses | where possible, where practical, if practicable, as far as possible, as appropriate, as required, if necessary | Delete, or state the exact condition |
| Open-ended lists | etc., and so on, including but not limited to, such as, e.g. | List every item, or point to a table or ICD entry |
| Connectors | and/or, "/" between alternatives, unless, but | Split into separate requirements |
| Absolutes | always, never, all, any, every, 100%, no (as in "no vibration") | A finite bound or a counted trial |
| Pronouns | it, they, this, that, which (unclear referent) | Repeat the noun |
| Weak verbs | be able to, be capable of, be designed to, support (as in "shall support X missions") | "shall <verb>" with a measurable response |
| Timing | immediately, promptly, quickly, in a timely manner | "within x s of <event>" |
| Comparatives | better, faster, lighter, improved, more accurate, at least as good as | A value, or a value relative to a named reference |
| Non-binding verbs | should, will, may, must, can | "shall" for a requirement; goals go in the ConOps as goals |
| Goal language | goal, aim, target, ideally, desirable, preferably | Make it a firm "shall", or keep it as a goal outside the table |
