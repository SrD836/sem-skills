**Don't buy the course.** Your 60 hours were all input, and you have 3 small attempts, none with tests or a reader. Getting stuck on the first line after 12 weeks of courses isn't a knowledge gap. You haven't practised turning a problem statement into code, and you haven't had feedback. A data structures course would add more input, and a junior screen on a 30-minute function mostly tests loops, strings, lists, dicts, sorting and edge cases. You've already seen all of those. If you want the course, revisit it after the screen.

## What you're training

**Skill:** write a working Python function in 30 minutes, aloud, against tests you haven't seen.

**Judge:** tests that pass or fail. For the first two weeks I'd use a site that ships test files you run locally (Exercism's Python track works this way), so you don't need the solution to know whether you're right. Later you'll write your own tests, because that's what the hidden ones will check.

## Core list

These are the things the examiner will test cold, with no notes:

1. Restate the problem with 2 examples written by hand before any code.
2. Write the signature and a stub that returns something, within 2 minutes.
3. Loop over a list or string and build a result.
4. Count and group with a dict or set.
5. Sort with `key=`, and use slicing and string methods.
6. List edge cases (empty, one item, duplicates, case, negatives) and write 3 `assert` checks.
7. Read a traceback and fix the error without opening a solution.
8. Talk through your thinking while you work.

## 28-day plan (5h/week: 3×1h on weekdays, 2h on Sunday)

**The stuck rule, from day 1.** You don't open the solution at minute 5. When you're stuck:
1. Write one input and its expected output as a comment.
2. Write the steps in plain words as comments.
3. Turn the first comment into one line of code.
4. Don't open the solution before minute 25, or before you have a wrong attempt that runs.

After you read a solution, close it. Redo the problem from a blank file 1 day later, then 3 days later, then 7 days later. A problem counts as learned only when you pass it from blank.

**Week 1: baseline and basics (strings, lists, loops)**
- Evening 1: three easy problems, cold, 20 minutes each. This is your baseline. Log it. Don't judge it.
- Evenings 2–3: 2 problems each, using the stuck rule, plus a 10-minute log entry.
- Sunday (2h): a first mock screen of 30 minutes (an easy problem, timed, talking aloud, screen recorded). Then 30 minutes reviewing the recording and the misses. Then 1 hour redoing misses from blank.

**Week 2: dicts, sets, sorting**
- Same pattern, with problems about counting, grouping and sorting.
- One evening: add pytest tests to your CSV script, including an empty file and a bad row. This is where you learn to write tests.
- Sunday: a mock screen on an unseen problem, then redos.

**Week 3: edge cases and text parsing**
- Every problem starts with the edge-case list (core item 6) before you write code.
- Add one more thing to your CSV script, such as a summary function, and write the test first.
- Sunday: a mock screen, ideally with a friend or a peer on a forum watching live. Nobody has read your code yet, and a human reader will find things the tests won't.

**Week 4: simulation only**
- Mon/Wed/Fri: one timed 30-minute problem each, under screen-share conditions.
- Sunday (a week before the screen if your date allows): a full mock, then fix only the recurring misses.
- Final 2 days: redos of problems you already solved, and no new material.

## Ledger

Keep one row per attempt: date, problem, type (cold, redo or mock), result (ok / partial / wrong), minutes, cause of the miss, and when it comes back. A plain CSV is fine, and the skill's `ledger.py` can read it for the weekly review.

## Targets

These are my guesses, not measured limits. By the end of week 4:
- 3 of 4 unseen easy problems pass in 30 minutes.
- You have a runnable first version by minute 15.
- You've gone 2 or more weeks without opening a solution before minute 25.

If week 1 shows you fail even the easiest problems, we shift week 2 to more basics, not more advanced topics.

## Next steps

- I can hand the day-1 baseline to the `semelenchus-examiner` agent, with only the goal, the core list and your date. It tests you cold and grades each point.
- Once the learning sheet is final, I can run the `semelenchus-reviewer` agent on it to flag what's likely to fail before you commit.
- Anything that spends money or sends something (the course, a forum post for code review) stays your decision.

Do you want the baseline test first, or the reviewer pass on the plan?
