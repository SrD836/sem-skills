**Short answer: no, don't tell the team "30 points better."** The result is promising but not yet strong enough to roll out.

**1. The number is wrong.** 14/20 is 70% and 18/20 is 90%, so the gain is **20 percentage points** (4 more cases passing), not 30.

**2. What you can claim today:** "On our 20 internal test cases, graded by a Claude model, the skill went from 14/20 to 18/20 passing after an overnight self-edit loop. Single run per case, not yet tested on unseen cases."

**3. Why the claim is weaker than it looks:**
- **No held-out set.** The loop edited the skill while being scored on the same 20 cases. It could have learned those specific cases rather than a general skill. This is the biggest problem.
- **Best-of-many selection.** The loop kept any change that raised the score, across up to 20 tries. Picking the best of many noisy measurements inflates the final number.
- **Single runs.** LLM output varies between runs. A 4-case gain from one run per case could be partly noise. You'd need repeated runs to know.
- **Same-model grader.** The model that wrote the intros also judged them, and models tend to favour their own output. A different model should grade, and you should spot-check its verdicts against your own judgment.
- **Unread verdicts.** You don't yet know whether the grader's "pass" means the intro is good or just that it matched a surface pattern.
- **Only pass rate was checked.** The loop could have broken behaviour the 20 cases don't cover.

**4. Before rolling out to 5 writers:**
1. **Read the 6 kept changes** in the skill file. Flag any that mention specific topics, names or phrases from the test cases.
2. **Read the grader verdicts** for the final version, at least for the cases that flipped from fail to pass.
3. **Build a fresh held-out set.** Use 8 to 10 new cases from past newsletters or new topics that the loop never saw. Run baseline and final skill on them.
4. **Rerun with repeats.** Run each case 3 to 5 times for both versions, graded by a different model.
5. **Check for regressions.** Look at the cases that passed at baseline and confirm they still pass.
6. **Pilot with 1 or 2 writers** on real weekly issues for a week before wider rollout. Compare their edits to the skill's output.

**5. How to run the loop next time so the number means something:**
- Split cases into **dev** (about 12, used by the loop) and **held-out** (about 8, never shown to the loop). Only report held-out results.
- Use **3 to 5 runs per case** and record every version and every run.
- Use a **different model as grader** and calibrate it on about 10 intros you grade yourself.
- Require a **margin above noise** before keeping a change (for example, at least 2 more passes across all runs), not just any increase.
- **Cap the tries** and keep a log of each attempt, including rejected ones.
- Report **per-case results** for baseline and final, with the grader model named.

**Caveat:** I could not read the semscribe skill files or run its scripts, because the Bash call was denied. This advice follows the general method. If you export per-run results as a CSV with columns `case,version,run,pass`, I can run the scoring script on it, provided I can access it. I can also run the `semscribe-reviewer` agent on the setup sheet if you want a second read.
