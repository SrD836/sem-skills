**Short answer: don't say "30 points" yet, and don't roll it out to all five writers yet.** The result is promising but not yet trustworthy.

## What you can claim

- The arithmetic is 14/20 (70%) to 18/20 (90%), which is **20 percentage points**, or about a 29% relative gain. Neither figure is 30 points, so correct the number before it reaches the team.
- Even that is a claim about the 20 cases the loop was optimizing against. It is not a claim about newsletter quality.
- Suggested wording for now: *"On our 20 test cases, the revised skill passed 18 versus 14 for the original, in one run each. We're validating on held-out cases before wider rollout."*

## Why the number isn't yet trustworthy

1. **The loop trained on the test set.** The same 20 cases guided the edits and then scored them. Some or all of the gain may be the skill learning those specific cases, which would not carry over to next week's newsletter.
2. **The gain may be noise.** Each case ran once, and LLM output varies between runs. Four net passes is small. If all four gains came with zero losses, a two-sided exact sign test gives p ≈ 0.125, which is not significant. The loop also kept any change that improved the score, so across 20 tries it will often accept a change that only looked better by chance.
3. **The grader is the writer.** The same model family that produces the intros is judging them. It may favor its own phrasing, or pass text that matches the rubric's surface cues while missing what a writer needs.
4. **You haven't read the verdicts.** A clean pass rate doesn't show the passes are real. Check the grader's reasoning on a sample, especially the 4 cases that flipped, and look for gaming such as keyword stuffing or formulaic openers that satisfy the grader but read badly.

## What to do before rolling out

1. **Read the diff** of the six kept changes. Check that the skill is still coherent, hasn't bloated, and doesn't contain lines that only make sense for specific test cases.
2. **Write 10–20 new cases** from real past newsletters or upcoming topics the loop has never seen. Score the original and revised skills on these, blind, with one or more runs each. This is the most important check.
3. **Re-run both versions on the original 20 several times** (3–5 runs each) and compare paired per-case results, so you can see gains, losses, and variance.
4. **Audit the grader.** Have a person grade about 20 intros blind, then measure how often the model's verdicts agree with yours. If agreement is low, tighten the rubric or grade with a different model family.
5. **Pilot with 1–2 writers** on real weeks, tracking how much they edit the output and whether they accept it. This tells you more than the pass rate does.
6. Keep the original skill as a fallback so rollback is one file.

## How to run the loop next time

- **Split the cases:** roughly 12 dev cases for the loop and 8+ held-out cases the loop never sees. Only report held-out numbers as the result.
- **Run each case several times** (3–5) and score the mean pass rate per case, not one run.
- **Require a margin:** accept a change only if it beats the current best by more than the noise you measured. Otherwise stop after a few rounds without gain, rather than running all 20.
- **Log every iteration:** the change, the dev score, and which cases flipped in each direction. Losses are as informative as gains.
- **Make the grader independent:** use a different model family where possible, keep rubric criteria specific and checkable, and blind the grader to which skill version produced the text.
- **Calibrate once:** check grader agreement against human labels before trusting any automated score.
- **Re-verify the final version** on fresh cases before it goes to the team.

If you share the 20 cases' pass/fail results from the start and the end, I can work out the paired breakdown (which cases flipped each way) and the significance of the change.
