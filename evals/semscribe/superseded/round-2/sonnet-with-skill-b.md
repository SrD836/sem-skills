**Verdict: no, don't say "30 points better."** Your own numbers give 20 points (70% to 90%), and even that is probably inflated. Hold the rollout as a draft until the checks below are done.

**Your scores**
- Start: 14 of 20 (range 48 to 86 %).
- Morning: 18 of 20 (range 70 to 97 %).
- The two ranges overlap heavily. Four extra passes out of 20 is within what luck can produce.

**Why the number is inflated**
- The loop kept any change that scored higher on the same 20 cases, with one run each. A lucky run looks like an improvement and gets kept, and an unlucky one gets undone, so noise ratchets upward.
- In a simulation where nothing improved (true pass rate 70 %, 20 tries, 20 cases, one run each), the loop still ended about 18 points higher on average. That is my estimate. Your 20-point gain is about what noise alone would produce.
- One case is worth 5 points of 20. Four cases moved, and you can't tell which of them were real.

**The keep/discard rule**
- Compare old and new case by case, counting cases that improved against cases that got worse.
- Keep a version only at 6 to 0, 8 to 1, 10 to 2 or 12 to 3 or better. 7 to 1 does not pass.
- Totals alone can't apply this rule. Export a per-case file with columns `case,version,run,pass` for the start and morning versions. I can then run `score.py` on it.

**The judge**
- The same model writes the intros and grades them, and models tend to favor their own output.
- You haven't read any verdicts, so a "clean" pass rate may just mean a lenient grader.
- Grade 10 results yourself using the same checks and write `case,human,judge`. Then run `judge_check.py`. Below 80 % agreement or kappa 0.4, rewrite the rubric.
- Re-grade with the `semscribe-judge` agent on a different model.

**What you can say today**
> "An overnight loop took the intro skill from 14 of 20 to 18 of 20 on the same 20 cases, tuned against those cases and graded by the same model, with no held-out check. That is promising but unconfirmed."

**Rules for the next run**
- Lock the cases and the grader. The agent may edit only the skill file.
- Make one change per try, with at most 10 tries, and log each try with its counts.
- Run each case 3 times. This cut the simulated false gain from 18 to about 11 points. With 100 runs it fell to 8.
- Hold out at least a quarter of the cases and never open them while tuning. Run them once at the end and report them with their range. With 5 held-out cases, one case is worth 20 points.
- Stop early on 6 to 0 or better with nothing worse.
- Use a different-model judge, and report cost and time next to every score.

**Dated plan** (rollout stays a draft until step 5)
1. **Fri 4 Dec:** Tell the team only the sentence above. Don't roll out.
2. **Mon 7 Dec:** Export the per-case results for both versions and run `score.py`.
3. **Tue 8 Dec:** Read 10 grader verdicts and run `judge_check.py`.
4. **Wed 9 Dec:** Collect 6 to 8 past or new newsletter inputs the loop never saw. These are your held-out cases.
5. **Thu 10 Dec:** Run old and new versions on them, 3 runs each, graded by a different-model judge. Report "k of n (range)".
6. **Fri 11 Dec:** If the sign test passes and the held-out result holds, roll out to the 5 writers with a change log. If the held-out result is lower than 18 of 20, say the skill may have learned the examples.
7. **After rollout:** Ask the writers to save every correction they make, with dates, to feed the next test.

This only measures what your 20 cases cover. A judge model is itself a source of error, and a handful of cases can't show small gains.

I can run `score.py` once you send the per-case file. I can also draft the locked-rules template for the next loop.
