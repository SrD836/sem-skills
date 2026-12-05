# Does semvarro work? Test results

semvarro comes from the Semanalia post [A knowledge factory for your AI agents](https://semanalia.com/posts/015-knowledge-factory/). This folder holds the three requests (`a-`, `b-`, `c-`), the 14 checks in [`criteria.md`](criteria.md), the method in [`run.md`](run.md) and every round.

## Earlier rounds

Three plain-text requests (a report agent with a messy knowledge folder, a design for a support team of 6 agents, a go or no-go on a 40,000-dollar vendor platform), graded blind on 14 yes/no checks each (42 per model and condition), one run per cell.

| Round | Haiku without / with | Sonnet without / with |
|---|---|---|
| [1](round-1/grades.md) | 27 / 32 | 26 / 37 |
| [2](round-2/grades.md) | 24 / 37 | 25 / 41 |

`SKILL.md` was changed once after round 1 was read, so round 2 is not independent evidence. The cases were written by the skill's author.

## Round 3 (5 December 2026): one new case, written after the last edit

Case D: four refund agents that keep applying a 30-day rule after the policy changed to 14 days, with the policy in three places. The request and its 8 yes/no checks are in [`round-3/scenario-d.md`](round-3/scenario-d.md) and [`round-3/criteria.md`](round-3/criteria.md). Run with `python scripts/run_eval.py semvarro --round 3` on that case alone: Haiku and Sonnet, with and without the skill, one run per cell, graded blind by Sonnet ([`round-3/grades.md`](round-3/grades.md)).

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 3 of 8 | 8 of 8 |
| Sonnet | 4 of 8 | 8 of 8 |

How far to trust it: one case and one run per cell, so a point or two is noise. The case and checks were written by the same person who edited the skill that day, after the last edit, and nothing was changed after seeing the answers. The "with skill" prompt starts with "Use the semvarro skill", so this measures the procedure, not whether the model finds the skill on its own (see the trigger test below). The previous version of the skill was not run on this case, so it shows that the skill beats no skill here, not that the new text beats the old. Machine-readable summary: [`results.json`](results.json).

## Trigger test (5 December 2026)

Three new requests (two that should fire the skill, one lookalike that should not), Claude Haiku, all plugins of the repository loaded at once, one run each. Original description: fired on 1 of 2, false fires 0 of 1. After the description was rewritten: fired on 2 of 2, false fires 0 of 1. Queries, answers and method in [`trigger_results.json`](trigger_results.json). Three requests per skill and one sample each show a direction, not a rate.
