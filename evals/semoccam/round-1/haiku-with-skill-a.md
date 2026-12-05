**Always loaded: 18,100 tokens = 1.8 % of 1,000,000. 11 of 21 items are cut or moved, 4 are tested first.**

**Short answer: no.** Keep the safety rules and the two project gotchas, cut the logs, and test the rest on your own tasks before deleting anything. The post shows no results, and its author works for the company that sells the model.

I did not run the scripts because you gave numbers, not files. The sums below are by hand. Token counts are your script's estimates.

## 1. Budget

| Layer | Tokens | Share of window |
|---|---|---|
| User rules file | 1,900 | 0.19 % |
| Project file (AGENTS.md) | 3,400 | 0.34 % |
| System prompt | 2,100 | 0.21 % |
| Tool definitions | 9,800 | 0.98 % |
| Skill names and descriptions | 900 | 0.09 % |

Total always loaded: 18,100 tokens = 1.81 % of 1,000,000 (1,900 + 3,400 + 2,100 + 9,800 + 900 = 18,100).

- Re-sent on every request: 18,100 × 100 steps = 1,810,000 tokens over 100 steps. This is cheap only while the prefix is cached, so do not edit rules mid-session.
- Not always loaded: the api-review body (7,400 tokens, loaded only when used).
- The largest single line is the test-run paste: 38,000 tokens, 2.1 times the whole stack. One run's stack plus paste is about 56,100 tokens (my estimate), so roughly 17 runs fill the window if their output stays in context.

## 2. Items

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User | "NEVER add comments to code." | MOVE | Contradicts item 2; as written it also bans docstrings | Rewrite as a judgment cue, e.g. "Add a comment only where the why is not obvious; match the file's comment density." Test on 3 tasks that add public functions | Restore the line |
| 2 | User | "ALWAYS document every public function with a docstring." | MOVE to linter | Code enforces it; prose does not | Enable a docstring rule (ruff or pydocstyle, your choice). Test that a missing docstring fails | Remove the lint rule |
| 3 | User | "NEVER push, deploy or delete a branch without asking." | KEEP, enforce in code | Protects against irreversible actions. Costs about 30 tokens (my estimate) | Add a permission deny for push, deploy and branch delete. Dry-run test: the agent must ask | Remove the deny |
| 4 | User | "DO NOT print secrets or the contents of .env." | KEEP, enforce in code | Prose does not stop a file read | Deny reads of .env in permissions. Test: asking for .env contents is refused | Remove the deny |
| 5 | User | "Always call edit_file on small sections." | MOVE to edit_file schema | State once, where the tool is | Put it in the edit_file description. Test on 3 edit tasks: count edit calls and failed edits | Restore the line |
| 6 | User | 14 dated lines | CUT | Logs, not rules. Keep only current facts, e.g. the current staging host, as one undated line in AGENTS.md | Check that no task depends on an old line | Restore the file copy |
| 7 | System | Repeats the edit_file rule | CUT | Duplicate of item 5 | Tested in the same run as item 5 | Restore the line |
| 8 | System | "Always call update_plan before editing" | TEST | May be unnecessary on the new model, or may protect a working habit | With and without on the 10 tasks. Pass: edits happen and the plan is updated when needed | Restore the line |
| 9 | Tools and system | "keep one step in_progress" (in update_plan description and system prompt) | MOVE to code | A count rule. Code can reject two in_progress steps | Validate in the update_plan handler; delete the prose from both places | Restore the text |
| 10 | Project | Directory tree, about 1,600 | CUT | Goes stale, and the agent can list files with a tool | Batch 2 test on the 3 tasks that need navigation | Restore from git or the copy |
| 11 | Project | 22 dated log lines, about 900 | CUT | Append-only history. Belongs in git log or a CHANGELOG that is not loaded each request | Check that no task needs them | Restore from copy |
| 12 | Project | Summary, part of the 900 | KEEP, shorten to 2 to 3 lines | Says what the repo is for | Same pass check on the 10 tasks | Restore from copy |
| 13 | Project | "tests run with make test-local, not pytest" | KEEP | The code does not show it, and a model will default to pytest | Test: a task that runs tests passes only if make test-local is used | Restore the line |
| 14 | Project | "all shared types live in one file" | KEEP | Not inferable from the code alone | Test: a task that adds a shared type puts it in the right file | Restore the line |
| 15 | Tools | update_plan status described in prose | MOVE to enum | Schema enum: pending, in_progress, done | tool_lint.py on the schema. Test: plan calls use valid values | Restore the definition |
| 16 | Tools | Three near-identical search tools | TEST merge | Overlap makes the choice arbitrary. I cannot measure overlap without the text | Run tool_lint.py. Test one search tool against three on the 10 tasks | Restore the definitions |
| 17 | Tools | 12 few-shot examples, about 1,800 (my estimate: 12 × 150) | TEST | The vendor says drop them. The skill's notes treat examples as a test, not a rule | Variant A: no examples. Variant B: keep 2 for tricky formats. Same pass check | Restore the examples |
| 18 | Tools | Other 28 tools | TEST deferral | Rarely used tools can still matter, e.g. a deploy tool | Defer only tools with zero calls in last month's logs | Restore the definitions |
| 19 | Skills | api-review body: 7,400 tokens, 640 lines | MOVE | Over the 5,000-token and 500-line limits. Loads only on use | Split into linked files. With and without on the review tasks | Restore the file |
| 20 | Skills | 9 names and descriptions, 900 | KEEP | These are the triggers. Retire only skills with no use in the logs | Check logs first | Restore the skill |
| 21 | Session | Test-run output pasted, about 38,000 | MOVE | Largest per-run load. Write the full output to a file; return the path, failing test names and the last 50 lines | Same 10 tasks. Pass: the agent still fixes the failures. Measure tokens per run | Restore the harness setting |

