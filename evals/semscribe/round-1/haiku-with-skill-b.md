**Verdict: no, don't tell the team "30 points better" yet.** The arithmetic is off, and the number is inflated in ways that matter.

**1. What the numbers say**

- 14 of 20 to 18 of 20 is **20 percentage points** (70% to 90%), not 30.
- Ranges (Wilson 95%): 14 of 20 is 48 to 86%; 18 of 20 is 70 to 97%. The ranges overlap heavily, so even 20 points on 20 cases is not yet a clear gain.
- Net change is 4 cases. The loop kept 6 changes, but you have not shown how many cases each kept change fixed or broke. Without per-case results, I can't apply the keep rule (a sign test needs about 6 to 0, 8 to 1, or 10 to 2 in one direction).

**2. Why the number is inflated**

- **The loop tuned on the test set.** It tried up to 20 edits, kept whichever scored higher on the same 20 cases, and reverted the rest. That is selection on noise. In my simulation (my estimate), with a true pass rate of 70% and nothing improving, 20 tries on 20 cases, one run each, ended about 18 points higher on average. Your 20-point gain is about what chance alone would produce.
- **The grader is the writer's model family.** Models tend to favour their own output. You have not checked the grader against a human.
- **You didn't read the verdicts.** The grader could be passing bad intros or failing good ones.
- **No held-out cases.** Nothing the loop never saw has been tested.

**What you can say today:**

> "On our 20 internal test cases, graded automatically by a Claude model, the skill passed 18 of 20 (range 70 to 97%), up from 14 of 20 (48 to 86%) before an overnight edit loop. This is tuning-set performance, not yet checked on held-out cases or by human review."

**3. Before rolling out**

1. **Read the grader's verdicts.** Grade 10 outputs yourself with the same checks and compare with `judge_check.py`. Aim for at least 80% agreement and kappa of 0.4 or more. If it falls short, fix the rubric and regrade.
2. **Pull per-case results** for the start and final versions and count cases that improved and cases that got worse. Apply the keep rule to those counts.
3. **Build 5 or more new held-out cases** (about a quarter of the set) that the loop never saw. Run them once on the start version and once on the final version. Report both, with ranges. If held-out is clearly lower than the tuned result, the skill may have learned the examples.
4. **Run each case 3 times** for both versions, so you see variance rather than one draw.
5. **Pilot with 1 or 2 writers** on real emails for a week or so, with blind pairwise comparisons (old vs new, unlabelled) rated by a human. Also check length and cost.
6. **Roll out as a draft** until steps 1 to 3 are done. Don't announce a point gain before then.

**4. How to run the loop next time**

- **Split the cases:** tuning set (about 15) for the loop, held-out set (about 5) run only once at the end.
- **Lock the grader and the cases.** The loop may edit only the skill file.
- **Use a grader from a different model than the writer,** and check it against your own grades first.
- **Run each case 3 times** per try.
- **One change per try, at most 10 tries.** Log every try with per-case pass/fail, not just totals.
- **Keep a change only by the sign-test rule** (for example 6 to 0 or better with nothing worse), not by any higher total.
- **Run held-out once** at the end and report it with its range.
- **Stop and review** before any rollout; treat the result as a draft until the held-out run and the human check are in.

I haven't run the scripts because I don't have your per-case data. If you export `case,version,run,pass` for both versions, I can compute the sign test and the ranges with `score.py`. I can also run `semscribe-reviewer` on the setup if you want a second read.
