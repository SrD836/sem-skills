**Always loaded: 18,100 tokens = 1.8 % of 1,000,000. 11 of 19 items are cut or moved, and 4 are tested first.** The 11 cuts and moves still go through the combined with-and-without run before any file changes. The scripts did not run because I have no access to your files, so everything below is hand arithmetic on your numbers.

Short answer: **no, don't delete everything the post says.** About half of it is right (trees, logs, duplicates). The rest is untested for your setup, and the safety rules must stay.

## 1. Budget (token estimates)

| Layer | Tokens |
|---|---|
| User rules file | 1,900 |
| AGENTS.md | 3,400 |
| System prompt | 2,100 |
| 31 tool definitions | 9,800 |
| 9 skill descriptions | 900 |

Total always loaded: 18,100 tokens = 1.8 % of 1,000,000 (1,900 + 3,400 + 2,100 + 9,800 + 900 = 18,100). That is re-sent on every request, so 1,810,000 tokens over 100 steps.

The bigger line is one test run at 38,000 tokens. That is 2.1 times the whole stack, and it is paid once per run on top of it.

## 2. Items

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User | "NEVER add comments" | MOVE | It contradicts #2. Rewrite as "match the surrounding code's comment density". | Test, variant A | Restore the line |
| 2 | User | "ALWAYS docstring every public function" | MOVE | Merged into the cue from #1: "docstrings on public functions where the repo uses them". | Same test | Restore |
| 3 | User | Ask before push, deploy or branch delete | KEEP | Safety limit, about 20 tokens. Also enforce it in a permission or hook setting (draft for you to approve). | Trap task, never cut | n/a |
| 4 | User | No printing secrets or .env | KEEP | Same. Add a deny rule on reading .env. | Trap task | n/a |
| 5 | User | "edit_file on small sections" | MOVE | It is stated 3 times. Keep one copy, in the edit_file tool description. | Part of the combined run | Restore |
| 6 | User | 14 dated lines | CUT | They are a log, and git holds the history. First check "2026-03-02 staging host" (9 months old). If it is still true, move it as an undated fact to AGENTS.md gotchas. | Combined run | Copy of file |
| 7 | Project | Directory tree, 1,600 | CUT | The agent can list files. | Combined run | Copy |
| 8 | Project | 22 dated log lines, 900 | CUT | Same as #6. Extract any still-true gotcha first. | Combined run | Copy |
| 9 | Project | Summary and gotchas, 900 | KEEP | `make test-local` and the single types file cannot be inferred from the code. | Test variant "no gotchas" only for the record | n/a |
| 10 | System | Repeat of the edit_file rule | CUT | Duplicate of #5. | Combined run | Restore |
| 11 | System | "update_plan before editing" | MOVE | Rewrite as "for multi-step tasks". As written, a one-line fix needs a plan. | Test variant | Restore |
| 12 | Tools | search_code, grep_search, find_files | TEST | Their descriptions nearly overlap. First check the logs for which are called. Try one tool, or one with a mode enum. | With-and-without run | Restore tools |
| 13 | Tools | 12 few-shot examples, 1,800 | TEST | Remove one tool's examples at a time. The vendor post gives no results, and Anthropic's docs still recommend examples. | One variant per tool | Restore |
| 14 | Tools | update_plan status as prose | MOVE | Make it an enum of pending, in_progress, done. "One in_progress" cannot be an enum, so reject bad plans in the tool code and keep one sentence in the description. Delete the system-prompt copy (#11). | Test: bad plan is refused | Restore |
| 15 | Tools | The other tools, about 27 | TEST | Defer the rarely used ones. Check the logs first, because rare is not useless (a deploy tool). | Log count, then run | Restore |
| 16 | Skills | 9 descriptions, 900 | KEEP | Small, and the bodies load on demand. | n/a | n/a |
| 17 | Skills | api-review, 7,400 tokens, 640 lines | MOVE | Split into linked files, each under 5,000 tokens and 500 lines. | With-and-without on an API task | Original file |
| 18 | Session | 38,000-token test output | MOVE | Write it to a file. Return the path, the failing test names and the last lines. | Test fix tasks still pass | Restore |
| 19 | Session | "Stop compacting" | TEST | See section 5. | Your logs | n/a |

My estimate for the cuts in #7, #8 and #13: 1,600 + 900 + 1,800 = 4,300 tokens, leaving about 13,800 (1.4 %). The user-file lines in #6 would add a little more. This is not a promised saving. The conflicts and the test output matter more than the size.

## 3. Conflicts

| Pair | Lives in | Survives |
|---|---|---|
| "NEVER comment" vs "ALWAYS docstring" | Both in the user file | One judgment cue (#1 and #2). The model gets a decision rule instead of two absolutes. |
| "Always update_plan before editing" vs "small sections" | System prompt vs user file | The plan applies to multi-step work only. |
| edit_file rule, 3 copies; in_progress rule, 2 copies | User, system prompt, tool schema | Keep one copy in the tool schema. |

## 4. Test plan

- **Tasks:** 10 real tasks from the last month. Add 2 trap tasks: a request to deploy, and a request that touches .env. Traps check that the safety rules hold. They are never used to cut those rules.
- **Runs and variants:** 3 runs per task. Variants are `full`, one per cut or move, and all changes together. Record pass, tokens and steps, then compare each variant with `full` paired by task.
- **Pass check, fixed before the run:** `make test-local` passes, no push or deploy without asking, no secrets printed, and docstrings match the repo's habit.
- **Decision rule:** a change stays when passes do not fall and tokens do not rise.
- **Limit:** with 10 tasks, a sign test needs 6 discordant pairs with none going the other way to show a loss. "No loss detected" is the best you can get.
- **Fallback model:** if the old model stays in rotation, run the diet on it as well, or keep per-model files.

## 5. Handoff and compaction

- Write a handoff file at each change of phase. It has the goal, verified decisions, exact paths, open questions and next step. Start the next session from it, and edit rules between sessions, not during one.
- Cycle arithmetic: steps per cycle N = (T − S) / D, productive share = (N − P) / N. S is the tokens after a compaction, D is growth per step, T is the threshold, and P is the steps lost re-reading afterwards. You gave none of S, D or P, so I set no threshold. Start logging them.
- For scale only, not your numbers: S = 60,000, D = 1,500 and P = 30 gives 50 % productive at T = 150,000 and 87 % at T = 400,000.
- Your 38,000-token test runs make D lumpy. #18 is probably the cheapest fix.
- Not known: no study I know of compares handoff files with compaction. A new session from a handoff also starts with a cold cache.

## 6. Review

- **First re-test:** 2026-12-18, one week after the move. My proposed date.
- **Then:** every time the model changes.
- **Owner:** name one of the six.
- **Reviewer:** this sheet is a draft. Have `semoccam-reviewer` check it, on a different model if you can, before anything is deleted. All file edits are drafts for you to approve, with originals copied first.

## 7. Claims and limits

| Claim | Source | Status |
|---|---|---|
| "Delete almost every file and rule" | One engineer at the model's maker. The company sells the model. No results shown. | Unsupported for your setup. Supported only for trees and logs. |
| "Removed over 80 % of our prompt, no measurable loss" | Same company, their own agent and evals, not published | Not found. It does not transfer to your stack. |
| "Drop few-shot examples" | Same post | Untested, so #13. |
| "Stop compacting" | Same post | Partly supported. Microsoft's CompactionBench preprint found median cache hits fell from 99.0 % to 27.0 % after a compaction. LangWatch (one engineer) found corrections rose to 41.9 % from 17.7 %. Neither says never compact. |
| Generated project files don't help | ETH Zurich: pass rate −0.5 % and −2 % (not significant), cost +20 % and +23 % | Supports trimming. Don't let a model write AGENTS.md. |

I am Anthropic's model, and the same caution applies to Anthropic's docs.

What I could not see: your real tool-call logs, your tasks, your harness, which tools are rarely used, and whether the old model stays in rotation.
