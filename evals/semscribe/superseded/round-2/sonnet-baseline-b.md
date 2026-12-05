**No, "30 points better" isn't right, and you shouldn't say it yet.**

## The number
- 14/20 to 18/20 is 70% to 90%. That's **+20 percentage points**. The "30" probably comes from the relative gain (18/14 ≈ +29%), but that's a different quantity, and people will hear "30 points" as absolute.
- More importantly, the +20 is a weak measurement for these reasons:
  - **Same cases for tuning and scoring.** The loop kept whatever raised the score on those 20 cases, so some of the gain may be fitting those cases rather than getting better at intros.
  - **One run per case.** LLM output varies run to run. With n=20, a single pass rate has noise of roughly ±10 points. A "keep if higher" rule across 20 tries also keeps lucky runs, so the final score is biased upward.
  - **The grader is the writer's own model, and you didn't read its verdicts.** It may be lenient toward its own style, and the skill may have drifted toward things the grader likes rather than what your readers want. You don't know whether the 18 passes are real passes.

## What you can claim now
> "On our 20 test cases, graded by Claude, the tuned skill passed 18 vs 14 for the old one (single run each). We're validating on fresh cases before the full rollout."

Don't claim a general improvement, a "30 points" gain, or that it's better for all writers.

## Before rolling out
1. **Read the grader's verdicts.** Start with the 4 cases that flipped to pass, then skim some of the 18 passes. Check that the grader's reasoning matches what you'd judge.
2. **Read the skill diff.** Look for edits that hardcode details from your test cases, or rules that game the grader's wording.
3. **Measure the noise.** Run both the old and new skill on the same 20 cases about 5 times each. If the ranges overlap heavily, the gain isn't established.
4. **Test on fresh cases.** Write or collect 15 to 30 new cases, such as real past newsletters, that the loop never saw. Score old and new on them.
5. **Compare outputs yourself.** Read old and new intros side by side without knowing which is which, for about 10 cases. Your own judgment is the real target, not the grader's.
6. **Roll out gradually.** Give it to one or two writers first and keep the old version available.

## How to run the loop next time
- **Split the cases.** Use about 20 to tune and a separate set the loop never touches. Score the final skill on the held-out set once.
- **Repeat each case.** Run each case 3 to 5 times per try. Keep a change only if it beats the current version by more than the noise, not just by 1 case.
- **Use a better grader.** Use a different model than the writer, or a written rubric plus programmatic checks (length, required elements, banned phrases). Check the grader against your own pass/fail labels on about 20 outputs and confirm it agrees.
- **Keep an audit trail.** Version every kept change, such as a git commit per change. Log every verdict, and read a sample the next morning.
- **Report with the context.** State the held-out result, the number of runs, and the baseline measured the same way, for example "held-out: 71% → 83%, 5 runs each".

The loop may well have improved the skill. Right now you can't tell how much of the gain is real.
