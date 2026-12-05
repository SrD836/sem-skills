# semagora evals

Three plain-text scenarios, 14 yes/no checks (`criteria.md`), a trigger set (`trigger_eval.json`, 10 queries that should trigger the skill and 10 that should not) and the steps to repeat them (`run.md`).

| File | What it tests |
|---|---|
| `a-night-cleaning.md` | A robot startup choosing between running a cleaning company and leasing; demand is one clean a night, so a cheaper clean does not become more jobs; 12 robots against 5 signed floors |
| `b-freight-offer.md` | A buyer reading a per-pallet offer with a take-or-pay minimum, a 4% yearly rise, vendor-measured completion, data and exclusivity clauses, against owning robots |
| `c-expansion-board.md` | A board asked to open 12 sites when two sites meet the targets set in advance, one fails all four and one is a month old, and the fleet intervention rate rose as sites were added |

`round-1/` holds the raw answers and `grades.md` of the first blind-graded round. `round-2/` holds the round after a single edit of `SKILL.md`; it is not independent evidence, because the edit followed the grader's notes on round 1. Both are reported in the plugin README.

The runs can read the skill but cannot execute its scripts (`run_eval.py` allows only the Skill and Read tools), so they measure the method, not the scripts. The scripts are covered by `plugins/semagora/skills/semagora/scripts/test_semagora.py`. The trigger set was written but has not been run in a published round.

## Round 3, case D (2026-12-05): a new case, not used to edit the skill

One new scenario, `d-store-scrubber.md`, written after the last edit of `SKILL.md` and not used to change it: a store-cleaning machine maker asked whether to stop selling machines and charge per store per night. It was run with the same script and the same blind grader as the earlier rounds (`python scripts/run_eval.py semagora --round 3`, run on a copy that held only this case; no claude.ai connectors, user settings or CLAUDE.md files loaded). Each answer was scored 0 or 1 on 14 checks by a different model, without knowing which answer had the skill.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 6 of 14 | 12 of 14 |
| Sonnet | 6 of 14 | 14 of 14 |

What this shows and what it does not: one case and one run per cell, so the spread is large. The skill is the only difference between the two conditions. The previous version of the skill was not run on this case, so this round says nothing about whether the 2026-12-05 edit (description, a worked example, edge cases) beat the version before it; it only says the current text still works on a case it was not tuned on. The grader is a model. Raw answers and grader notes are in `round-3/`.

## Trigger test (2026-12-05)

Three new requests, written for this test and different from `trigger_eval.json`: two that should invoke the skill and one near-miss that should not. Each ran 3 times with Claude Haiku, with all 21 sem-skills plugins loaded at once (`--plugin-dir` per plugin, only the Skill tool allowed, 3 turns, no user settings, no claude.ai connectors). A run counts as fired if the model called the `semagora` skill. The results file lists each run, before and after the description was rewritten (`trigger_results.json`, fields `momento`: antes or despues). Haiku often answers a well-formed question directly without loading any skill, so a low count means the description did not win against the model's habit, not that the skill is wrong. Six runs per skill and one model: use it to compare before and after, not as a rate. The descriptions of this skill and of the others were rewritten at the same time, so the "after" run also reflects changes in the competition. For `semelenchus` and `semgriot` the description was edited once more after the first "after" run and re-measured; the figures in `results.json` are the last run.
