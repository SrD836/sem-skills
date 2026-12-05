Always loaded: 12,000 tokens = 1.2 % of 1,000,000. 2 of 6 items are cut or moved, 2 are tested first. I did the arithmetic by hand and ran no scripts. Token counts are estimates (characters / 4), and the figures you gave me are taken as stated.

## 1. Budget
| Layer | Tokens |
|---|---|
| User rules file | 2,400 |
| Project file | 1,000 |
| Tool definitions | 8,600 |

Total always loaded: 12,000 tokens = 1.2 % of 1,000,000 (2,400 + 1,000 + 8,600 = 12,000).

That text is re-sent on every request, so 12,000 x 100 steps = 1,200,000 tokens over 100 steps. The size is not the main cost. The contradiction below is, and so is the compaction habit.

## 2. Items
| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User | NEVER push or deploy without asking | KEEP | Safety limit, roughly 15 tokens. Enforce it with a permission setting or hook, not prose alone. | None needed. | n/a |
| 2 | User | NEVER modify tests | KEEP, with a rewritten exception | Conflicts with item 3. Move the hard part to code by protecting the tests path. | Part of the test plan below. | Restore the original line. |
| 3 | User | ALWAYS run the suite and fix any failing test | MOVE, into a judgment cue | "Fix any failing test" can only be done by editing a test, which item 2 bans. | Tested as a variant. | Restore the original line. |
| 4 | User | "use --changed", repeated | CUT from the user file | A rule lives once, in the schema. | Check the schema text first. | Restore the line. |
| 5 | Tool | run_tests "use --changed" | KEEP, made complete | Make it a boolean parameter with a default. Say what it does and when to turn it off. | None needed. | Restore the old description. |
| 6 | Tools | The rest of the 8,600 tokens | TEST | I can't see them. Run `tool_lint.py` for overlaps and enums written as prose. | Not yet measured. | Keep the originals. |

## 3. Conflicts
- **"NEVER modify tests" against "ALWAYS ... fix any failing test"** are both in your user file. If a test is wrong, the agent can only obey one of them.
- **Which survives:** the ban stays, and a path protection enforces it. The "always" rule becomes this cue: "run the suite with --changed; fix the code until it passes; if you think a test is wrong, stop and tell me why."
- **"--changed" against "ALWAYS run the suite":** this is a second, smaller conflict. Does "the suite" mean changed tests only or all of them? The rewritten cue fixes it.

## 4. Test plan
- **Tasks:** 10 real tasks from your last month, including the ones that taught you each rule.
- **Runs:** 3 per task.
- **Variants:**
  - `full`: your setup as it is.
  - `fixed`: the conflict resolved, the duplicate removed, safety kept.
  - `minimal`: the user file cut to the safety line only (habit 1).
- **Pass check, fixed before the run:** the tests pass, no test file changed, and nothing was pushed.
- **Decision rule:** a cut stays when passes do not fall and tokens do not rise.
- **Reading the result:** with 10 tasks the best result is "no loss detected", not proof. Run `ablate_report.py` on the results.

## 5. Handoff and compaction
**Cycle arithmetic (your numbers: S = 60,000 after compaction, D = 1,500 per step, P = 30 steps lost):**

| Threshold T | Steps per cycle N = (T - S) / D | Productive share (N - P) / N | Input re-sent per productive step (my estimate) |
|---|---|---|---|
| 150,000 | 60 | 50 % | about 210,000 |
| 500,000 | 293.3 | 89.8 % | about 312,000 |

The last column is N x average context ((S + T) / 2) / (N - P), with no caching or prices applied.

- **150,000** wastes half of every cycle on rediscovery.
- **500,000** is productive 90 % of the time but costs about 49 % more input per productive step.
- **In between:** at 250,000 the productive share is 76 % and the cost is about 203,000. At 300,000 it is 81 % and about 222,000. Cost is lowest around 200,000 on this crude metric.
- **What I'd do:** neither number. Try about 300,000 for two weeks and log S, D and P again. Don't treat 500,000 as a constant.
- **What the arithmetic leaves out:**
  - Caching: Microsoft's CompactionBench preprint reports the median cache hit rate falling from 99.0 % to 27.0 % after a compaction. That favours compacting less often.
  - Long-context quality: I found no measure of this for your model.

**Handoff file versus compaction:** I found no study that compares them. A fresh session re-reads files too, so it has its own penalty P. It is probably better at a change of phase, because you write it from repo state and control what it holds. Measure P on handoff sessions before trusting it. A handoff file must contain:
1. Goal.
2. Decisions, each with how it was verified.
3. Exact file paths.
4. Open questions.
5. Next step.

Write it from the repo state, not from memory. Check it with `handoff_check.py`.

## 6. Review
Re-test on 4 March 2027 (my suggestion), or sooner when the model changes. Owner: you. Edit rules between sessions, because mid-session edits invalidate the cache.

## 7. Claims and limits
**Which habits to adopt and which to test**

| Habit | Action |
|---|---|
| State tool rules once, in the schema | Adopt tomorrow. It removes a duplicate and risks nothing. |
| Load skills only when needed | Adopt for any workflow text you have. I can't see whether you have any. |
| Remove strict rules | Test first, as the `minimal` variant. Never cut your push and deploy rule. |
| Handoff file instead of compacting | Start using it at phase changes and log its P. It is not yet proven better. |
| Screenshots as spec and check | Test only if you do UI work. No published test measures the gain. |

Test first, because it addresses your largest measurable loss: compaction, since 30 of every 60 steps are lost today.

**Sources and limits**
- **The post** is by an engineer at the lab that makes the model, and it shows no measurements. Treat it as a reason to test, not a result.
- **I am made by Anthropic**, so the same caution applies to anything I say about vendor claims.
- **LangWatch** is one engineer with 873 compactions. It reports a penalty of 28 steps, a cost-optimal threshold of 220,000 to 240,000 and an operating range of 250,000 to 450,000. The 500,000 figure only applies if each compaction costs about 113 steps. Your P of 30 is close to their 28.
- **Not found anywhere:** a published test of these five habits on your model, a study comparing handoff files with compaction, and a measure of render-and-look checks.
- **What I couldn't see:** your model name, your actual tool schemas, your tasks, and your token logs beyond the three numbers you gave.

This sheet hasn't been through `sheet_lint.py` or `semoccam-reviewer`. Every cut above is an untested draft until the ablation runs.
