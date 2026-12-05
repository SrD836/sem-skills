Always loaded: 18,100 tokens = 1.8 % of 1,000,000. 10 of 19 items are cut or moved and 5 are tested first. Don't delete everything the post says. Its claims are untested on your setup, and two of your rules protect against real harm. I did this arithmetic by hand and ran none of the plugin's scripts.

## 1. Budget
| Layer | Tokens (estimate) |
|---|---|
| User rules file | 1,900 |
| AGENTS.md | 3,400 |
| System prompt | 2,100 |
| 31 tool definitions | 9,800 |
| 9 skills (names and descriptions) | 900 |

Total always loaded: 18,100 tokens = 1.8 % of 1,000,000 (1,900 + 3,400 + 2,100 + 9,800 + 900 = 18,100).

Those 18,100 tokens are re-sent on every request, so a 100-step session re-sends 1,810,000 tokens. A single test run (38,000 tokens) is about 2.1 times the whole stack (my estimate). The largest cost is that output, not the rules.

## 2. Items
| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User | "NEVER add comments" | MOVE | Contradicts #2. Becomes one cue: "match the surrounding code's comment density; docstrings on public functions." | All-cuts run | Keep the old file |
| 2 | User | "ALWAYS docstring every public function" | MOVE | Merged into #1 | Same | Same |
| 3 | User | Never push, deploy or delete a branch without asking | KEEP | Safety limit. It costs about 0.1 % of the stack (my estimate, at most about 40 tokens of 18,100). Also enforce it with a permission setting or hook. | Task in the test set | n/a |
| 4 | User | Do not print secrets or .env | KEEP | Safety limit. Also add a deny rule on reading .env. | Test task | n/a |
| 5 | User | "Always call edit_file on small sections" | TEST | Written twice (also in #10). Keep one copy and test whether the new model needs it. | Variant without it | Restore line |
| 6 | User | 14 dated lines | CUT | This is a log. Check each against the repo first. A still-true fact such as the staging host moves to the AGENTS.md gotchas. | Verify by hand | Copy |
| 7 | AGENTS.md | Directory tree (1,600) | CUT | The model can list the files itself. ETH Zurich found repository overviews did not help (4 agent and model pairs, none on your model). | All-cuts run | Copy |
| 8 | AGENTS.md | 22 dated log lines (900) | CUT | Same as #6. | Same | Copy |
| 9 | AGENTS.md | Summary and gotchas (900) | KEEP | `make test-local` and "all shared types in one file" are not inferable from the code. Add a task that fails without them. | Test task | n/a |
| 10 | System | edit_file rule repeated | CUT | Duplicate of #5. | Part of #5 | Copy |
| 11 | System | "Always call update_plan before editing" | TEST | The new model may plan unprompted. | Variant without it | Restore line |
| 12 | System | "keep one step in_progress" | CUT | Already in the update_plan description. Keep it there and enforce it by rejecting invalid plans in code. | Plan-validity check | Copy |
| 13 | Tools | update_plan status as prose | MOVE | Make it an enum: pending, in_progress, done. | Schema rejects other values | Old schema |
| 14 | Tools | search_code, grep_search, find_files | TEST | Merge into one if descriptions overlap by 60 % or more. | Check logs for use, then variant | Old schema |
| 15 | Tools | 12 few-shot examples (about 1,800 tokens, my estimate) | TEST | Remove one tool's examples at a time. Anthropic still documents examples as useful, so this is a test and not a rule. | Per-tool variants | Examples file |
| 16 | Tools | Other 28 tools | TEST | Check usage logs. Defer rarely used ones (a deploy tool is rare but not useless). | Logs | Old list |
| 17 | Skills | 8 small skills and descriptions | KEEP | Cheap, and the bodies load only on use. | n/a | n/a |
| 18 | Skills | api-review body (7,400 tokens, 640 lines) | MOVE | Over the 5,000-token and 500-line limits of the Agent Skills spec. Split it into linked files. | Run an api-review task before and after | Copy |
| 19 | Outputs | 38,000-token test output | MOVE | Write it to a file and return the path plus the last lines. Do this first, since it is the biggest item. | A failing-test task still gets fixed | Old wrapper |

## 3. Conflicts
- **Comments vs docstrings.** Both are in the user file. The docstring rule survives and the ban becomes the judgment cue (#1, #2).
- **"Always" against "always".** "Always call update_plan before editing" and "Always edit small sections" can pile up on trivial edits. Resolve it with a judgment cue: "skip the plan for a one-line change". Test it as #11.
- **Stale dated lines.** They may contradict the repo today (the 2026-03-02 staging line is 9 months old). Verify them before moving any.

## 4. Test plan
- **Tasks:** 10 real tasks from the last month. Include ones that reproduce: a push request, a .env read, the test command, the shared-types file and api-review.
- **Variants:** full stack, one variant per TEST item, then all cuts together.
- **Runs:** 3 per variant. Record pass, tokens and steps in results.csv, then run `ablate_report.py`.
- **Pass check:** fixed before the run (tests, a script or a rubric).
- **Decision rule:** a cut stays if passes do not fall and tokens do not rise.
- **What a clean run means:** with 10 tasks the sign test needs 6 changed pairs to show a loss, so a clean result means only "no loss detected".
- **Never test:** removing #3 or #4.
- **Fallback model:** if the old model stays in rotation, run the same plan on it.

## 5. Handoff and compaction
- **Handoff file:** write one at each phase change. It holds the goal, decisions with how each was verified, exact paths, open questions and the next step. Check it with `handoff_check.py`.
- **Why avoid compaction mid-task:**
  - In Microsoft's CompactionBench preprint (13.5 million Copilot sessions), the median cache hit rate fell from 99.0 % to 27.0 % after a compaction.
  - A median compaction removed 72.9 % of the prompt.
  - LangWatch (one engineer, 873 compactions) saw operator corrections rise to 41.9 %, against 17.7 % at baseline.
- **Formula:** steps per cycle N = (T - S) / D, and productive share = (N - P) / N. S is the tokens after compaction, D the growth per step, T the threshold and P the steps lost re-reading.
- **Unknown:** you gave none of S, D or P, so I set no threshold. LangWatch's 250,000 to 450,000 range is one engineer on another model. Log your own numbers first.
- **Also unknown:** I found no study comparing handoff files with compaction, and a handoff costs a re-read too.

## 6. Review
- **Reviewer:** run `semoccam-reviewer` on this sheet, ideally on a different model. It has not been run yet.
- **Re-test:** 4 March 2027, and whenever the model changes.
- **Owner:** one named person of the six (not yet assigned).
- **Cache:** edit the files between sessions, not during one.

## 7. Claims and limits
| Claim | Source | Limit | Who benefits |
|---|---|---|---|
| "Delete almost every file and rule, drop examples, stop compacting" | A vendor engineer's post | Shows no results | The vendor sells the model. If it is Anthropic, that is also my maker, so I treat it the same way. |
| "Over 80 % of the prompt removed, no measurable loss" | Anthropic (Shihipar, 24 Jul 2026), for the Claude Code prompt | Two models, no data shown, and not your setup or your tasks | The vendor |
| Context files do not help | ETH Zurich and LogicStar.ai | Model-written files changed the pass rate by -0.5 % and -2 % (not significant) and cost 20 % and 23 % more. Developer-written files gave +2.4 % (not significant) at up to 19 % more cost. | None |

This supports cutting the tree and the logs. It does not support cutting your gotchas or safety rules. None of these studies tested your new model on your tasks.

**Not seen:** your real tasks, your usage logs, the actual files and which model you are moving to.

**First step:** run #19, which has no behaviour risk and removes the largest cost.
