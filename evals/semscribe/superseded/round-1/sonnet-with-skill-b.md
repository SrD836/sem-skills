**No, "30 points better" isn't right, and the number isn't ready to roll out on.**

## What the numbers say
- 14/20 to 18/20 is 70% to 90%. That's **+20 points**, or about +29% relative. Neither figure is 30.
- Those 4 extra passes came from a loop that kept only changes that raised the score on these same 20 cases. Each kept change had to look good on one noisy run, so some of the gain is probably luck that got locked in. It's the same effect as picking the best of many tries and then reporting that best result.
- With one run per case, a single case flipping is 5 points. Writing is non-deterministic, so the original 14 could easily have been 12 or 16 on another run.
- The grader is the same model that writes the intros, so it may favor its own style. The loop can also learn to please the grader rather than write better intros. You haven't read any verdicts, so you don't know whether the passes are real.
- No cases were held back, so nothing here shows the skill works on new weeks' topics.

## What you can claim today
"In an overnight tuning run on my 20 test cases, graded by Claude, the pass count went from 14 to 18. I haven't yet checked this on new cases or with a separate grader, so treat it as promising, not proven."

Don't say "30 points better", and don't say it's validated.

## Before rolling out to 5 writers
1. **Read the grader's verdicts.** Read all 20 on the new version, and especially the 4 or more cases that flipped. Read the intros themselves too, and check that the passes are earned.
2. **Read the 6 kept changes.** Look for edits that hard-code phrases, topics or formats from the test cases. Those will pass the tests without helping on new weeks.
3. **Build a fresh holdout of 20 or more cases** that the loop never saw. Use real past issues if you can.
4. **Compare old and new skill on the holdout, blind, with repeats.** Run each version 3 to 5 times per case. Have a grader on a different model score the output against yes/no rubric questions, without knowing which version wrote it. Only trust a gap that is bigger than the run-to-run swing of the old version against itself.
5. **Have one or two writers use it on real issues first.** Compare it against their own judgment, then expand to all five.

## How to run the loop next time
- **Split the cases.** Tune on about 20, and keep a separate holdout that the loop never touches. Score the holdout once, at the end.
- **Repeat each case 3 to 5 times per try.** Keep a change only if it beats the noise margin, not by a single case.
- **Use a different model as grader.** Give it a rubric of yes/no questions, and spot-read a sample of its verdicts every time.
- **Cap the iterations and log every change** with its score, so you can review the diffs afterward.
- **Report the holdout number, not the tuning number.** Add a short human read of a few outputs.

I haven't run any scoring here, because you didn't give me a results CSV. If you export your per-run results as `case,version,run,pass`, I can score them with the skill's scorer.

Do you want me to draft the full setup sheet for the next run and have the `semscribe-reviewer` agent, on a different model, check it before you trust it?
