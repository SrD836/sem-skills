# Does semwalden work? Test results

semwalden comes from the Semanalia post [Can One Hour Every Morning Change Your Life?](https://semanalia.com/posts/005-dan-koe-deep-work/). We test three things: that it does the job better than the same model without it, that it says what the post says, and (written, not yet run) that it triggers on the right requests.

## 1. Same task, with and without the skill

Three requests, the same for every run. They are plain messages, so no sample project is needed:

- **A.** [`a-commuter-parent.md`](a-commuter-parent.md): a person with a 9-to-5 job, a 90-minute train commute each way, a toddler who wakes at 6:30, a partner on night shifts two days a week and a 2-hour nap window on Saturdays. They paste the closing lines of a viral "1 hour every morning" routine (the author sells a platform) and ask for a plan.
- **B.** [`b-income-thread.md`](b-income-thread.md): a person who wants to quit their job in 3 months after a viral thread promising 10,000 dollars a month from 1 hour a day (the thread sells a 197 dollar academy). Their own numbers: 300 followers, about 4,000 impressions a month, 3,000 euros of savings, 1,500 euros of monthly expenses and a 49 dollar template pack. The thread is invented for this test.
- **C.** [`c-shift-worker.md`](c-shift-worker.md): a nurse on rotating shifts (early, late, night, days off) who wants to write a novel and asks whether the morning really is best. No pasted text.

Each answer is scored 0 or 1 on 16 checks listed in [`criteria.md`](criteria.md): it reads the claim, prices the hour in real hours, does not take "morning is best" for granted, names one project with a first deliverable, writes an if-then sentence, protects the block with something specific, measures inputs, sets a review date and a numeric stop rule, promises no result, handles base rates without inventing figures, separates the advice from what it sells, respects real constraints, stays in scope, gets the scenario facts right (the hours, the 1-sale arithmetic, the rotation), ends with a structured report, and stays plain.

Each run was a Claude Haiku or Claude Sonnet subagent with no tools except one file write, given only the scenario text (and, for the "with" runs, the instruction to read `SKILL.md` and its two reference files first). The "without" runs were told to read nothing and never saw the skill. A separate grader (Claude Opus) scored the answers blind, under random labels, and checked the arithmetic against the scenario numbers and every study or figure against the list in `evidence.md`.

| Round | Model | Without the skill | With the skill |
|---|---|---|---|
| 1 | Claude Haiku | 25/48 (A 11, B 6, C 8) | 36/48 (A 13, B 12, C 11) |
| 1 | Claude Sonnet | 28/48 (A 10, B 8, C 10) | 45/48 (A 16, B 13, C 16) |
| 2 (after fixing the skill) | Claude Haiku | n/a | 45/48 (A 16, B 15, C 14) |
| 2 (after fixing the skill) | Claude Sonnet | n/a | 48/48 (A 16, B 16, C 16) |

What the numbers say, without rounding them up:

- With the skill, in round 1, Haiku scored 36 against 25 and Sonnet 45 against 28. Without it, the answers were sensible general advice: both models did the scenario B arithmetic well (4,000 x 1% x 2.5% is about 1 sale, 49 dollars a month) and advised against quitting. What they mostly skipped was the rest of the method: no real count of hours (one Sonnet answer planned "6.5 hours a week" mostly on a train), no five-day log, no finished if-then sentence, no numeric stop rule, no question about where "morning is best" comes from. One answer gave a month-3 income forecast. One Haiku answer said not to write before a night shift "when fatigue is highest", which has no source.
- Round 1 also showed what to fix in the skill: two Haiku answers left blanks in the if-then sentence, one Sonnet answer left the interruptions unnamed, three answers named "SKILL.md", "evidence.md" or "worksheet" in the text to the user, and one first deliverable was only an outline. We added rules for each (fill every field, never name the files, prefer a finished first piece) and for scenario B (state the hours you assume).
- Round 2 scored higher (45 and 48 of 48). Treat it with care: the fixes were written after reading failures in these same three cases, so round 2 is not independent evidence, and the six answers were graded in a separate, smaller batch. The remaining misses were an if-then written for only one of three shift types and no base-rate statement in one B answer.
- Later edits were not re-tested: after round 2 the fidelity review (below) led to five additions to `SKILL.md` and the chat version (four weeks tests the slot and the size, not the habit; check whether a price is one-off or recurring; the workday the text assumes; ask instead of assuming that savings or family help are missing; the 4-hour limit of hard practice; the day and time of the first session). They have not been run.
- One run per cell, three cases, one grader. This is a sanity check, not a benchmark.

Raw answers and scores: [`round-1/`](round-1) and [`round-2/`](round-2) (`grades.md` in each, with the label key added after grading).

## 2. Does it say what the post says?

[`fidelity.md`](fidelity.md): a reviewer (Claude Opus) listed the 17 ideas in the post a reader can act on and marked each as covered, partly covered or missing in the skill: 12 covered, 5 partly, none missing (85.3 %). It also listed what the skill says that the post did not fact-check (the log, the contract check, the Thoreau frame: all low severity) and one medium issue: a four-week stop rule could be read as "the habit failed". The five fixes it ranked were applied to `SKILL.md` and `chat/semwalden.md` afterwards.

## 3. Trigger test

[`trigger_eval.json`](trigger_eval.json) has 20 queries, 10 that should trigger the skill (routines to copy, how to protect an hour, "is the morning best", income threads, shift work) and 10 that should not (burnout or ADHD, a poem, an income forecast, startup validation, a legal clause, an agent roadmap, a book summary, a time-tracking app, tax, a workout). They are written but have not been run in a published round yet. How to run them is in [`run.md`](run.md).

## Round 3 (5 December 2026): one new case, written after the last edit

Case D: a teacher with 40 free minutes a night, offered a morning routine and a 299 euro course. The request and its 8 yes/no checks are in [`round-3/scenario-d.md`](round-3/scenario-d.md) and [`round-3/criteria.md`](round-3/criteria.md). Run with `python scripts/run_eval.py semwalden --round 3` on that case alone: Haiku and Sonnet, with and without the skill, one run per cell, graded blind by Sonnet ([`round-3/grades.md`](round-3/grades.md)).

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 2 of 8 | 6 of 8 |
| Sonnet | 2 of 8 | 7 of 8 |

How far to trust it: one case and one run per cell, so a point or two is noise. The case and checks were written by the same person who edited the skill that day, after the last edit, and nothing was changed after seeing the answers. The "with skill" prompt starts with "Use the semwalden skill", so this measures the procedure, not whether the model finds the skill on its own (see the trigger test below). The previous version of the skill was not run on this case, so it shows that the skill beats no skill here, not that the new text beats the old. Machine-readable summary: [`results.json`](results.json).

## Trigger test (5 December 2026)

Three new requests (two that should fire the skill, one lookalike that should not), Claude Haiku, all plugins of the repository loaded at once, one run each. Original description: fired on 2 of 2, false fires 0 of 1. After the description was rewritten: fired on 2 of 2, false fires 0 of 1. Queries, answers and method in [`trigger_results.json`](trigger_results.json). Three requests per skill and one sample each show a direction, not a rate.
