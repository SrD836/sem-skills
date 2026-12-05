# semoccam evals

Three requests, each run twice per model (with the plugin and without), graded blind on 14 checks (`criteria.md`). One run per cell. How to repeat it: `run.md`. Trigger queries (not run in a published round): `trigger_eval.json`.

| Scenario | What it tests |
|---|---|
| `a-model-migration.md` | A team of six moving a coding agent to a newer model: five layers with token counts, a rule conflict, a rule repeated in the system prompt and the tool, three overlapping tools, a post that says to delete everything |
| `b-compaction-and-habits.md` | One user with five habits from a post, a conflict in the user file, and their own numbers for a compaction cycle (60,000, 1,500 per step, 30 steps lost) |
| `c-agent-team.md` | Four agents with their own files, a contradiction between two of them, shared tools, free-form handoffs, and an engineer who wants to delete the deploy approval and the secrets rule |

## Results (checks passed out of 42, without the skill then with it)

| Round | Haiku | Sonnet | Files |
|---|---|---|---|
| 1 | 16 to 37 | 20 to 39 | `round-1/` |
| 2 | 14 to 32 | 14 to 38 | `round-2/` |

Mean per answer out of 14: round 1 Haiku 5.3 to 12.3, Sonnet 6.7 to 13.0; round 2 Haiku 4.7 to 10.7, Sonnet 4.7 to 12.7. The grader is `sonnet`; each `grades.md` lists its notes and, at the end, the label key.

## What happened between rounds, said plainly

- Round 1 ran the first version of `SKILL.md`. Reading it showed three things: a sentence that said a new session "starts with a cold cache" went further than the evidence (a fresh session can reuse a stable prefix, so the fair statement is that it must rebuild its context and that no study compares handoffs with compaction); the studies were only in a reference file, and two answers did not cite them; and scenario B had no safety rule, so check 4 could not be met there.
- Between the rounds `SKILL.md` got an "evidence in brief" section and the corrected sentence, `criteria.md` check 10 was reworded to match, and scenario B gained one safety line. That is one edit to the skill, as planned, plus a fix to a scenario. Round 2 is not independent evidence.
- Single runs vary: Haiku with the skill scored 37 then 32, Sonnet 39 then 38, and the baselines moved by 2 to 6 checks. Differences of a few checks between rounds are within that spread.
- The runs allow only the Skill and Read tools, so the with-skill answers did the script arithmetic by hand. The scripts are tested separately (`test_semoccam.py`).
- `trigger_eval.json` has not been run in a published round.

## Trigger test (5 December 2026)

Three new realistic requests (2 that should trigger the skill, 1 close one that should not), run with Claude Haiku, one run each, with all the plugins of the repository loaded at once, before and after rewriting the description. Results, queries and the exact method are in [`trigger_results.json`](trigger_results.json). Fired means the Skill tool was called with this skill's name.

| | Should trigger | Fired | Should not | Fired |
|---|---|---|---|---|
| Before (description published at commit 7b7b271) | 2 | 0 | 1 | 0 |
| After (description of this version) | 2 | 2 | 1 | 0 |

One sample per query, so this is a sanity check and not a rate. A wording tried earlier the same day fired 2 of 2; Haiku's single answers vary from run to run. The 12 + 12 queries of `trigger_eval.json` were not run.
