# Evals for semcicero

Scenarios, criteria and run instructions are in this folder (`criteria.md`, `run.md`, the `a-`, `b-`, `c-` and `d-` scenario files). Older rounds are in `round-*` and `superseded/`.

## Round 3, case D (2026-12-05): a new case, not used to edit the skill

One new scenario, `d-language-channel.md`, written after the last edit of `SKILL.md` and not used to change it: a language channel with 2,500 subscribers planning an invented mistake story, a fake loading bar and fake scarcity. It was run with the same script and the same blind grader as the earlier rounds (`python scripts/run_eval.py semcicero --round 3`, run on a copy that held only this case; no claude.ai connectors, user settings or CLAUDE.md files loaded). Each answer was scored 0 or 1 on 14 checks by a different model, without knowing which answer had the skill.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 7 of 14 | 10 of 14 |
| Sonnet | 7 of 14 | 13 of 14 |

What this shows and what it does not: one case and one run per cell, so the spread is large. The skill is the only difference between the two conditions. The previous version of the skill was not run on this case, so this round says nothing about whether the 2026-12-05 edit (description, a worked example, edge cases) beat the version before it; it only says the current text still works on a case it was not tuned on. The grader is a model. Raw answers and grader notes are in `round-3/`.

## Trigger test (2026-12-05)

Three new requests, written for this test and different from `trigger_eval.json`: two that should invoke the skill and one near-miss that should not. Each ran 3 times with Claude Haiku, with all 21 sem-skills plugins loaded at once (`--plugin-dir` per plugin, only the Skill tool allowed, 3 turns, no user settings, no claude.ai connectors). A run counts as fired if the model called the `semcicero` skill. The results file lists each run, before and after the description was rewritten (`trigger_results.json`, fields `momento`: antes or despues). Haiku often answers a well-formed question directly without loading any skill, so a low count means the description did not win against the model's habit, not that the skill is wrong. Six runs per skill and one model: use it to compare before and after, not as a rate. The descriptions of this skill and of the others were rewritten at the same time, so the "after" run also reflects changes in the competition. For `semelenchus` and `semgriot` the description was edited once more after the first "after" run and re-measured; the figures in `results.json` are the last run.
