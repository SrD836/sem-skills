**Short version:** adopt habits 1 (partly), 2 and 3 tomorrow, and test habit 5 (the handoff file) first. For compaction, test 300,000 before you try 500,000.

## Which habits

| Habit | Tomorrow? | Why |
|---|---|---|
| Remove strict rules | Partly | Your three rules conflict or belong elsewhere (see the files section). |
| Tool rules once, in the schema | Yes | It's free, and it removes a duplicate that could drift out of sync. |
| Load skills on demand | Yes, if you load any eagerly | Your 12,000-token fixed load shows no skills, so the gain may be small. |
| Screenshots as spec and check | Only on UI work | Try it on one UI task. It doesn't affect your numbers above. |
| Handoff file instead of compaction | **Test first** | It targets your biggest measured loss, the 30 rebuild steps per compaction. |

## Compaction threshold

I'm assuming the 1,500 tokens per step and the 30 rebuild steps are both part of the same growth. I'm also assuming your 60,000 post-compaction figure includes the 12,000 fixed load.

| Threshold | Steps per cycle | Productive steps | Overhead | Average context | Input tokens per productive step |
|---|---|---|---|---|---|
| 150,000 | (150−60)/1.5 = 60 | 30 | 50% | 105k | 6,300k/30 = **210k** |
| 300,000 | 160 | 130 | 19% | 180k | 28,800k/130 = **222k** |
| 500,000 | 293 | 263 | 10% | 280k | 82,133k/263 = **312k** |

- **150,000 is the worst option.** Half of every cycle goes to rebuilding.
- **500,000 is the most productive, but costs about 48% more input per productive step than 150,000.** Cache pricing lowers that cost. Whether quality holds at 500,000 is unmeasured, and the post gives no data.
- **300,000 is the best first test.** It captures most of the gain (81% productive versus 50%) for about 6% more input per productive step than today.

If a handoff cuts the rebuild from 30 steps to about 10, a 150,000 cycle becomes 50 of 60 steps productive (83%). In that case the threshold matters much less.

## Handoff file versus compaction

I expect the handoff file to win for you, but that's a hypothesis until you measure it. Its advantages are that you can read and edit it, it doesn't depend on a model-written summary, and a fresh session starts small. That is about 12k plus a 2–3k file, instead of 60k. The risks are that it gets stale and that nothing exists if a session dies unexpectedly. So have the agent update it as it works, not only at the end.

It should contain:
- The goal and the definition of done.
- Current state: done, in progress, and one concrete next action.
- Decisions made and why, plus approaches rejected.
- Files touched, with paths and the relevant areas.
- How to verify: exact commands and expected results.
- Known failures or open questions.
- Git state: branch and uncommitted changes.
- The standing constraints, such as not pushing.

Success test: steps to the first productive action after a reset, compared with your current 30.

## Your budget today

- **Fixed load:** 2,400 + 1,000 + 8,600 = **12,000 tokens per request**. That's 1.2% of the window and 8% of your 150,000 threshold. The user file is 20% of it, and the tool definitions are 72%.
- **Working room per cycle:** 150,000 − 60,000 = 90,000 tokens, or 60 steps.
- **Productive work per cycle:** 30 steps, because 30 go to rebuilding.
- **Window use:** you never use more than 15% of the 1,000,000 window.

## Changes to your files

1. **Resolve the contradiction.** "NEVER modify tests" and "fix any failing test" can't both be followed. Replace them with: "If a test fails, fix the code. If you think the test is wrong, stop and explain why before changing it."
2. **Make the push and deploy rule a permission setting or hook.** Enforcement beats a prose "NEVER". Keep a one-line plain statement in the file as well.
3. **State `--changed` only in the `run_tests` description.** Delete it from the user file.
4. **Audit the 8,600-token tool definitions.** They are the largest piece of your fixed load. Remove tools you rarely use and trim verbose descriptions.
5. **Cut the 2,400-token user file to what changes behavior.** I haven't seen the rest of it, so I can't say what to remove. Move rarely needed material into on-demand skills or files.
6. **Leave the 1,000-token project file alone.** It's small.

## Test order

Change one thing at a time and log the same numbers you already track: steps to first productive action, steps per cycle, and rework.

1. Rules and tool-rule cleanup (tomorrow, no risk).
2. Handoff file at your current 150,000 threshold.
3. Raise the threshold to 300,000.
4. Try 500,000 only if 300,000 shows no quality loss.
