# semmetis evals

Three requests, each run twice per model (with the plugin and without), graded blind on 14 checks (`criteria.md`). One run per cell. How to repeat it: `run.md`. Trigger queries (not run in a published round): `trigger_eval.json`.

| Scenario | What it tests |
|---|---|
| `a-solo-invoicing.md` | A solo developer: seven scored tasks and 20 hours a week (23 hours need a person), a session with a run of 7 approvals, six predicted and real times, 14 pull requests, a friend's "MIT proved ChatGPT damages the brain" |
| `b-team-thirty-percent.md` | A team of five: six scored tasks and 40 hours, a session with a run of 4 (no alarm), eight predicted and real times, 30 pull requests, a CTO's "30 % faster" and a Microsoft claim |
| `c-agent-pipeline.md` | A pipeline where the reviewer is the same model as the coder: five kinds of work and 5 human hours (360 %), ten one-word replies, 9 reverts of 120, 30 changes, Dana's Wharton claim |

## Results (checks passed out of 42, without the skill then with it)

| Round | Haiku | Sonnet | Files |
|---|---|---|---|
| 3 (valid) | 8 to 35 | 10 to 41 | `round-3/` |
| 1 (superseded) | 15 to 33 | 17 to 37 | `superseded/round-1` |
| 2 (superseded) | 9 to 32 | 14 to 38 | `superseded/round-2` |

Mean per answer out of 14 in round 3: Haiku 2.7 to 11.7, Sonnet 3.3 to 13.7. The grader is `sonnet`; each `grades.md` lists its notes and, at the end, the label key.

## What happened between rounds, said plainly

- **Round 1** ran the plugin as first written. With the skill both models gained at least 6 checks per answer on average.
- **One edit to `SKILL.md` after round 1**, written from the grader's notes: the load must be the hours of by-hand and driven tasks only, the counts of a session must add up, the answer needs a sentence saying that checks written by the same agent are not checks, a reading plan with its hours, and more detail on how to steer. **Round 2** reran everything; with-skill scores moved little (Haiku 33 to 32, Sonnet 37 to 38 out of 42) and the baselines fell, which shows the spread between runs.
- **Scenarios A and B were reworded after round 2.** They said "the tasks for the next two weeks" and gave hours per week, so an answer that divided by 40 hours (2 x 20) instead of 20 was not wrong, and the grader marked it down anyway. They now say "next week". The criteria did not change. **Round 3** reran everything with the edited skill and the clearer scenarios.
- Round 3 is not independent evidence: the skill and the scenarios were adjusted after reading failures in the same three cases. In the with-skill answers the grader's remaining misses were small (for example, not writing out "15 hours to read all 30 changes"). Baseline answers often miscounted the session, lacked gates and a hand floor, and cited studies outside the allowed list.
- In the with-skill runs the models could read the skill but not run its scripts (only the Skill and Read tools are allowed), so they did the arithmetic by hand from the rules in `SKILL.md`. The expected figures were computed with the scripts.

## Trigger test (5 December 2026)

Three new realistic requests (2 that should trigger the skill, 1 close one that should not), run with Claude Haiku, one run each, with all the plugins of the repository loaded at once, before and after rewriting the description. Results, queries and the exact method are in [`trigger_results.json`](trigger_results.json). Fired means the Skill tool was called with this skill's name.

| | Should trigger | Fired | Should not | Fired |
|---|---|---|---|---|
| Before (description published at commit 7b7b271) | 2 | 0 | 1 | 0 |
| After (description of this version) | 2 | 2 | 1 | 0 |

One sample per query, so this is a sanity check and not a rate. A wording tried earlier the same day fired 2 of 2; Haiku's single answers vary from run to run. The 12 + 12 queries of `trigger_eval.json` were not run.
