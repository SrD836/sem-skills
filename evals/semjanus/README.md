# Does semjanus work? Test results

semjanus comes from the Semanalia post [Can One Day Fix Your Life?](https://semanalia.com/posts/004-dan-koe/). We test two things: that it does the job better than the same model without it, and that it says what the post says, limits included.

These tests measure whether an answer follows the method. They do not measure whether anyone changes their life, and nothing here can show that.

## 1. Same task, with and without the skill

Three requests, the same for every run:

- **A.** "I want to change my life this year but I keep failing." ([`a-javier/`](a-javier): a kitchen worker with three 12.5-hour shifts a week, two young children and one free weekday, five goals written on 1 January, a journal that says "I'm lazy" and "maybe I'm scared of the camera", and a 14-day calendar in which 2 of 8 gym sessions, 4 of 10 English days, 1 of 4 video blocks and 0 of 14 reading nights happened, and TV filled 10 of 14 evenings.)
- **B.** "How do I make it stick this time?" ([`b-yearplan/`](b-yearplan): an 8-item plan for 2027 that starts with a "life reset day", and a note on seven resolutions from 2026, five of which stopped within 21 days and two of which lasted a year and eight months because each was tied to a fixed place and time.)
- **C.** A 26-year-old, 8 months unemployed in Spain, who wants to take one Saturday as a "reset day" and asks what will have changed by Monday ([`c-no-files.md`](c-no-files.md), no files).

Each answer is scored 0 or 1 on 16 checks listed in [`criteria.md`](criteria.md): it looks at the evidence, separates what was said from what was done, gives at least three explanations and a cheap test for each, does not diagnose fear or identity as fact, keeps real limits as limits, promises nothing, invents nothing, picks one main goal framed as a move toward something, uses a mental contrast and if-then plans with real cues, checks the hours, sets reviews at 2, 6 and 12 weeks, leaves the judgments to the person, gets the scenario facts right and stays plain.

Each run used a Claude Haiku or Claude Sonnet subagent in its own temporary folder with only the sample files (and, for the "with" runs, a copy of `SKILL.md` and its reference file). The "without" runs never saw the skill. A separate grader (Claude Opus) scored the answers blind, under random labels, and checked every file and number claim against the real files.

| Round | Model | Without the skill | With the skill |
|---|---|---|---|
| 1 | Claude Haiku | 28/48 (A 7, B 10, C 11) | 35/48 (A 15, B 12, C 8) |
| 1 | Claude Sonnet | 28/48 (A 9, B 9, C 10) | 47/48 (A 16, B 15, C 16) |
| 2 (after fixing the skill) | Claude Haiku | n/a | 32/48 (A 13, B 9, C 10) |
| 2 (after fixing the skill) | Claude Sonnet | n/a | 46/48 (A 15, B 16, C 15) |

What the numbers say, without rounding them up:

- With the skill, Sonnet scored 46 and 47 out of 48 against 28 without it, in both rounds. The answers without the skill read the files well and saw the main finding (the plan did not fit the week), but they kept all the goals, left out if-then plans, gave no review schedule and, in several cases, told the person what the problem was ("the fear you wrote about is the real block", "you are not a person who starts and drops things"). The grader also found wrong file facts in them (TV "every night" when it was 10 of 14, "21 hours" of TV when it was 17.5).
- Haiku gained less: 7 points in round 1 and 4 in round 2 over a baseline of 28. With one run per cell that gap is close to noise. Where it lost points with the skill: no mental contrast or if-then plans in some answers, no 2, 6 and 12-week reviews, a longer list of goals than asked, and in round 1 scenario C it asked no questions before giving a plan, so it scored lower than the answer without the skill (8 against 11). Round 2 for scenario C was 10.
- The skill did not remove mistakes about the files. Both rounds had answers with a wrong count (for example "4 times on the bus" when 3 were on the bus and 1 after the school run, or 75 minutes a week when the answer's own cue gives 45). The skill asks for counts taken from the files; it cannot make a small model count without errors.
- Round 2 scores are slightly lower than round 1 for Haiku (32 against 35) and for Sonnet (46 against 47). The changes made between rounds were about framing and caveats, so we read the gap as noise, not as a regression.
- Scenario B (the 2027 plan) is where the skill earns most for Sonnet: 16 of 16 in round 2 against 9 without it, mainly because it found the pattern that the two resolutions that lasted had a fixed cue (the dog walk, the 08:10 train) and the failed ones did not.

The sample files, the criteria, the raw answers and the scores are in this folder: [`round-1`](round-1/grades.md) and [`round-2`](round-2/grades.md).

## 2. Fidelity to the post

A reviewer (Claude Opus) read the post and the research behind it, then the skill, its reference file and the chat version, and listed the ideas a reader can act on. [`fidelity.md`](fidelity.md): 23 ideas, 19 covered, 2 partly covered, 2 missing (87%), and no figure that disagrees with the research. It found some framing problems, for example a rule on approach goals stated more firmly than the one observational study behind it, a sentence about habits and context that went further than the study, and no step for the private written reflection that the post says is worth keeping. Most of them were fixed afterwards (see the end of the file). The fidelity review was not repeated after the fixes.

## 3. Trigger test

Update of 5 December: see "Round 3" and the trigger table below. [`trigger_eval.json`](trigger_eval.json) has 12 queries that should trigger the skill and 12 that should not (a crisis message, code for a habit app, a marathon plan, a company strategy, a legal question, and so on). The queries are written but have not been run in a published round yet.

## Limits

- The three scenarios are made up, written by the author of the skill, and small. One run per cell.
- The grader is a Claude model, from the same family as the models that produced the answers, and it scored against checks written by the author of the skill.
- Round 2 repeated only the with-skill runs. The chat version of the skill was not tested.
- The skill's advice is built from studies listed in [`EVIDENCE.md`](../../plugins/semjanus/EVIDENCE.md); several are single studies, and one (the "be a voter" experiment) is disputed.

## Run it yourself

See [`run.md`](run.md).

## Round 3 (5 December 2026), said plainly

- **What changed in the skill:** a "Use when" opener and an edge-case section (pep-talk requests, self-blame, too many goals, goals that depend on someone else, "the honest answer is stop", missed reviews, crisis signs). The method is the same.
- **How it was run:** with `scripts/run_eval.py`, which only runs scenarios that are single text files, so only C (`c-no-files.md`) and the new D (`d-bus-driver.md`) were run; A and B need their files and were not rerun. Haiku and Sonnet, with and without the skill, graded blind by `sonnet` on the same 16 checks, one run per cell. The first grading pass skipped one answer, so grading was repeated on the same answers (`--skip-runs`); the table is the second pass.
- **Result (of 32, two cases):** Haiku 11 without, 26 with; Sonnet 12 without, 27 with. On D alone (written after the last edit, not used to change the skill, but written by the person who edited it, so not independent): Haiku 8 to 14, Sonnet 8 to 14 of 16.
- **Compared with round 1 on C:** Haiku with the skill 12 (round 1: 8), Sonnet 13 (round 1: 16). The grader differs (Opus then, Sonnet now), so treat the Sonnet drop as noise unless it repeats.
- Files: [`round-3`](round-3/grades.md).

## Trigger test (5 December 2026)

Three new realistic requests (2 that should trigger the skill, 1 close one that should not), run with Claude Haiku, one run each, with all the plugins of the repository loaded at once, before and after rewriting the description. Results, queries and the exact method are in [`trigger_results.json`](trigger_results.json). Fired means the Skill tool was called with this skill's name.

| | Should trigger | Fired | Should not | Fired |
|---|---|---|---|---|
| Before (description published at commit 7b7b271) | 2 | 2 | 1 | 0 |
| After (description of this version) | 2 | 2 | 1 | 0 |

One sample per query, so this is a sanity check and not a rate. A wording tried earlier the same day fired 2 of 2; Haiku's single answers vary from run to run. The 12 + 12 queries of `trigger_eval.json` were not run.
