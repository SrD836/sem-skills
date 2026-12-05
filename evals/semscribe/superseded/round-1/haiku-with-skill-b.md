I couldn't load the semscribe skill's phase files or its scripts. The `D:/` path needs approval and isn't in this environment, and the skill text didn't come through. So this is my own review, not a semscribe setup sheet. I can run the full phases, the reviewer, and the judge once the skill files are reachable.

**What you can claim**

Don't say "30 points better." The numbers are 14/20 (70%) to 18/20 (90%), which is a 20-point gain, and it's a net of 4 cases. What you can honestly say is: "On our 20 test cases, the pass rate went from 70% to 90% after an overnight automated edit. We have not yet checked that it holds on new newsletter topics or that the grader is reliable."

Several things weaken the number:

- **Selection on the test set.** The agent kept a change whenever the score went up on the same 20 cases it was tuned against. That's a ratchet, and with 6 kept changes it will pick up gains from luck and from fitting those specific cases.
- **Single runs.** Each case ran once per try. One intro's pass or fail can flip by chance, so 4 net cases is within the range that noise alone can produce.
- **Same-model grader.** The grader is the model that writes the intros, and models tend to favour their own output. A lenient or confused grader would inflate the score without anyone noticing.
- **Unread verdicts.** You don't know whether the grader's passes are real passes.

**Before rolling out to 5 writers**

1. Read the grader's verdicts for the before and after versions, especially the 6 cases that flipped. Check whether the grader's reasons match what a human editor would say.
2. Hand-read 5 to 10 intros from each version, blind to which is which. Does the new one read better, or just hit the grader's checklist?
3. Re-grade both versions with a judge on a different model family from the writer (for example, a Sonnet or Opus judge if the writer is Haiku). If the pass rates move a lot, the original grader was the problem.
4. Write 10 to 20 new test cases from topics not used in the tuning, and run both versions on them. This is the test that matters. If the gain disappears, it was overfitting.
5. Run each version several times per case (3 to 5) and report the spread, not just the average.
6. Look at the 6 kept edits. Remove anything that mentions specific past topics, names or examples, and check the intros aren't drifting in length or tone.
7. Pilot with 1 or 2 writers for a week before all 5.

**How to run the loop next time**

- **Split the cases before the run.** Fix a dev set (for the agent to tune against) and a held-out set (never shown to the agent). Accept a change only if the held-out score improves, not just the dev score.
- **Use a different-model grader**, blind to which version produced the output, with yes/no rubric questions, one sentence of reasoning each. Read a sample of its verdicts every run.
- **Repeat each case** 3 to 5 times, and log every run as a row `case,version,run,pass`. That's the format a scoring script needs to report counts and the decision.
- **Set a decision rule up front.** For example: accept only if the held-out pass rate rises by at least 10 points, the dev rise is not much bigger than the held-out rise, and no case that passed before now fails consistently.
- **Cap the iterations** and keep a log of every edit with its score, so you can see which change did what.

If you send me the 20-case results as a CSV in the `case,version,run,pass` format, I can give you a decision with counts. I can also draft the held-out set and the judge rubric once the skill files are accessible, so the reviewer and judge agents can run on them.
