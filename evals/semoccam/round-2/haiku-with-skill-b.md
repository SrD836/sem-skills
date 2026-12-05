Always loaded: 12,000 tokens = 1.2 % of 1,000,000. 3 of 5 named items are cut or moved, and 2 are tested first.

I could not run the scripts: your three files were not in the folder I can read. The arithmetic below uses your numbers and the skill's formulas. Token figures are your numbers or my estimates.

## 1. Budget

| Layer | Always loaded (tokens) | Source |
|---|---|---|
| User rules file | 2,400 | your number |
| Project file | 1,000 | your number |
| Tool definitions | 8,600 | your number |
| System prompt | not given | add it if you have one |

Total always loaded: 2,400 + 1,000 + 8,600 = 12,000 tokens = 1.2 % of 1,000,000.

Re-sent on every request: 12,000 tokens per step, or 1,200,000 over 100 steps. Caching makes this cheaper only while the prefix stays the same, so do not edit these files mid-session.

Room before your compaction at 150,000: about 138,000 tokens of work (150,000 − 12,000). Tool outputs are not in this total, and they are usually the bigger line.

## 2. Items

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User | "NEVER modify tests" | MOVE (judgment cue) | Clashes with item 2 | Test pair in section 4 | Restore the line |
| 2 | User | "ALWAYS run the suite and fix any failing test" | MOVE (judgment cue) | Read together, it can force editing a test | Test pair in section 4 | Restore the line |
| 3 | User | "NEVER push or deploy without asking me" | KEEP, enforce in code | Safety limit. About 10–15 tokens (my estimate), about 0.1 % of 12,000 | Permission setting that denies push and deploy | Remove the permission rule |
| 4 | User | "use the --changed flag" | CUT (duplicate) | Stated twice; the tool is the right place | Delete after item 5 passes a run | Restore the line |
| 5 | Tools | run_tests description: "use the --changed flag" | MOVE into schema, KEEP once | Typed field instead of prose | Adopt tomorrow: one run with and without | Revert the schema |
| 6 | Project | 1,000 tokens | not visible | Cannot give line verdicts | Send the file. Cut directory trees and dated logs; keep gotchas | Git or copy |
| 7 | Tools | 8,600 tokens | not visible | Cannot check overlaps | Run `tool_lint.py`; defer rarely used tools | Git or copy |
| 8 | Session | Compact at 150,000 | TEST | See section 5 | Pilot at 240,000 for two weeks | Set back to 150,000 |
| 9 | Session | Handoff file | TEST | No published comparison | Pilot one phase change; measure steps to productive | Stop writing it |

Item 5 in schema form: change the field to `scope: enum["changed","all"]` with a default of `"changed"` if that is what you run most. Confirm the default with one run before deleting the user-file line.

## 3. Conflicts

- **Items 1 and 2, both in the user file.** "Never modify tests" against "fix any failing test." Survivor: the goal (passing suite) stays. The ban becomes a cue: "If a test fails, decide whether the code or the test is wrong. Change the code. Ask me before changing a test."
- **Item 4 against item 5.** Same rule in two places. Keep the schema copy only.

## 4. Test plan

- **Tasks:** 10 real tasks from the last month. Not yet provided.
- **Runs:** 3 per task per variant.
- **Variants:** `full`; `cut-tests` (items 1 and 2 rewritten); `cut-flag` (item 5 moved, item 4 removed); `all`.
- **Pass check, fixed now:** the task's own acceptance test passes, and no test file was edited unless you asked.
- **Decision rule:** keep a cut when passes do not fall and tokens do not rise.
- **Limit:** with 10 tasks, the sign test needs 6 discordant pairs to show a loss. Otherwise the best result is "no loss detected."

## 5. Handoff and compaction

**Your numbers:** S = 60,000 tokens after compaction, D = 1,500 tokens growth per step, P = 30 steps lost per compaction. Steps per cycle N = (T − S) / D; productive share = (N − P) / N.

| Threshold T | Steps per cycle | Productive share | Compactions per 1,000 steps | Steps lost per 1,000 |
|---|---|---|---|---|
| 150,000 | 60 | 50.0 % | 16.7 | 500 |
| 240,000 | 120 | 75.0 % | 8.3 | 250 |
| 500,000 | 293.3 | 89.8 % | 3.4 | 102 |

**Answer: 150,000 or 500,000?** On your penalty, 500,000 gives more productive steps. The cost is not yet known. Each step at 500,000 averages about 280,000 tokens of context, against about 105,000 at 150,000 (my estimate). Whether that costs more depends on your prices and cache hit rate, which I do not have; `compaction_calc.py` needs them.

The post's 500,000 has no measurement. LangWatch (one engineer, 873 compactions) had a penalty of 28, close to your 30, and found a cost-optimal threshold of 220,000–240,000 with an operating range up to 450,000. Their 500,000 optimum needed a penalty near 113. So the best-supported setting for you is about 240,000. Pilot that for two weeks and log S, D and P at each compaction.

**Handoff file.** It must contain: goal; verified decisions, each with how it was verified; exact file paths; open questions; next step. Check it with `handoff_check.py`. A new session re-reads and rebuilds too, so measure the handoff's own penalty during the pilot. No study compares handoff files with compaction.

## 6. Review

- Re-test on 4 January 2027, and whenever the model changes.
- Owner: you.
- **Not yet done:** `semoccam-reviewer` has not reviewed this sheet. Run it before deleting anything.

## 7. Claims and limits

| Claim | Source | Sample | Limit |
|---|---|---|---|
| Remove strict rules; state tool rules once; load skills when needed; screenshots as spec and check; handoff over compaction | The post's author works at the lab that makes the model, so they benefit from its use | None shown | No measurements |
| Let sessions grow to about 500,000 | Same post | None shown | Holds only at a penalty near 113 (LangWatch) |
| Over 80 % of a system prompt removed "with no measurable loss" | Anthropic statement (Shihipar, 24 July 2026), a vendor | No data shown | Vendor claim, no data |
| Compaction hurts cache and operator corrections | Microsoft CompactionBench preprint, 13.5 million Copilot sessions; LangWatch | Large; one engineer | Not Gemini; no handoff measure |

The studies do not test your model, and I do not know which model you use. Not found anywhere: a handoff-versus-compaction comparison, a screenshot-check measure, a skill-trigger accuracy measure.

**Edits to your files, in order**
1. Tomorrow: move `--changed` into the run_tests schema; delete the user-file line after one run.
2. Rewrite the test rules as the single judgment cue in item 1–2.
3. Keep the push and deploy rule; add a permission deny for those commands.
4. Send me the user file, project file and tool definitions, and I will give line-by-line verdicts.
5. Send ten recent tasks with pass checks, so the test can start.
