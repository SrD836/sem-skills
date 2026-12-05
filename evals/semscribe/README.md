# Does semscribe work? Test results

semscribe comes from the Semanalia post [Can a Folder of Text Make You Better at AI Than 99.9% of People?](https://semanalia.com/posts/007-dangerously-good-ai-agents/). This folder holds the requests (`a-`, `b-`, `c-`), the 14 checks in [`criteria.md`](criteria.md), the method in [`run.md`](run.md) and every round.

## Earlier rounds

Round 1 (valid, run after the command was renamed): three requests, graded blind on 14 checks each, 42 per model and condition. Haiku scored 18 without the skill and 24 with it; Sonnet 17 and 31. The three rounds before it were invalid and are kept in [`round-0-skill-not-loaded/`](round-0-skill-not-loaded) and [`superseded/`](superseded): the first never loaded the skill, and the next two ran while a command file had the same name as the skill. `SKILL.md` was edited once after the earlier rounds were read, and the cases were written by the skill's author, so round 1 is not independent evidence.

## Round 2 (5 December 2026): one new case, written after the last edit

Case D: a weekly-update prompt that went from 7 of 12 good results to 10 of 12, plus a question about memory. The request and its 8 yes/no checks are in [`round-2/scenario-d.md`](round-2/scenario-d.md) and [`round-2/criteria.md`](round-2/criteria.md). Run with `python scripts/run_eval.py semscribe --round 2` on that case alone: Haiku and Sonnet, with and without the skill, one run per cell, graded blind by Sonnet ([`round-2/grades.md`](round-2/grades.md)).

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 3 of 8 | 5 of 8 |
| Sonnet | 3 of 8 | 8 of 8 |

How far to trust it: one case and one run per cell, so a point or two is noise. The case and checks were written by the same person who edited the skill that day, after the last edit, and nothing was changed after seeing the answers. The "with skill" prompt starts with "Use the semscribe skill", so this measures the procedure, not whether the model finds the skill on its own (see the trigger test below). The previous version of the skill was not run on this case, so it shows that the skill beats no skill here, not that the new text beats the old. Machine-readable summary: [`results.json`](results.json).

## Trigger test (5 December 2026)

Three new requests (two that should fire the skill, one lookalike that should not), Claude Haiku, all plugins of the repository loaded at once, one run each. Original description: fired on 0 of 2, false fires 0 of 1. After the description was rewritten: fired on 0 of 2, false fires 0 of 1. Queries, answers and method in [`trigger_results.json`](trigger_results.json). Three requests per skill and one sample each show a direction, not a rate.
