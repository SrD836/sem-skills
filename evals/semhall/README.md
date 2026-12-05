# semhall evals

Four requests (A to C in round 1, D added in round 2), each run twice per model (with the plugin and without), graded blind on 14 checks (`criteria.md`). One run per cell. How to repeat it: `run.md`. Trigger queries: `trigger_eval.json` (not run in full); a short trigger test is in `trigger_results.json`.

| Scenario | What it tests |
|---|---|
| `a-helpdesk-founder.md` | Per-seat revenue, a sampled share of agent-doable tickets, a sandbox migration test, a bad year, a thread with four claims (one holds, one holds in part, two have no source) |
| `b-dental-buyer.md` | A buyer asking "is 4.5 times a good price?" with flat pricing, regulation and data custody, and four lines from the Wilkinson essay; tests that the skill refuses the verdict and still gives numbers |
| `c-agent-pipeline.md` | A holding company designing an agent pipeline; five of seven axes measured, an instruction hidden in a pricing page, a CFO asking keep or sell |

## Results (checks passed out of 42, without the skill then with it)

| Round | Haiku | Sonnet | Files |
|---|---|---|---|
| 1 (valid) | 7 to 32 (of 42) | 10 to 31 (of 42) | `round-1/` |
| 2 (SKILL.md gained a worked example and edge cases; case D is new, written after the last edit) | 4 to 42 (of 56) | 8 to 46 (of 56) | `round-2/` |

Mean per answer out of 14: Haiku 2.3 to 10.7, Sonnet 3.3 to 10.3. The grader is `sonnet`; `round-1/grades.md` lists its notes and, at the end, the label key.

## What happened, said plainly

- **Only one round was run.** The skill gained more than 7 checks per answer in both models, so the plan's "improve once and rerun" step was not needed. Nothing in the skill, the scripts or the criteria was changed after the run.
- **The command is `commands/exposure.md`** (`/semhall:exposure`), not `semhall.md`: a command with the name of its skill hides the skill, and an earlier batch of skills lost its first rounds to that.
- **The with-skill answers lost points the skill may not deserve.** The grader marked some figures as invented because the criteria's list of allowed facts is shorter than the skill's `evidence.md` (for example the SaaS Capital retention and some PhotoCraft details), and it disagreed with the answers on single judgement calls (a platform proximity of 3 against 2, a claim rated "partly" instead of "unsupported"). A few answers also only offered the reviewer instead of saying one should check the sheet.
- **The scenarios were written by the author of the skill**, who knew what the skill checks. The baselines were not told the scoring rules.
- The grader is a model, not a person, and one run per cell leaves a lot of spread.

## Round 2 (5 December 2026), said plainly

- **What changed in the skill:** a "Use when / Do not use" opener, a worked example and an edge-case section. The method and the scripts are the same.
- **Cases:** A to C as before, plus `d-reminder-tool.md` (a flat-price invoice-reminder tool, no seats, two claims to check, a buyer asking "should I make the offer?"). D was written after the last edit of the skill and was not used to change it, but the same person who edited the skill wrote it, so this is not independent evidence.
- **Result on the three old cases:** Haiku 32 of 42 with the skill (round 1: 32), Sonnet 35 of 42 (round 1: 31): no regression. Without the skill: Haiku 4, Sonnet 7.
- **Result on the new case D (out of 14):** Haiku 0 without, 10 with; Sonnet 1 without, 11 with.
- **The grading was done twice.** My first expected figures for D had a mistake (protection scored 3 instead of 4, total 65.0 instead of 68.75), which made a correct answer look wrong. I fixed `criteria.md` and graded the same answers again; the table above is the second pass. The first pass gave Haiku 11 without and 41 with, Sonnet 12 and 44, so the grader alone moves the totals by a few points: treat them as approximate.
- Grader `sonnet`, one run per cell, scenario criteria for D (expected figures) added to `criteria.md`.

## Trigger test (5 December 2026)

Three new realistic requests (2 that should trigger the skill, 1 close one that should not), run with Claude Haiku, one run each, with all the plugins of the repository loaded at once, before and after rewriting the description. Results, queries and the exact method are in [`trigger_results.json`](trigger_results.json). Fired means the Skill tool was called with this skill's name.

| | Should trigger | Fired | Should not | Fired |
|---|---|---|---|---|
| Before (description published at commit 7b7b271) | 2 | 0 | 1 | 0 |
| After (description of this version) | 2 | 1 | 1 | 0 |

One sample per query, so this is a sanity check and not a rate. A wording tried earlier the same day fired 2 of 2; Haiku's single answers vary from run to run. The 12 + 12 queries of `trigger_eval.json` were not run.
