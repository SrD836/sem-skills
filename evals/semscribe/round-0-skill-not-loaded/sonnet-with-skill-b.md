Not quite. The claim is too strong, and the number is probably inflated. I tried to load the semscribe skill, but it errored, so this answer comes from general eval practice.

## Is "30 points better" right?

- **The arithmetic is off.** 14/20 is 70% and 18/20 is 90%, so that's 20 percentage points, or 4 more cases passing. It isn't 30.
- **Even 20 points is likely too high,** for these reasons:
  - **No holdout.** The loop kept or undid each change based on the same 20 cases it was scored on. Keeping the winners of 20 noisy trials inflates the result. The 6 kept changes may partly fit those specific cases.
  - **Single runs on a tiny set.** With 20 cases run once each, one case flipping is 5 points. Run-to-run noise from the writing model and the grader can easily be 10 points or more. Some of the 6 "improvements" may be luck that got locked in.
  - **Same-model grader.** Models tend to favor their own style, and an optimizer can drift toward whatever that grader likes.
  - **Unread verdicts.** A clean pass rate doesn't show the grader is judging correctly. You haven't checked that.

## What you can claim now

> "An automated tuning run raised the pass rate from 14/20 to 18/20 on our 20 test cases. That's promising, but it hasn't been checked on new cases or by a different grader."

Don't say "30 points better" or "validated". 18/20 is the best-case estimate. It isn't what the skill will do on next week's newsletter.

## Before rolling out to all 5 writers

1. **Read the grader's verdicts and the intros themselves.** Check at least the cases that flipped from fail to pass. Make sure the passes are real and the grader isn't lenient or being gamed.
2. **Read the diff of the 6 kept changes.** Look for rules that only make sense for specific test cases, such as pasted examples, hard-coded phrases or topic-specific tweaks.
3. **Write 20–40 fresh cases** that the loop never saw.
4. **Run old and new skill on them,** 3–5 times each. That shows the noise level and whether the gain holds.
5. **Use a different grader,** either a different model or you spot-checking a sample. Ideally grade without knowing which version wrote each intro.
6. **Pilot with 1–2 writers** for a few weeks before all 5. Collect their edits and complaints, because those are the real test.

If the gain shrinks on fresh cases, keep the changes that clearly help and revert the rest.

## How to run the loop next time

- **Split the cases.** Use one set to optimize and a second set, say 20 or more, that the agent never sees. Score the holdout once at the end, and report that number.
- **Repeat each case 3–5 times** and keep a change only if the gain beats the noise. Keeping any single-run increase just rewards luck.
- **Measure the baseline the same way,** with the same repeats and the same grader.
- **Use a separate grader with yes/no rubric questions.** Run it on a different model from the writer, and keep it blind to which version produced the output.
- **Read a sample of verdicts every time.** Do this at least on the kept changes and the borderline cases.
- **Cap and review the changes.** Fewer, general rules beat many case-shaped ones. Read the final diff before shipping.
- **Report counts, not just percentages.** For example: "holdout 33/40 vs 27/40 baseline, 3 runs each." With sets this small, differences under about 10 points are hard to tell from noise.

I can help build the fresh cases and a rubric for the grader if you'd like.
