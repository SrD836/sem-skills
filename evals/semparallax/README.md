# semparallax evals

Three requests (a 38-year-old in Valencia with 10,000 euros and a card debt, a parent choosing a degree by Monday, and a developer whose app auto-sends an answer when 80 % of runs agree), each run with and without the plugin on Claude Haiku and Claude Sonnet, graded blind on 14 checks (`criteria.md`). One run per cell. How to repeat it: `run.md`. Scenarios: `a-index-fund-friday.md`, `b-what-to-study.md`, `c-agent-pipeline.md`.

| Round | Haiku (of 42) | Sonnet (of 42) | Files |
|---|---|---|---|
| 1 (the only one) | 22 without, 40 with | 24 without, 42 with | `round-1/` |

## What happened, said plainly

- The checks were written after the skill, to ask for what it adds, so a high score with the skill is expected and a ceiling is reached.
- One run per cell; the grader is a Sonnet model, one of the two tested; the runs could read the skill's files but could not execute its scripts, which are tested separately (`python skills/semparallax/scripts/test_scripts.py`, 31 tests).
- `reviewer-test.md` is a separate test of the reviewer agent.
- `trigger_results_2026-12-04.json` is the earlier trigger test of 24 queries (12 should trigger: 9 fired; 12 should not: 0 fired). `trigger_results_first-description.json` is the same test with the first description.

## Trigger test (5 December 2026)

Three new realistic requests (2 that should trigger the skill, 1 close one that should not), run with Claude Haiku, one run each, with all the plugins of the repository loaded at once, before and after rewriting the description. Results, queries and the exact method are in [`trigger_results.json`](trigger_results.json). Fired means the Skill tool was called with this skill's name.

| | Should trigger | Fired | Should not | Fired |
|---|---|---|---|---|
| Before (description published at commit 7b7b271) | 2 | 0 | 1 | 0 |
| After (description of this version) | 2 | 1 | 1 | 0 |

One sample per query, so this is a sanity check and not a rate. A wording tried earlier the same day fired 0 of 2; Haiku's single answers vary from run to run. The plugin fired in 1 of 2 counting its slash command called through the Skill tool. The 12 + 12 queries of `trigger_eval.json` were not run.
