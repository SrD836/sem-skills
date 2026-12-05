**No, "30 points better" isn't right, and you shouldn't roll out on this number yet.**

## The number
- 14/20 is 70% and 18/20 is 90%. That's **+20 points**, not 30. (30 might be the relative gain, about 29%, but that isn't "points".)
- The 6 kept changes don't reconcile with a net gain of 4. If each kept change strictly raised the pass rate, 6 keeps should give at least +6. So either some changes were kept on ties, or scores moved between runs on identical input. The second is likely, and it means the loop was partly keeping lucky runs. Check your log to see which.
- With 20 cases, one case is 5 points. 18/20 has a 95% interval of roughly 70–97%, and 14/20 spans roughly 46–88%. Those overlap a lot.

## What you can claim today
"On my 20 development cases, graded by Claude, the pass rate went from 70% to 90% after an automated search that selected changes using those same cases. It hasn't been validated on new cases or by a human."

That is a promising lead, not a measured improvement. Three things inflate it:
- **Selection on the test set.** Every change was kept because it scored well on these 20 cases, so the final score is optimistic by construction.
- **One run per try.** Noise gets rewarded as if it were skill.
- **Same-model grader, never read.** The grader can favor its own style. The loop can also learn to please the grader rather than write better intros, for example by hard-coding phrases that pass. You can't rule that out without reading the verdicts.

## Before rollout
1. **Read the diff of the skill file.** Look for instructions that are really about specific test cases, or that game the grader.
2. **Read the grader's verdicts.** Start with the 4 or more cases that flipped, plus a sample of passes and fails. Check that you'd agree with them.
3. **Write 20–30 fresh cases** the loop never saw, ideally from real recent newsletters. Run old and new skill on them, each 3–5 times per case, and compare average pass rates.
4. **Do a blind human comparison.** Have one or two writers pick between old and new intros without knowing which is which. This matters most, because the real goal is intros your writers like.
5. **Pilot with 1–2 writers first.** Keep the old skill file so you can roll back.

If the new skill still wins on fresh cases and in the blind comparison, tell the team the measured gain from that test, not the 30.

## Running it next time
- **Split your cases three ways.** Use some for the loop to learn from, some for deciding whether to keep a change, and some you touch once at the very end for the reported number.
- **Repeat each case 3 or more times.** Keep a change only if it beats the current version by more than the run-to-run noise. Measure that noise by running the unchanged baseline several times first.
- **Use a different grader model, or a specific rubric.** Check it against 10–20 of your own pass/fail judgments to confirm it agrees with you.
- **Read the verdicts and the final diff yourself.** Log every attempt, including the rejected ones.
- **Report the held-out number**, with the baseline measured the same way.
