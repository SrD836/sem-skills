Always loaded: 12,000 tokens = 1.2 % of 1,000,000. 3 of 9 items are cut or moved, 4 are tested first.

**Short answers**
- **Adopt tomorrow:** state tool rules once, resolve your test-rule conflict, and write a handoff file at each phase change.
- **Test first:** the compaction threshold. Your own logs already show a 50 % productive share at 150,000, so it is the biggest lever you have.
- **Compaction threshold:** neither 150,000 nor 500,000. My estimate favours about 250,000 (details in section 5).
- **Handoff file vs compaction:** use handoff at phase changes and keep compaction as the fallback. No study compares the two.

## 1. Budget
| Layer | Tokens (estimate) | Share of window |
|---|---|---|
| User rules file | 2,400 | 0.24 % |
| Project file | 1,000 | 0.10 % |
| Tool definitions | 8,600 | 0.86 % |

Total always loaded: 12,000 tokens = 1.2 % of 1,000,000 (2,400 + 1,000 + 8,600 = 12,000).

Re-sent on every request: 12,000 tokens, so 12,000 × 100 = 1,200,000 tokens over 100 steps. Tool definitions are 72 % of that. Cached input is cheaper, but only while the prefix is unchanged. Tool outputs are not in your numbers, and they are often the biggest line, so check them.

## 2. Items
I haven't seen the text of your files, so the verdicts on whole layers are provisional.

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User | "NEVER modify tests" | MOVE | It is a limit, so enforce it with a hook or permission on test paths, plus a judgment cue | Draft hook for you to approve | Restore the line |
| 2 | User | "ALWAYS run suite, fix any failing test" | MOVE | It clashes with #1 (see section 3) | Test plan, task type "failing test" | Restore the line |
| 3 | User | `--changed` repeated | CUT | The schema already says it | Zero-risk duplicate | Re-add |
| 4 | Tool | `run_tests` says `--changed` | KEEP | One complete copy, where the model meets it | None needed | None |
| 5 | Tool | 8,600 tokens of definitions | TEST | Largest layer; look for overlap, prose enums and rarely used tools to defer | Run `tool_lint.py`, then remove one change at a time | Keep the original JSON |
| 6 | User | Other strict rules (rest of the 2,400) | TEST | Strict "always/never" rules are the habit the post targets | 10 tasks × 3 runs | Keep the original file |
| 7 | Project | 1,000-token file | KEEP | Keep the gotchas the code can't show; cut trees and dated logs if present | Inspect the file | Copy |
| 8 | Session | Compaction at 150,000 | TEST | See section 5 | Your logs | Revert the setting |
| 9 | Habit | Screenshot as spec and check | TEST | Cheap to try for UI work; no published measurement of the gain | UI tasks only | Stop doing it |

The savings from #3 are a handful of tokens. The gain is removing a duplicate, not size.

## 3. Conflicts
- **"NEVER modify tests" vs "ALWAYS ... fix any failing test."** Both are in your user file. A failing test can only be fixed by editing code or editing the test, so the model has to resolve the clash on every failure and may follow the older rule over your request.
  - **Survivor:** the ban, because it protects something. Enforce it with a hook on test paths (a draft for you to approve).
  - **Loser, rewritten as a cue:** "Run the suite after changes. Fix failures by fixing the code. If you think a test is wrong, stop and ask me before editing it."
- **`--changed` in two places.** Keep the tool-schema copy and delete the user-file copy. Don't leave both.

## 4. Test plan
- **Tasks:** 10 real tasks from your last month, including at least 2 that hit a failing test.
- **Runs:** 3 per variant.
- **Variants:** `full`, then one variant per cut (#3, #6, each tool-definition change), then all cuts together.
- **Pass check, fixed beforehand:** the suite passes, no test file changed without asking, and you record tokens and steps.
- **Decision rule:** a cut stays if passes don't fall and tokens don't rise.
- **Limit:** a sign test needs 6 discordant pairs with no reverse pair to detect a loss. With 10 tasks, "no loss detected" is the best result you can get.
- Never test removal of the approval, secrets or destructive-command limits.

## 5. Handoff and compaction
**Arithmetic.** It uses your S = 60,000, D = 1,500 and P = 30. Steps per cycle N = (T − S) / D, and productive share = (N − P) / N. Cost is my estimate: input tokens read per productive step, with context averaging (S + T) / 2, uncached.

| Threshold T | N | Productive share | Cost per productive step |
|---|---|---|---|
| 150,000 | 60 | 50 % | ~210,000 |
| 200,000 | 93.3 | 68 % | ~192,000 |
| 250,000 | 126.7 | 76 % | ~203,000 |
| 300,000 | 160 | 81 % | ~221,000 |
| 500,000 | 293.3 | 90 % | ~312,000 |

- **150,000:** half your steps are spent rebuilding state.
- **500,000:** it has the best productive share, but about 50 % more tokens read per productive step than at 150,000.
- **200,000 to 250,000:** the cost minimum is near 200,000, and 250,000 is within about 3 % of it with a better productive share. I would try 250,000.
- **Cross-check:** LangWatch (one engineer, 873 compactions) measured P = 28 and found a cost-optimal threshold of 220,000 to 240,000, with an operating range of 250,000 to 450,000. That fits your P = 30. The post's 500,000 fits a much higher P (LangWatch found 500,000 at P = 113).
- **Not known:** this model ignores caching and any quality loss at long context. A compaction also leaves a cold cache. Log both before trusting the result.

**Handoff file.** Write one at each change of phase and start the next session from it. It must contain:
- the goal
- verified decisions, each with how it was verified
- exact file paths
- open questions
- the next step

Write it from the repo state, not from memory, and check it with `handoff_check.py`.

**Is it better than compaction?** Unknown. No study found compares them. A new session from a handoff also starts with a cold cache. What is measured is that compaction mid-task hurts: Microsoft's CompactionBench preprint reports a median cache hit rate of 99.0 % before and 27.0 % after, and LangWatch reports operator corrections rising from 17.7 % to 41.9 % in the five steps after one. Measure your own P after a handoff. If it is below 30, handoff wins.

## 6. Review
- **Owner:** you.
- **Re-test:** 4 January 2027, and again whenever the model changes.
- **Edit between sessions only:** changing rules mid-session invalidates the cache.
- **Reviewer:** have `semoccam-reviewer` check this sheet, on a different model if you can.

## 7. Claims and limits
| Claim in the post | Status |
|---|---|
| Remove strict rules | Partly supported. Your own #1/#2 conflict is a real case, but there is no measurement, so test it. Safety limits stay. |
| State tool rules once | Supported in principle. Vendor docs say clear tool descriptions matter most. Say it once and complete. |
| Load skills only when needed | Supported as a mechanism. Only name and description load at startup. Your files are small, so the gain is small. |
| Screenshots as spec and check | Not found. No published test of the gain. |
| Handoff instead of compacting | Partly supported. The cost of compaction is measured, but no study compares handoff files with it. |
| Compact at about 500,000 | Unsupported for you. The post shows no measurements, and the one engineer's data I know of puts it at 250,000 to 450,000 for a P near yours. |

The author is an employee of the lab that sells the model, so their post is an interested party's claim. The same applies to me, since a vendor made me, and to the vendors cited above. Token counts are estimates (characters / 4).

**What I could not see:** the text of your files, your tool outputs, your tasks and your cache behaviour. I did the arithmetic by hand. No scripts were run.