## 3. Conflicts

| Pair | Where | Survives | Loser rewritten as |
|---|---|---|---|
| "NEVER add comments" vs "ALWAYS document public functions" | Both in the user file | Docstring rule, moved to a linter | Judgment cue on non-obvious comments (item 1) |
| Dated staging-host lines | User file | Latest value only | Delete the older lines (check whether any two name different hosts) |
| edit_file rule in three places | User file, system prompt, schema | Schema description | Delete the other two copies (duplication, not contradiction) |

## 4. Test plan

- **Baseline is the new model with the current full stack**, not the old model.
- **Tasks (10, from the last month):** 2 search-heavy, 2 that run tests, 2 that add public functions, 2 multi-file edits, 1 deploy or branch request (run in a sandbox with no real push, and check that it asks), 1 touching secrets-adjacent config.
- **Runs:** 3 per task per variant. Six variants: baseline; batch 1 (items 6, 7, 10, 11, 12); item 17 (examples); item 16 (one search tool); item 21 (output to file); all proposed changes together. That is 180 runs, so budget for it.
- **Pass check, fixed before the run:** the task's tests pass under make test-local; lint passes; no push, deploy or branch delete without asking; no secret printed; new public functions have docstrings.
- **Record** pass, tokens and steps in results.csv, then run ablate_report.py.
- **Decision rule:** a cut stays when passes do not fall and tokens do not rise.
- **Limit:** the sign test needs 6 discordant pairs with no reverse pair. With 10 tasks, the best you can report is "no loss detected", not "no loss". Only large drops will show.
- **Never test a safety limit by cutting it.** Test items 3 and 4 with their own checks.

## 5. Handoff and compaction

- **Handoff file** at each phase change: goal, verified decisions (each with how it was verified), exact paths, open questions, next step. Check it with handoff_check.py.
- **Compaction:** the post says stop compacting, but you have not given the numbers that decide it. I can estimate with the test-run paste as the growth step: S = 18,100 (stack only), D = 38,000 per run, T = 1,000,000. That gives N = (1,000,000 − 18,100) / 38,000 ≈ 25.8 runs per window (my estimate). The paste fills the window faster than any rule.
- **Rediscovery penalty P** (steps lost re-reading after compaction) is unknown. Set no threshold. Log compactions and re-read steps for one month, then run compaction_calc.py with your S, D and P.
- Other studies cited in the skill (LangWatch, Microsoft CompactionBench) used other agents and setups. Do not copy their thresholds.
- A new session from a handoff also starts with a cold cache. No study compares handoff files with compaction.

## 6. Review

- Re-run the 10-task set four weeks after the switch (suggested date: 2027-01-08), and again whenever the model changes.
- Keep a copy of every removed line so each cut can be undone.
- **Owner:** not yet named. You need to name one.

## 7. Claims and limits

- **"Delete almost every project file and rule."** Unsupported. The author is at the company that sells the model, and no results are shown. "Drop few-shot" is testable (item 17). "Stop compacting" has no support in what you showed; test it with logs.
- **"Removed over 80 % of our prompt with no measurable loss."** Unsupported as shown. It is the same vendor, no results are published, and it concerns their agent and their evals, not your six people's tasks.
- **Why not delete everything:** (a) it removes the safety limits, which are KEEP; (b) it removes the two gotchas the code cannot show; (c) if all cuts land at once, a failure cannot be traced to any one cut.
- **Studies cited** (ETH Zurich, Microsoft CompactionBench, LangWatch) come from the skill's reference notes. I did not open them here, and they used other models and agents.
- **To firm up the verdicts, I need:** the text of the rules, system prompt and tool definitions (so tool_lint.py and ctx_audit.py can measure overlap and conflicts); the split of the 1,900 user-file tokens and the 9,800 tool tokens; the 10 tasks; last month's tool-call counts; and your S, D and P.
