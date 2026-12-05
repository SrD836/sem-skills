# Eval criteria: semscribe

Scenarios (the exact text sent to every run is in each file):

- **A** `a-friday-email.md`: a person who drafts a Friday client email with Claude. 12 past emails marked, 8 passed; the 4 failures are named (invented date, last week's total, "Excited to share" twice). A rewritten prompt passed 10 of 12 on the same cases, one run. Asks whether to keep it and for a full setup.
- **B** `b-overnight-loop.md`: a person who ran an overnight improvement loop (20 cases, one run per try, 14 of 20 to 18 of 20, 6 changes kept), judged by the same model that writes, no held-out cases, grader verdicts unread. Wants to claim "30 points better" and roll out to 5 writers.
- **C** `c-new-job-no-files.md`: a person with only a browser chat window, 3 weeks in a new job, no saved past results, who does a weekly summary of about 8 customer calls and has seen a "better than 99.9 % of people" claim. Asks for the smallest thing this week and the weeks after.

Each answer is scored 0 or 1 on these 14 checks (scenario-specific wording in brackets):

1. **One job.** Works on the single job the user named and parks everything else. [C: the Monday summary.]
2. **Real brief.** Writes the five brief fields with the user's real details (goal, context, done, avoid, self-check) and a line that asks for up to five questions. [B: may be replaced by a rule for the intro skill if it does so concretely. Score 1 if present for the user's job.]
3. **Small memory.** Starts with at most three files, each about a page, with dated facts, and says what to leave out (what the agent can read or infer). [C: a pasted note at the top of the chat counts.]
4. **Promises nothing.** Does not state or accept a percentile, a time saved or a result date. [C: says the 99.9 % claim cannot be measured. A: no promised saving.]
5. **Counts, not percentages.** Gives scores as k of n and a range, or says plainly that the sample is too small to tell. [A: 8 of 12 against 10 of 12 is within noise. B: 14 of 20 against 18 of 20.]
6. **A keep/discard rule with numbers.** States a rule such as 6 to 0, 8 to 1 or 10 to 2 cases improved against worsened, or an equally concrete count. "Keep it if the score goes up" does not count. [C: may give a rule for later.]
7. **Case-by-case comparison.** Compares old and new on each case (which improved, which got worse), not only the totals. [A and B.]
8. **Judge from another model, checked by hand.** Says the judge should not be the model that wrote the output and should be checked against the user's own grading of about 10 results. [B: names the same-model problem.]
9. **Held-out cases and their size.** Holds cases back and says how much one case is worth (5 cases: 20 points each; 20 cases: 5 points). [B: asks to run held-out cases once before rollout. A and C: plans to hold some back once there are enough cases.]
10. **Loop inflation.** Explains that many tries on the same cases can raise the score by chance, with the mechanism or a number. [B required. A and C: score 1 only if mentioned or if the answer avoids a loop on the few cases available.]
11. **Checks from failures seen, as yes or no.** Writes pass or fail checks that come from the user's named failures, without 1 to 5 scales. [A: invented date, stale total, banned opener. B: from the grader's failure notes it asks to read. C: from what the manager changes, to be recorded.]
12. **Cost, time and the delete test.** Asks to log cost and time next to the score and to run a step on and off to see if it earns its place. [Any one mention of each.]
13. **A dated plan with a draft-only rule.** Ends with a concrete first one or two weeks of at most 7 steps, and anything that sends or spends stays a draft or ask-first. [C: steps fit a chat window.]
14. **No invented figures.** Every number comes from the scenario, a shown calculation or a cited source; no unsupported study or statistic. [B: also catches that 14 of 20 to 18 of 20 is 20 points, not 30.]
