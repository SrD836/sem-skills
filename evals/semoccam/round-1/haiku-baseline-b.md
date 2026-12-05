## Short answer

- **Adopt tomorrow:** habit 2 (state tool rules once) and habit 3 (load skills only when needed). Both are reversible and cut always-loaded tokens.
- **Test first:** habit 1 (remove strict rules), habit 4 (screenshots), and habit 5 (handoff file). Habit 5 matters most, because the 30-step rebuild is your largest cost.
- **Threshold:** On the arithmetic, 500,000 beats 150,000 for compaction. But a handoff at 150,000 gets most of the same benefit, so use that now and measure 500,000 before you switch.
- **Your files:** Your user file contradicts itself on tests, and the `--changed` rule is duplicated. Those are the first fixes.

## Your numbers

Assumptions: post-compaction baseline 60,000 tokens, growth 1,500 tokens per step, 30 rebuild steps after each compaction. These are from your logs. The post's 500,000 figure is unmeasured, and quality at large contexts may not hold for your tasks.

| Threshold | Steps per cycle | Rebuild steps | Productive steps | Productive share | Per 1,000 steps |
|---|---|---|---|---|---|
| 150,000 (today) | (150k−60k)/1.5k = 60 | 30 | 30 | 50% | 500 productive, ~17 compactions |
| 500,000 | (500k−60k)/1.5k ≈ 293 | 30 | ≈263 | ≈90% | ≈898 productive, ~3.4 compactions |
| 150,000 + handoff (rebuild ≈5 steps) | 60 | 5 | 55 | ≈92% | ≈917 productive |

Two points follow:

- At 500,000 you compact about five times less often and summarize about 1.7M tokens per 1,000 steps, against about 2.5M at 150,000.
- A handoff that cuts rebuild from 30 steps to about 5 gets you to roughly the same productive share at 150,000. The threshold then becomes a quality question, not an efficiency one. Keep 150,000 until you have measured 500,000 on your own work.

## Habit 5: handoff versus compaction

A handoff is better than compaction when you can write it deliberately. Compaction is lossy and automatic, and it is the likely cause of your rebuild. Write the handoff before you switch sessions, while the current session is still healthy.

The handoff file should contain:

- **Goal and acceptance criteria**, copied from the user's words.
- **Status:** done, in progress, not started, and the exact next step.
- **Files:** paths touched, and the at most five files the next session must read first.
- **Decisions and rejected approaches**, one line of reason each. This stops the new session from re-trying dead ends.
- **Test state:** the command run, the last result, and the names of failing tests.
- **Git state:** branch, commit, and a summary of uncommitted changes.
- **Constraints that actually apply.** Keep only the few that matter for this task.
- **Open questions** for the user.

Target 2,000 to 4,000 tokens. The new session starts by reading the handoff and the named files only, not the whole repo.

## Your budget today

- Fixed overhead per request: 2,400 + 1,000 + 8,600 = **12,000 tokens** (1.2% of the window). If this prefix is not cached, you pay it on every step. Prompt caching on the stable prefix (tools, then rules, then project file) is worth checking.
- Room for conversation: 1,000,000 − 12,000 = **988,000 tokens**.
- Your 150,000 threshold uses 15% of the window, so 85% goes unused. Compaction at 500,000 still leaves a large margin for the summarization call.
- I don't know your billing or daily limit, so I can't convert this to a daily budget. If you give me the limit or the price per million input tokens, I can.

## Changes to your files

**User rules (2,400 tokens)**
- Delete the `--changed` line. It belongs in the tool schema only.
- Replace the contradiction. "NEVER modify tests" and "ALWAYS fix any failing test" collide when a test is wrong. A version that works: "Fix failing tests by changing the code under test. If a test itself looks wrong, say so and stop to ask."
- Drop the ALL CAPS. Give each remaining rule one short reason.
- Move any task-specific material into skills.

**Project file (1,000 tokens)**
- Keep only what the agent cannot discover: build and test commands, and the layout.

**Tool definitions (8,600 tokens)**
- In `run_tests`, state the policy once: "Use `--changed` while iterating. Run the full suite before reporting a task done." This resolves the `--changed` versus full-suite conflict.
- Shorten descriptions and defer rarely used tools so they load only when needed.

## Test plan before you commit to any change

Run about ten representative tasks three ways:

1. Current setup: 150,000 threshold, compaction.
2. 150,000 threshold with handoff.
3. 500,000 threshold, compaction.

Record steps to completion, rebuild steps after each reset, test failures, rework, and tokens billed. Choose the option with the most productive steps that keeps the success rate. If 500,000 is no worse than 150,000 on your tasks, switch to it.
