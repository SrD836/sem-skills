# semelenchus evals

Three single-message scenarios (`a-english-interview.md`, `b-python-screen.md`, `c-guitar-thread.md`), 14 yes-or-no checks (`criteria.md`), two models (Haiku and Sonnet), with and without the plugin, graded blind by Sonnet. How to repeat it: [run.md](run.md).

| Model and condition | Round 1 (of 42) | Round 2 (of 42) |
|---|---|---|
| Haiku without skill | 0 | 4 |
| Haiku with skill | 33 | 27 |
| Sonnet without skill | 2 | 4 |
| Sonnet with skill | 40 | 40 |

Round 1 is the first valid run. An earlier run, in which a command named like the skill shadowed `SKILL.md`, did not measure the skill and is kept in `superseded/round-1-command-shadowed/`. Round 2 reuses the round 1 baseline answers (regraded together with the new with-skill answers) after four edits to `SKILL.md` written from the failures of round 1 in the same three cases (a table of gaps by days left, the word-list exception in every plan, the length of the first attempt, and a plan sketch in the same answer for a pasted thread). It is not independent evidence and it did not improve Haiku.

What the numbers do and do not say: the checks ask for the parts of the method (input against attempts, a dated first attempt, cold recall, calibration, deadline-based return dates, a ledger with a numeric rule), so the baselines score near zero even though their answers were sensible (for example, "don't buy the course", a hint ladder and mock screens in scenario B). The failures that remain with the skill, from the grader's notes: Haiku sometimes skips the source of the core list, the timed first attempt, the mixing exception or the AI limits; Sonnet sometimes skips the source of the core list, or declines a blind first attempt for a hand skill. One run per cell and one grader: a sanity check, not a benchmark.

Not covered by `run_eval.py`: the scripts (`selftest.py`), the agents and the command. The examiner and the reviewer were each run once by hand on a small case; the tutor was not run on its own.

## Round 3, case D (2026-12-05): a new case, not used to edit the skill

One new scenario, `d-cloud-exam.md`, written after the last edit of `SKILL.md` and not used to change it: a candidate with 25 hours of video, no practice questions and an exam date. It was run with the same script and the same blind grader as the earlier rounds (`python scripts/run_eval.py semelenchus --round 3`, run on a copy that held only this case; no claude.ai connectors, user settings or CLAUDE.md files loaded). Each answer was scored 0 or 1 on 14 checks by a different model, without knowing which answer had the skill.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 2 of 14 | 11 of 14 |
| Sonnet | 2 of 14 | 13 of 14 |

What this shows and what it does not: one case and one run per cell, so the spread is large. The skill is the only difference between the two conditions. The previous version of the skill was not run on this case, so this round says nothing about whether the 2026-12-05 edit (description, a worked example, edge cases) beat the version before it; it only says the current text still works on a case it was not tuned on. The grader is a model. Raw answers and grader notes are in `round-3/`.

## Trigger test (2026-12-05)

Three new requests, written for this test and different from `trigger_eval.json`: two that should invoke the skill and one near-miss that should not. Each ran 3 times with Claude Haiku, with all 21 sem-skills plugins loaded at once (`--plugin-dir` per plugin, only the Skill tool allowed, 3 turns, no user settings, no claude.ai connectors). A run counts as fired if the model called the `semelenchus` skill. The results file lists each run, before and after the description was rewritten (`trigger_results.json`, fields `momento`: antes or despues). Haiku often answers a well-formed question directly without loading any skill, so a low count means the description did not win against the model's habit, not that the skill is wrong. Six runs per skill and one model: use it to compare before and after, not as a rate. The descriptions of this skill and of the others were rewritten at the same time, so the "after" run also reflects changes in the competition. For `semelenchus` and `semgriot` the description was edited once more after the first "after" run and re-measured; the figures in `results.json` are the last run.
