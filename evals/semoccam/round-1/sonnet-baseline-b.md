# Short answers

- **Adopt tomorrow:** habit 2 (state each tool rule once) and the conflict part of habit 1 (remove the strict rules).
- **Test first:** habit 5, the handoff file, together with a higher compaction threshold. Your logs show this is where the waste is.
- **Threshold:** neither 150,000 nor 500,000. The arithmetic favors about 200,000 now, and 500,000 is the worse of the two on token cost.
- **Fixed budget today:** 12,000 tokens on every request.

The post gives no measurements. I treat its 500,000 figure as a hypothesis to test, not a fact.

## Which habits

| Habit | Verdict |
|---|---|
| 1. Remove strict rules | **Adopt now, but only for the contradictory ones.** Your "NEVER modify tests" and "ALWAYS fix any failing test" rules conflict, so one will be broken every time a test fails. Keep real guardrails, but state them with a reason. |
| 2. Tool rules once, in the schema | **Adopt now.** It's free and reversible. |
| 3. Skills only when needed | **Adopt gradually.** Move rarely used sections of your user file into skills as you find them. |
| 4. Screenshots as spec and check | **Adopt for UI work only.** It does nothing for non-visual tasks. |
| 5. Handoff file instead of compaction | **Test first.** It targets your measured 30 wasted steps. |

## Compaction arithmetic

Assumptions:
- The 60,000-token post-compaction figure includes your 12,000 fixed tokens.
- The 30 rebuild steps are part of the growth after compaction, not extra steps.
- Every step re-reads the whole context, whether from cache or not.

**At 150,000:**
- Steps per cycle: (150,000 − 60,000) / 1,500 = 60.
- Productive steps: 60 − 30 = 30, so **50% productive**.
- Average context: (60,000 + 150,000) / 2 = 105,000.
- Context read per productive step: 105,000 × 60 / 30 = **210,000**.

**At 500,000:**
- Steps per cycle: (500,000 − 60,000) / 1,500 ≈ 293.
- Productive steps: 293 − 30 ≈ 263, so **about 90% productive**.
- Average context: 280,000.
- Context read per productive step: 280,000 × 293 / 263 ≈ **312,000**.

500,000 wastes far fewer steps (10% against 50%), but each productive step reads about 49% more context. Context size also adds latency per step, and long-context quality is unmeasured, so I wouldn't count on it staying equal.

**Sweeping the threshold** (same formula):

| Threshold | Context read per productive step |
|---|---|
| 150,000 | 210,000 |
| 175,000 | 193,000 |
| **190,000–200,000** | **about 191,000 (minimum)** |
| 225,000 | 196,000 |
| 250,000 | 203,000 |
| 500,000 | 312,000 |

**Use about 200,000 now.** That cuts read cost about 9% against today and avoids the 500,000 penalty. If you care about wall-clock steps more than tokens, 250,000 to 300,000 is a reasonable middle. The best threshold depends on the 30-step recovery cost. If a handoff file cuts recovery to 10 steps, the optimum moves back toward 150,000 or lower. Re-run the formula with your new recovery number.

## Handoff file versus compaction

It is plausibly better for you. A compaction summary is lossy, and your logs show 30 steps spent rebuilding state afterward. A handoff file is explicit and editable, and you can check it. A new session would start at about 12,000 + the file (~3,000) = **~15,000 tokens instead of 60,000**, which saves about 45,000 tokens of re-reading on every step. The agent will still need to re-read some code, so I'd expect fewer than 30 recovery steps but not zero. That is untested.

**Must contain:**
1. Goal and acceptance criteria.
2. Done, in progress, and not started.
3. Decisions made, with the reason, and alternatives already rejected, so they aren't re-tried.
4. Files touched, with paths and the key locations in them.
5. Exact commands, including the test command with `--changed`, and the last result.
6. Open failures, with the error text.
7. The next 3 steps.
8. Gotchas and constraints.
9. How to verify the work is finished.

Keep it to roughly 2,000–3,000 tokens. Have the agent write it just before a reset, and read it first in the new session.

**Test:** run both methods on comparable tasks. Count steps from restart to the first correct edit, and the total read per finished task.

## Budget today

- **Fixed:** 2,400 + 1,000 + 8,600 = **12,000 per request**. That is 1.2% of the window, but 20% of your post-compaction 60,000 state.
- **Per 150,000 cycle:** 60 steps × 12,000 = 720,000 tokens of fixed overhead read.
- **Growth room per cycle:** 90,000 tokens. 30 steps × 1,500 = 45,000 of it goes to rebuilding, so only 45,000 is productive.
- **Unused window:** you stop at 15% of the 1,000,000 window, so 85% goes unused.

## What I'd change in your files

1. **User file, resolve the conflict.** Replace both rules with something like: *"Run the test suite after changes. If a test fails, fix the code under test. Edit a test only if I ask, or if it contradicts the stated requirement. In that case, say so and wait for confirmation."* This keeps the guardrail and removes the contradiction.
2. **Delete the `--changed` line from the user file** and keep it in the `run_tests` schema. The token saving is tiny (tens of tokens). The gain is one source of truth.
3. **Drop shouted wording** (NEVER, ALWAYS) from the rest of the file. Keep each real rule as a plain statement with a reason.
4. **Tool definitions (8,600) are your largest fixed block.** List which tools you don't use in a typical week and remove or defer them. This is probably the biggest reduction available. I can't size it without seeing the tools.
5. **User file (2,400):** move anything used in under about 20% of sessions into skills, and keep it to always-true rules. I'd guess you can save about a third, but that is an estimate, not a measurement.
6. **Project file (1,000):** leave it alone unless it duplicates the user file.

For a fair comparison, change one thing at a time and log steps-to-productive, tokens read, and test failures for each.
