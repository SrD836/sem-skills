# sempolaris evals

Three plain-text scenarios (a designer with eight wishes and 14 days of real numbers, a weekly review with a rule falling apart, a decision about dropping goals), each run with and without the plugin on Claude Haiku and Claude Sonnet, graded blind on 14 checks (`criteria.md`). One run per cell. How to repeat it: `run.md`. Scenarios: `a-daniel.md`, `b-camila-review.md`, `c-priya-decide.md`.

| Round | Haiku (of 42) | Sonnet (of 42) | Files |
|---|---|---|---|
| 1 (the only one) | 23 without, 34 with | 21 without, 39 with | `round-1/` |

## What happened, said plainly

- After reading round 1, `SKILL.md` was edited once (one sentence telling the model to name studies in words and not by the evidence codes, because one answer printed "E3" and "E15" to the user). The tests were not rerun after that edit, so round 1 is not independent of the skill's final text.
- The scenarios were written by the author of the skill. One run per cell; the grader is a model; the method was tested, not the scripts (`python skills/sempolaris/scripts/test_sempolaris.py`, 23 tests).

## Trigger test (5 December 2026)

Three new realistic requests (2 that should trigger the skill, 1 close one that should not), run with Claude Haiku, one run each, with all the plugins of the repository loaded at once, before and after rewriting the description. Results, queries and the exact method are in [`trigger_results.json`](trigger_results.json). Fired means the Skill tool was called with this skill's name.

| | Should trigger | Fired | Should not | Fired |
|---|---|---|---|---|
| Before (description published at commit 7b7b271) | 2 | 2 | 1 | 0 |
| After (description of this version) | 2 | 1 | 1 | 0 |

One sample per query, so this is a sanity check and not a rate. A wording tried earlier the same day fired 2 of 2; Haiku's single answers vary from run to run. The plugin fired in 2 of 2 counting its slash command called through the Skill tool. The 12 + 12 queries of `trigger_eval.json` were not run.
