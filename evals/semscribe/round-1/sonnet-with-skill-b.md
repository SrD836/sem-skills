**Verdict: not yet.** The gain is 20 points, not 30 (14 of 20 is 70%, 18 of 20 is 90%). The 20 points may be mostly noise, so don't announce it or roll it out to all 5 writers yet.

**Your scores**
- Start: 14 of 20 passed (range 48 to 86%).
- Morning: 18 of 20 passed (range 70 to 97%).
- The ranges overlap, and the difference is 4 cases. One case is worth 5 points, so each of your 6 kept changes moved the score by about one case at most.

**Why the number is inflated**
- The loop kept any try that scored higher on the same 20 cases, each run once. Each run has random variation, so keeping the higher score picks up lucky draws as well as real improvements.
- In my simulation, where nothing improved at all and the true pass rate stayed at 70%, 20 tries on 20 cases with one run each ended about 18 points higher on average. Your 20 points is about what pure noise would show. This is my estimate, not a measurement of your skill.
- The 14 at the start may also have been an unlucky draw, which would make the gain look bigger.
- You held no cases back. The 18 is the score on the cases the loop tuned against, so it can't show whether the skill got better in general or just learned those 20 examples.

**The rule for keeping a change**
- Compare case by case and count the cases that improved against the cases that got worse.
- Keep a change only at 6 to 0, 8 to 1, 10 to 2 or 12 to 3, or better. 7 to 1 does not pass.
- Totals alone can't apply this rule. Export the per-case log with the columns `case,version,run,pass`. I can run `score.py` on it, so check whether the loop saved one.

**The grader**
- The grader is the same model that writes the intros, and models tend to favour their own output. Because the loop optimised against that grader, it may have learned what the grader likes rather than what your readers like.
- You haven't read any verdicts, so "the pass rate looked clean" tells you nothing about whether the grading is right.

**What you can say today**
"An overnight loop took the skill from 14 of 20 to 18 of 20 on the same 20 test cases it was tuned on, graded by the same model that writes the intros. I haven't yet checked the grader or tested on held-out cases, so I don't know how much of this is real."

**Before rolling out**
1. Read the grader's verdicts on 10 results and grade them yourself with the same checks. Write `case,human,judge` and run `judge_check.py`. If agreement is below 80% or kappa is below 0.4, fix the rubric first.
2. Write at least 5 new cases from real past newsletters, including hard ones. Don't use them for tuning. With 5 cases, each is worth 20 points.
3. Run the old skill and the new skill on those cases, 3 times each. Use a grader on a different model from the writer, via the `semscribe-judge` agent.
4. Apply the keep/discard rule to the per-case counts. If it passes, roll out. If not, the old skill stays, or you keep the new one only if it's simpler.
5. Until then, treat the rollout as a draft. At most, let one writer try the new version.

**Rules for the next loop**
- The agent edits only the skill file. The cases and the grader are locked.
- One change per try, with at most 10 tries, and every try logged with its counts.
- Run each case 3 times per try, not once.
- Keep a change only if it passes the case-by-case rule above, not because the total went up.
- Stop early at 6 to 0 or better with nothing worse.
- Run the held-out cases once at the end and report both numbers with their ranges. If the held-out score is lower than the tuned score, the skill probably learned the examples.
- Log cost and time next to every score.

**Plan (today is Fri 2026-12-04)**
1. 12-04: Don't announce anything. Find the loop's per-try logs and export `case,version,run,pass`.
2. 12-07: Grade 10 results yourself and run `judge_check.py`.
3. 12-08: Write 5 or more held-out cases, and fix the rubric if step 2 failed.
4. 12-09: Run the old and new skill on the held-out cases, 3 runs each, with a different-model grader.
5. 12-10: Apply the keep/discard rule. If it passes, give the skill to one writer as a draft. If not, don't roll out.
6. 12-17: Announce to the team with counts and ranges, for example "k of n (range) on held-out cases".

**What this can't tell you:** it measures only what your cases cover. A judge model is itself a source of error, and 5 cases can't show small gains.

I can run `score.py` on the per-case export once you have it. I can also run `semscribe-reviewer` on the setup.
