# semtabula evals

Three plain-text scenarios, 12 yes/no checks (`criteria.md`), a trigger set (`trigger_eval.json`, 10 queries that should trigger the skill and 10 that should not) and the steps to repeat them (`run.md`).

| File | What it tests |
|---|---|
| `a-rewrite-decision.md` | A messy dump about rewriting a service: a "30% of our time" claim that works out at 2.9%, a payback of 11.6 years, absolutes ("everyone agrees", "every outage") |
| `b-generated-memo.md` | A memo written by a model from a 60-word prompt: 18% against 12%, payback in 9 months against 85.7, a universal claim, sources not opened, no record of what the author believed |
| `c-no-routine.md` | A writer who waits for inspiration and deletes what they write: 45 minutes a week now, a plan from 30 minute slots, a first draft that is kept |

`round-N/` holds the raw answers and `grades.md` of each blind-graded round. The runs can read the skill but cannot execute its scripts (`run_eval.py` allows only the Skill and Read tools), so they measure the method, not the scripts.

## Round 3 (5 December 2026): one new case, written after the last edit

Case D: a founder's rambling notes on dropping free trials. The request and its 8 yes/no checks are in [`round-3/scenario-d.md`](round-3/scenario-d.md) and [`round-3/criteria.md`](round-3/criteria.md). Run with `python scripts/run_eval.py semtabula --round 3` on that case alone: Haiku and Sonnet, with and without the skill, one run per cell, graded blind by Sonnet ([`round-3/grades.md`](round-3/grades.md)).

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 2 of 8 | 7 of 8 |
| Sonnet | 2 of 8 | 8 of 8 |

How far to trust it: one case and one run per cell, so a point or two is noise. The case and checks were written by the same person who edited the skill that day, after the last edit, and nothing was changed after seeing the answers. The "with skill" prompt starts with "Use the semtabula skill", so this measures the procedure, not whether the model finds the skill on its own (see the trigger test below). The previous version of the skill was not run on this case, so it shows that the skill beats no skill here, not that the new text beats the old. Machine-readable summary: [`results.json`](results.json).

## Trigger test (5 December 2026)

Three new requests (two that should fire the skill, one lookalike that should not), Claude Haiku, all plugins of the repository loaded at once, one run each. Original description: fired on 0 of 2, false fires 0 of 1. After the description was rewritten: fired on 1 of 2, false fires 0 of 1. Queries, answers and method in [`trigger_results.json`](trigger_results.json). Three requests per skill and one sample each show a direction, not a rate.
