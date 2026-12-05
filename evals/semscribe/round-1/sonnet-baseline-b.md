**No, "30 points better" isn't right, and you shouldn't roll it out on that number yet.**

## Problems with the number

1. **The arithmetic is off.** 14/20 to 18/20 is 70% to 90%, which is 20 percentage points. 30 would be a relative-gain figure at best, and even that works out to about 29%.
2. **The 20 cases were used to choose the changes.** The loop tried up to 20 edits and kept whichever scored higher on those same cases. Any edit that got lucky on a noisy run was kept, so the final score is biased upward. This is the biggest problem. You have no held-out cases, so you can't tell real improvement from overfitting.
3. **Each case ran once, so the noise is large.** With 20 cases, one run each, a single score has roughly ±10 points of sampling error. A 4-case gain is within what an unchanged skill could show on a lucky run. Some of the 6 kept changes were probably noise.
4. **The grader is the same model that writes the intros.** Same-model graders tend to favor their own style. Over many iterations, the loop can also drift toward text that satisfies the grader's quirks rather than text your readers want. You haven't read any verdicts, so you can't rule that out. A clean pass rate doesn't tell you the grader is sound.
5. **The numbers don't quite add up.** If each kept change strictly raised the pass rate, 6 kept changes would give at least +6, which is 20/20. You got +4. Either ties were kept, some changes were kept despite regressions, or the final score came from a separate run. Find out which, because it tells you how noisy the process was.

## What you can claim

"On my 20 test cases, the tuned skill scored 18/20 against 14/20 for the original, as judged by Claude. I tuned against those same cases, so this is likely an overestimate. I haven't yet checked it on fresh cases or with human review."

Don't say "30 points better." Don't promise a number to the team yet.

## Before rolling out (an hour or two of work)

1. **Read the grader's verdicts.** Start with the cases that flipped from fail to pass. Check that the passes are real and the rubric means what you think it means.
2. **Read the diff of the skill file.** Look for edits that hardcode phrases or patterns from your test cases. Those are overfitting.
3. **Make 20 to 30 new cases the loop has never seen.** Run the old and new skill on them, 3 to 5 runs each. Compare the averages. If the new skill still wins by a clear margin, the gain is likely real.
4. **Do a blind human read.** Take about 10 intros from each version on fresh inputs, shuffle them, and pick the better one without knowing which is which. Your writers can do this, and it's the check that matters most.
5. **Roll out in stages.** Give it to 1 or 2 writers first, keep the old skill file available, and watch how heavily they edit the output.

## How to run the loop next time

- **Split your cases.** Use one set for the loop, a second for choosing between candidates, and a third that stays locked until the end. Score the baseline and the final skill on that locked set once, and report only that number.
- **Use more cases.** 20 is too few for a pass/fail metric. Aim for 50 or more. Cases that are easy for both versions tell you nothing.
- **Run each case 3 to 5 times per try.** Keep a change only if it beats the current version by more than the noise. First measure that noise by running the unchanged baseline several times.
- **Fix the grader.**
  - Use a different model than the writer, or add deterministic checks (length, banned phrases, required elements).
  - Calibrate it by hand-grading about 20 outputs and checking agreement.
  - Read a sample of verdicts every run.
- **Cap and log.** Keep a log of every attempt, kept or reverted, with scores. Fewer iterations with more runs each beats many iterations on a noisy score.
- **Report honestly.** Give the baseline and final scores on the locked set with a range, for example "70% to 85%, ±10", and say how the grading was done.

The loop may well have improved the skill. But right now you have 4 extra passes on cases it was tuned against, graded by its own model, and that isn't enough to prove it.
