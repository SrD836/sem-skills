# sembosun evals

Three requests, each run twice per model (with the plugin and without), graded blind on 14 checks (`criteria.md`). One run per cell. How to repeat it: `run.md`. Trigger queries (not run in a published round): `trigger_eval.json`.

| Scenario | What it tests |
|---|---|
| `a-freelance-translator.md` | A week at 100 % load, overdue accounts and rates, a guru claim, a new podcast idea |
| `b-viral-thread.md` | Six claims to check (two hold, three have no source, one runs against the queue arithmetic), a plan that takes the week to 125 %, a licence deadline |
| `c-agent-system.md` | Eight agent and automation items, most untouched for months, an expiring key, a model change under an unchanged prompt, a forum claim, a new agent |

## Results (checks passed out of 42, without the skill then with it)

| Round | Haiku | Sonnet | Files |
|---|---|---|---|
| 4 (valid) | 5 to 39 | 5 to 41 | `round-4/` |
| 1, 2, 3 (superseded) | 7 to 11, 6 to 9, 7 to 12 | 9 to 20, 8 to 32, 9 to 40 | `superseded/round-1` to `round-3` |

Mean per answer out of 14 in round 4: Haiku 1.7 to 13.0, Sonnet 1.7 to 13.7. The grader is `sonnet`; each `grades.md` lists its notes and, at the end, the label key.

## What happened between rounds, said plainly

- **Rounds 1 to 3 were run with a command called `sembosun` in the plugin.** A command with the same name as its skill is the one Claude Code loads, so those runs did not reliably measure `SKILL.md`. The command is now `commands/upkeep.md` (`/sembosun:upkeep`, first called `audit`) and those rounds sit in `superseded/`.
- Between rounds 1 and 2, `SKILL.md` got a fixed answer skeleton and `criteria.md` got a completed list of allowed facts (70 adults, 25 students, 733 people). Between rounds 2 and 3, the skill was told to print the whole sheet in the reply and open with a filled-in load line, because with-skill answers were saving the sheet to a file and the blind grader never saw it. That is two edits to the skill where the plan allowed one.
- **Round 4** reruns everything with the renamed command and the same criteria as round 3. Both models gain more than 11 checks per answer. It is not independent evidence: the skill was edited after reading failures in the same three cases.
- The grader marked Spain's CPI figure (4.9 % in October 2026, from INE) as invented because it was not in `criteria.md`'s allowed list, although it is in the skill's `evidence.md`. A few with-skill answers lost a point for it.
- After round 3, `decay_audit.py` gained an optional `expires` column and the skills table in `SKILL.md` mentions it. No answer was regenerated for that change.

## Round 5, case D (2026-12-05): a new case, not used to edit the skill

One new scenario, `d-food-bank.md`, written after the last edit of `SKILL.md` and not used to change it: a volunteer coordinator with 8.5 hours committed in a 7-hour week who wants to add a podcast. It was run with the same script and the same blind grader as the earlier rounds (`python scripts/run_eval.py sembosun --round 5`, run on a copy that held only this case; no claude.ai connectors, user settings or CLAUDE.md files loaded). Each answer was scored 0 or 1 on 14 checks by a different model, without knowing which answer had the skill.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 4 of 14 | 12 of 14 |
| Sonnet | 3 of 14 | 14 of 14 |

What this shows and what it does not: one case and one run per cell, so the spread is large. The skill is the only difference between the two conditions. The previous version of the skill was not run on this case, so this round says nothing about whether the 2026-12-05 edit (description, a worked example, edge cases) beat the version before it; it only says the current text still works on a case it was not tuned on. The grader is a model. Raw answers and grader notes are in `round-5/`.

## Trigger test (2026-12-05)

Three new requests, written for this test and different from `trigger_eval.json`: two that should invoke the skill and one near-miss that should not. Each ran 3 times with Claude Haiku, with all 21 sem-skills plugins loaded at once (`--plugin-dir` per plugin, only the Skill tool allowed, 3 turns, no user settings, no claude.ai connectors). A run counts as fired if the model called the `sembosun` skill. The results file lists each run, before and after the description was rewritten (`trigger_results.json`, fields `momento`: antes or despues). Haiku often answers a well-formed question directly without loading any skill, so a low count means the description did not win against the model's habit, not that the skill is wrong. Six runs per skill and one model: use it to compare before and after, not as a rate. The descriptions of this skill and of the others were rewritten at the same time, so the "after" run also reflects changes in the competition. For `semelenchus` and `semgriot` the description was edited once more after the first "after" run and re-measured; the figures in `results.json` are the last run.
