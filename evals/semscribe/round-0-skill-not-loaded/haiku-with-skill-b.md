I couldn't load the semscribe skill (the Skill call returned "Execute skill: semscribe:semscribe" with no detail), so this answer is from general evaluation practice, not that skill's checklist. Its judge and reviewer agents exist and are relevant to the steps below.

**The arithmetic first:** 14/20 is 70% and 18/20 is 90%. That is a 20-point gain, not 30. Don't use "30 points" anywhere.

## What you can claim

Something like: *"On our 20 test cases, the skill's pass rate went from 14/20 to 18/20 after an overnight automated search. The search was tuned on those same 20 cases, and the grader is the same model that writes the intros, so this is not yet evidence the skill is better for newsletters."*

That is the honest version. Your 20 cases are the search's training set, so the gain is optimistic. The loop kept the changes that happened to score well on those cases, and with one run per case, some of those gains are likely noise.

## What to do before rolling out

1. **Read the verdicts now.** You skipped this, and it's the cheapest check. Read the grader's reasoning for the 4 cases that flipped and for any case that went pass→fail at some point. Look for passes that are only surface matches.
2. **Read the final skill diff.** Check whether the edits are good writing guidance or whether they echo the rubric's wording. If the grader's phrasing shows up in the skill, the model learned to hit the grader, not to write better intros.
3. **Build a holdout set.** Write 10–20 new cases the loop never saw. Lock them. Score the original skill and the final skill on them, several runs each. Only this result supports a claim about quality.
4. **Repeat runs.** Run each case at least 3–5 times and compare pass rates per case, not single outcomes. Use a paired comparison on the holdout (for example, McNemar's test on the paired pass/fail results).
5. **Check the grader.** Have a different model family grade the same outputs (semscribe's judge is built for this, and says to use a different model from the writer). Then hand-grade about 20–30 outputs yourself and measure how often the grader agrees with you. If agreement is low, the grader is the problem, not the skill.
6. **Pilot before all five writers.** Use 1–2 writers on real weeks, and collect their edits to the intros. Their real intros are better test cases than one set you wrote.

## How to run the loop next time

- **Split the data:** a dev set for the loop, and a holdout that the loop cannot read and you don't look at until the end.
- **Set the grader up before the loop:** write the rubric first, use a different model from the writer, and keep the rubric out of the editing agent's context. Keep the verdicts, not just the totals.
- **Require a real margin:** multiple runs per case, and keep a change only if the average gain beats a noise threshold you chose in advance. Don't keep any change that scores 1 more.
- **Log everything:** each iteration's diff, per-case results over all runs, and any pass→fail regressions. Without this, you can't audit a claim later.
- **Cap the iterations and stop early** when gains flatten, so you aren't just mining the dev set for lucky results.
- **Use varied real inputs:** several writers' past newsletters, and at least a few cases that the current skill fails on.

Bottom line: the overnight run is a useful signal that the skill might be better, and it's a good reason to build the holdout. Hold the "better" claim and the rollout until the holdout result is in.
