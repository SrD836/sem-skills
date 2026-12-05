No, not yet. The number is real, but it doesn't support "30 points better" or a rollout claim.

**The arithmetic is off.** 14/20 is 70% and 18/20 is 90%, so the gain is **20 percentage points**, or 4 cases.

**What you can say today:** "On our 20 test cases, the pass rate rose from 14 to 18 after an automated edit loop. The loop used those same cases to decide which edits to keep, and an LLM grader scored them. We haven't checked it on new inputs yet."

**Why the number is weaker than it looks:**

- **Overfitting to the test set.** The loop kept each change that raised the score on those 20 cases, and it could try up to 20 times. Some of the gain is the skill learning those specific cases, which doesn't carry over to next week's newsletter.
- **Noise.** Each case ran once, and LLM output varies between runs. A 4-case swing on 20 single samples can happen by chance, especially after six keep/undo decisions.
- **Same-model grader.** A Claude grader judging Claude-written intros can favor its own style. It may pass text that a human editor would reject, and it may share the writer's blind spots.
- **Unread verdicts.** You don't know what the 18 passes actually look like, or whether the grader's reasons make sense.
- **Unreviewed changes.** You kept 6 edits to the skill without reading them. They could include rules that game the grader's criteria, such as stock phrases or keyword stuffing.

**Before rolling out to 5 writers:**

1. **Read the six kept diffs** and the grader's reasons for the flipped cases. Check that the edits are general instructions, not rules tied to specific test inputs.
2. **Audit the grader.** Hand-grade about 20 intros, some known-good and some known-bad, and compare with its verdicts. If you disagree often, fix the rubric before trusting any number.
3. **Test on new inputs.** Write 10 to 20 fresh cases from past weeks' real material, or use real past newsletter inputs, and run the original and new skills on them. The loop never saw these, so this is the real test.
4. **Run each case several times** (3 to 5) on both versions, and report averages. Re-running the original skill also shows you the noise level.
5. **Get a blind human comparison.** Have one or two editors rate old and new intros without knowing which is which. This matters more than any automated score for a newsletter.
6. **Pilot before the full rollout.** Give the new skill to one or two writers for a few weeks and track how much they edit the output.

**How to run the loop next time so you can trust it:**

- **Split the cases.** Use about 12 as a dev set that the loop optimizes against, and hold out about 8 that it never sees. Accept changes on dev only, and report the final number on the holdout.
- **Set a bar for keeping a change.** For example, require a gain of at least 2 cases on dev, and stop after 3 to 5 iterations without improvement. Each extra attempt makes it more likely you're fitting noise.
- **Use several samples per case** in both the dev and holdout runs, so each score is an average and not a single draw.
- **Calibrate the grader first.** Include deliberately broken intros (missing required items, wrong length, banned phrasing) that must fail, and a few strong ones that must pass. If the grader fails this, don't run the loop.
- **Use checkable criteria where you can.** Word count, required sections, and forbidden phrases can be scored by code. Reserve the LLM grader for judgment calls, and consider a different model family for it.
- **Log everything.** Save each attempt's diff, scores, and verdicts so you can audit the run later, and keep the starting skill under version control so you can revert.

If the holdout score and the blind human ratings both improve, you can claim an improvement with confidence. If only the 20 original cases improve, you've tuned the skill to the test, and the rollout shouldn't go ahead yet.
