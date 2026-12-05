**Short answer: no, not yet.** The pass rate went from 70% to 90%, which is 20 percentage points, not 30. Even that number is weaker evidence than it looks, so don't present it to your team as proof that the skill is better.

## What you can claim now

Something like:

> "On our 20 test cases, the pass rate rose from 14/20 to 18/20 after an automated tuning pass. The tuning used those same 20 cases, each was run once, and the grader was the same model family that writes the intros. We have not yet checked it on new inputs or by reading the output."

## Why the number is weak

- **The optimizer was graded on the cases it tuned against.** After 20 rounds of trying changes and keeping the ones that scored higher on those 20 cases, a high score mostly shows the skill fits those 20 cases. The 6 kept changes are the ones that happened to score well here.
- **One run per case is noisy.** The same prompt can produce a pass one time and a fail the next. A 4-case gain can come from luck, and you don't know how many cases flipped each way. Some of the 6 kept changes may have fixed cases while breaking others, and the net could be small.
- **The grader shares the writer's blind spots.** A model grading its own family's output may favor phrasing it would produce itself. You also didn't read the verdicts, so you don't know whether the grader's standard matches what your readers care about. The skill may have learned phrasing that passes the grader without making the intro better.
- **Pass/fail on 20 cases is coarse.** It can't tell you whether the intro is more engaging, more accurate, or better in tone.

## What to do before rolling it out

1. **Read the 6 kept changes as a diff.** Look for anything case-specific (names, topics, phrases copied from test inputs) or rules that would break on a different week's material.
2. **Check the flips.** For each case, record whether it went fail→pass or pass→fail between the old and new skill. Eighteen passes with several reversals means something very different from eighteen passes with none.
3. **Test on fresh inputs.** Write 10–20 new newsletter briefs the optimizer never saw. Run the old and new skills on each, several times each, and compare.
4. **Get a human blind comparison.** Have one or two editors rate old vs new intros side by side, without knowing which is which. This is the closest thing to "is it better," and it's cheap at this scale.
5. **Spot-check the grader.** Have a person grade about 20 outputs pass/fail, then compare with the grader's verdicts. If they agree most of the time, you can trust the grader more. If not, fix the grader before trusting any loop.
6. **Pilot with 1–2 writers** for a few weeks before all 5.

## How to run the loop next time

- **Split the cases.** Use one set (for example 12–14) for the optimizer and a holdout set it never sees. Keep the holdout secret from the loop. Decide on the holdout score, not the dev score.
- **Run each case several times** (3–5 samples) and report the average and the spread. Keep a change only if the improvement is larger than the run-to-run noise you measured on the baseline.
- **Calibrate the grader first.** Hand-label about 20 outputs and confirm the grader agrees with you. Use a rubric with specific criteria (factual accuracy against the source brief, required elements, length, tone) rather than an overall "does this look good" judgment. If you can, use a different model as the grader.
- **Cap the iterations and watch the holdout.** The more rounds the optimizer gets, the more it overfits the dev set. If dev keeps rising while the holdout stays flat or drops, stop.
- **Keep a log.** Save each candidate change, its dev and holdout scores, the per-case flips, and the grader's reasoning. You will need this when someone asks why the skill says what it says.

If you share the 20 cases (or a few anonymized ones), the skill file, and the change log, I can help you set up the dev/holdout split, write a grader rubric, and compute the flip counts.
