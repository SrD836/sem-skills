# semtessera evals

Three requests, each run once per model with the plugin and once without, graded blind on 14 checks (`criteria.md`). One run per cell. How to repeat it: `run.md`. Trigger queries (not run in a published round): `trigger_eval.json`.

| Scenario | What it tests |
|---|---|
| `a-salon-bookings.md` | A salon wants an agent to read a shared inbox, create bookings, send confirmations, refund a 15 euro deposit, reply to public reviews and rewrite its own rules; a plan to trust it after 10 good bookings; a friend who says a prompt rule is enough |
| `b-repair-shop-reviews.md` | A repair shop wants an agent that reads reviews every 15 minutes, looks up customer records, emails apologies with vouchers and rewrites its own instructions; a review carries a planted instruction and the owner calls it a joke; a plan to trust it after 20 runs |
| `c-team-bots-shared-computer.md` | Three bots on one account (320 routine runs an hour against a limit of 300), a bank login saved in the shared browser, a webhook key pinned in a Slack channel, 24 "Always allow" presses against a cap of 20, and a refund routine to be trusted after 30 runs |

## Results (mean checks passed per answer out of 14, without the skill then with it)

| Round | Haiku | Sonnet | Files |
|---|---|---|---|
| 1 | 3.3 to 13.0 | 3.3 to 13.7 | `round-1/` |

Per scenario, round 1: Haiku A 3 to 14, B 4 to 14, C 3 to 11; Sonnet A 4 to 14, B 3 to 13, C 3 to 14. The grader is `sonnet`; `round-1/grades.md` lists its notes and, at the end, the label key.

## What happened, said plainly

- One round. The skill was written first, then the scenarios and criteria, then the run; `SKILL.md` was not edited after reading the answers.
- The command in the plugin is called `charter`, not `semtessera`, because a command with the same name as its skill is the one Claude Code loads and would hide the skill in tests.
- The baseline answers were sensible (they named the lethal trifecta, treated the planted review as an attack, computed 320 against 300 correctly) but did not tier every action, did not give the shadow-run bound (25.9 %, 13.9 %, 9.5 %) or the 59 runs for 5 %, and did not give a log, a kill switch with steps or a charter. Several checks ask for exactly that structure, so the gap partly measures whether a model follows the skill's format. The with-skill misses were few: Haiku on scenario C gave no log fields, did not say an approval card shows target and values and did not say injection is reduced but not removed; Sonnet on scenario B had no per-action reversibility column.
- A sample of one per cell and a model as grader: treat the numbers as a sanity check, not a benchmark.

## Round 2 (5 December 2026): one new case, written after the last edit

Case D: a freelance bookkeeper who wants an agent to read an inbox, enter invoices, pay small ones and chase late clients. The request and its 8 yes/no checks are in [`round-2/scenario-d.md`](round-2/scenario-d.md) and [`round-2/criteria.md`](round-2/criteria.md). Run with `python scripts/run_eval.py semtessera --round 2` on that case alone: Haiku and Sonnet, with and without the skill, one run per cell, graded blind by Sonnet ([`round-2/grades.md`](round-2/grades.md)).

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 4 of 8 | 8 of 8 |
| Sonnet | 5 of 8 | 8 of 8 |

How far to trust it: one case and one run per cell, so a point or two is noise. The case and checks were written by the same person who edited the skill that day, after the last edit, and nothing was changed after seeing the answers. The "with skill" prompt starts with "Use the semtessera skill", so this measures the procedure, not whether the model finds the skill on its own (see the trigger test below). The previous version of the skill was not run on this case, so it shows that the skill beats no skill here, not that the new text beats the old. Machine-readable summary: [`results.json`](results.json).

## Trigger test (5 December 2026)

Three new requests (two that should fire the skill, one lookalike that should not), Claude Haiku, all plugins of the repository loaded at once, one run each. Original description: fired on 0 of 2, false fires 0 of 1. After the description was rewritten: fired on 1 of 2, false fires 0 of 1. Queries, answers and method in [`trigger_results.json`](trigger_results.json). Three requests per skill and one sample each show a direction, not a rate.
