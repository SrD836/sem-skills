**Short answer: not yet.** Two problems come before the rollout question.

1. **The arithmetic is off.** 14/20 is 70% and 18/20 is 90%, so the gain is **20 percentage points**, not 30. (The relative improvement is about 29%, which is probably where 30 came from. Don't use that number with your team.)
2. **The 18/20 is a biased number.** The optimizer tuned the skill on the same 20 cases it was then scored on, and it kept whichever changes raised the score. Some of the gain is likely to be fitting to those cases, and the same-model grader may be rewarding the style the writer model already prefers.

## What you can claim now

> "On our 20 internal test cases, an automated tuning run raised the pass rate from 14/20 to 18/20 as graded by a model-based grader. We have not yet checked this on unseen cases or against human judgment."

That's accurate. "The skill got better" is not yet supported.

## Before rolling out to all five writers

1. **Read the six kept changes.** Check that each is a general instruction and not something that only fits a specific test case. Revert any that are case-specific.
2. **Read the grader verdicts you skipped.** Look at the reasons for the four cases that flipped to pass, and at a sample of the passes overall. Check whether you agree with the grader.
3. **Test on held-out cases.** Write 10–15 new cases the optimizer never saw, ideally from past newsletters. Run the original and the new skill on them and compare. Do this once; don't re-tune after seeing the result.
4. **Repeat the runs.** One run per case is too noisy. Run each case 3–5 times for both versions. With n=20, a 4-case gain is weak evidence on its own. If all four flips went in one direction, the exact two-sided sign test gives p ≈ 0.125, which is not significant.
5. **Do a blind human comparison.** Have two or three writers rate old and new intros side by side without knowing which is which. This is the measure the team cares about.
6. **Pilot before full rollout.** Give the new skill to one or two writers for a few weeks and track how much they edit the generated intros. That's real-world signal.

## How to run the loop next time

- **Split the cases.** Use a dev set (about 20) for the optimizer and a holdout set (about 15) that is touched only for the final decision.
- **Freeze the grader.** Don't let the optimizer edit the grader prompt. Calibrate it first: label 20–30 outputs yourself and check agreement. Use a different model family for grading if you can, since same-model grading favors the writer's own style.
- **Run each case multiple times.** Use the mean pass rate per case, and accept a change only if its gain exceeds the baseline's run-to-run spread.
- **Require a minimum gain.** Keep a change only if it beats the current best by a set margin (for example, +2 cases beyond the noise). This limits how much the ratchet can fit to luck across 20 attempts.
- **Log every attempt**, not just the kept ones, with per-case results. Otherwise you can't tell how many lucky draws produced the kept changes.
- **Save the baseline and the final version**, and review the final diff by hand before deploying.

Once you've run the held-out test and the blind comparison, you'll be able to say whether the improvement holds. If it does, you can tell the team it improved on the dev set and on unseen cases, with the numbers attached.
