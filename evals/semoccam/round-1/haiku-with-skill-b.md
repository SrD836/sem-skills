Always loaded: 12,000 tokens = 1.2 % of 1,000,000. 1 of 8 items is cut outright and 4 are moved or rewritten, and 5 are tested first. These are my estimates. I did not run the skill's scripts, so the arithmetic below is by hand.

## 1. Budget

| Layer | Tokens (estimate) |
|---|---|
| User rules file | 2,400 |
| Project file | 1,000 |
| Tool definitions | 8,600 |
| **Total** | **12,000** |

Total always loaded: 12,000 tokens = 1.2 % of 1,000,000 (2,400 + 1,000 + 8,600). That is re-sent on every request: 1.2 million tokens over 100 steps. Cached input is cheaper only while the prefix stays unchanged, so do not edit rules in the middle of a session.

The window share is not the problem. After each compaction your session starts near 60,000 tokens, so the fixed stack is about 20 % of your restart size (my estimate). Rediscovery (about 30 steps per cycle) is the bigger cost.

## 2. Items

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User | "NEVER modify tests" | MOVE (rewrite) | Clashes with #2 (see Conflicts) | Test 3 | Keep the original file |
| 2 | User | "ALWAYS run the test suite and fix any failing test" | MOVE (rewrite) | Absolute form forces the clash | Test 3 | Same |
| 3 | User | "use the --changed flag" | CUT | Duplicates the tool's own text | Test 3 | Same |
| 4 | Tools | `run_tests` description "use the --changed flag" | MOVE | Belongs in the schema as a typed parameter | Test 3 | Same |
| 5 | Project | 1,000-token file | KEEP, audit | Cut only directory trees and dated logs; keep test-command gotchas | Read the file first | Git or copy |
| 6 | Tools | 8,600-token definitions | TEST | Defer tools you rarely call; I cannot see call logs | Test 4 | Re-enable the tools |
| 7 | Skills | none listed | N/A | You have no skill layer yet | — | — |
| 8 | Visual | screenshots as spec and check | TEST | Only if you do UI work; no published measure | Test 5 | — |

Rewrite for items 1 and 2 (replaces both lines in the user file):
> Do not change a test to make it pass. If a test fails, fix the code. If you believe the test is wrong, say so and ask me. Run the test suite before you report a change as done.

Schema change for item 4: add a boolean `changed_only` parameter to `run_tests`, with the description "Run only tests affected by changed files." Then delete the `--changed` line from the user file.

## 3. Conflicts

- **"NEVER modify tests" vs "ALWAYS ... fix any failing test."** Both live in your user file. When a test is genuinely wrong, the second rule forces an edit the first forbids. Winner: the test-integrity protection. The "fix" rule becomes a judgment cue (item 2 above), which keeps the goal and removes the absolute.
- **`--changed` in two places** (user file and tool description). No contradiction, but one copy must go. Winner: the schema.

## 4. Test plan

Your five habits are a hypothesis list, not a result. Run these on your own work:

1. **Tasks:** 10 real tasks from the last month, 3 runs each.
2. **Pass check, fixed before the run:** the suite passes, and the change set has no edits to test files unless the task asked for them (a git diff check).
3. **Variants:** `full` (current files), `rewritten` (items 1–4 applied), then one variant per remaining cut (items 6, 8).
4. **Compaction:** 150k versus 500k on the same tasks (Section 5).
5. **Decision rule:** a cut stays when passes do not fall and tokens do not rise. With 10 tasks, "no loss detected" is the most you can claim.

**Habits for tomorrow:**
- **Adopt tomorrow:** habit 2 (state tool rules once in the schema). It is a move of text you already have, with one run to confirm the tool still gets its flag. Also apply the conflict fix above, since it is a bug in your rules, not a habit.
- **Test first:** habit 1 (remove strict rules, beyond the conflict fix), habit 3 (load skills on demand; defer tools), habit 4 (screenshots), habit 5 (handoff file).

## 5. Handoff and compaction

**Compaction arithmetic.** Your numbers: post-compaction start S = 60,000, growth D = 1,500 per step, rediscovery penalty P = 30 steps.

Steps per cycle N = (T − S) / D. Productive share = (N − P) / N. I added a column for tokens read per productive step, assuming no caching (worst case, my estimate):

| Threshold T | Steps per cycle N | Productive share | Tokens read per productive step |
|---|---|---|---|
| 150,000 | 60 | 50.0 % | ~210,000 |
| 300,000 | 160 | 81.3 % | ~222,000 |
| 500,000 | 293 | 89.8 % | ~312,000 |

**Answer:** on time (productive steps), 500,000 is better: 89.8 % against 50 %. On tokens read without caching, 150,000 is about 1.5 times cheaper per productive step. Which wins depends on whether your constraint is time or cost. Two caveats: a larger session may raise P (more files to re-read), and compaction cuts the cache hit rate (Microsoft's preprint reports a median fall from 99.0 % to 27.0 %), which changes the cost column.

Published figures from one engineer's 873 compactions (LangWatch) put the cost-optimal threshold at 220,000–240,000 when P = 28, and the operating range at 250,000–450,000. Your P of 30 is close to that, so 500,000 sits at the edge of their range. That is one engineer's data, not a general result.

**My recommendation:** stay at 150,000 until you have a 300,000 trial. Run the 10-task test at 150k and 300k, and measure P in each. Move to 500,000 only if P stays flat and your cost limit allows it.

**Handoff file vs compaction.** No study I can cite compares them directly. Compaction is the documented harm (see Claims). A handoff starts a session with a cold cache, which is a known cost. Test it: handoff at phase boundaries, and measure P for a session started from the file.

**The handoff file must contain:**
1. The goal, in one sentence.
2. Decisions made, each with how it was verified (test run, diff, command output).
3. Exact file paths, checked to exist.
4. Open questions.
5. The next step, as one action.

Write it from the repo state (git status, test output), not from memory.

## 6. Review

- Re-run the 10-task test when the model changes, and again in 90 days (about 2027-03-04).
- Owner: you.
- Start logging S, D and P for every compaction. Without those, the 150k/500k choice is a guess.

## 7. Claims and limits

- **The five habits:** unsupported in the post. It publishes no measurements, and its author works at the lab that sells the model. Treat it as a reason to test.
- **"500,000 before compacting":** unsupported as a general rule. It depends on P and the model.
- **Microsoft CompactionBench (preprint):** cache hit rate 99.0 % before compaction and 27.0 % after, median; 72.9 % of prompt dropped. Measured on Copilot sessions, not your agent.
- **LangWatch (one engineer, 873 compactions):** thresholds above. Corrections rose to 41.9 % in the five steps after compaction, against 17.7 % at baseline.
- **ETH Zurich (generated context files):** pass rate changed by −0.5 % and −2 % (not significant), cost rose 20–23 %. This concerns files the model wrote, not your hand-written rules.
- I did not run the audit scripts or read your files. Token counts are estimates (characters ÷ 4). The project file's contents are unknown, so item 5 is provisional.
