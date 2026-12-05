## Short answer: don't buy the course yet

The problem you describe is not missing knowledge. You have about 60 hours of input, and you still freeze on the first line of a challenge. Watching and highlighting feel like learning but mostly build recognition: you can follow an explanation without being able to produce the code cold. A €49 course on data structures is more of the same input. Data structures you need for a junior screen (list, dict, set, string methods, sorting with a key, a little `collections`) are covered in the official Python docs for free. Keep the €49 in your pocket and revisit it only if the first week's tests show a specific structure you don't know.

## What the screen is testing

Your 30 minutes will probably go like this: read the spec, ask one or two clarifying questions, write the function, check it against examples, and fix what fails. So you are practicing (a) turning a spec into a first line, (b) writing working code while talking, and (c) debugging under observation. Practice those three, not content.

## The 20 hours

Your week: three 1-hour weekday evenings plus a 2-hour Sunday, so 5 hours a week. The 28 days run from Dec 4 to Jan 1, which is four weeks, with the holidays in the last one. The plan keeps every session timed and out loud.

**Rule for every problem:** if you have written nothing after 5 minutes, do not open a solution. Instead write, in this order:
1. The function signature and a docstring with the spec in your own words.
2. Two or three example calls with expected outputs, as `assert` lines.
3. The dumbest version that could pass them, even a nested loop.

Then run it. Only after a failing test may you look at anything else, and then only the failing line.

**Week 1, Dec 4–10 (5 h): baseline and your own code**
- 3 problems, 25 min each, no notes, no hints. Log time-to-first-line and pass/fail. This is your real starting number.
- 1.5 h: write pytest tests for your CSV reader and file renamer, then fix what they expose. Your scripts have never been run against anything, so this is the cheapest evidence you can get about yourself.
- Done when: you have a baseline and at least one bug fixed by a test you wrote.

**Week 2, Dec 11–17 (5 h): short drills with the 5-minute rule**
- About 10 small problems, 15–20 min each, on strings, counting with dicts, sorting with `key=`, and slicing.
- After each, write one line: what made you stuck, if anything.
- Done when: you start writing within 5 minutes on most problems.

**Week 3, Dec 18–24 (5 h): timed sessions that look like the screen**
- Three 30-minute mock sessions. Set a timer, read a spec aloud, narrate what you are doing, write tests before code. A friend or a recording of yourself counts.
- 1 h on a one-page reference you write from the docs (built-ins and `collections`), not from a course. Use it only to fill gaps the mocks reveal.
- Done when: you finish at least two mocks with all examples passing.

**Week 4, Dec 25–Jan 1 (5 h, lighter over the holiday)**
- Dec 27 and 29: one full mock each, same format as the real screen.
- Dec 31: 20-minute warm-up, then stop. Sleep matters more than one extra problem.

## What to track

Log every drill in one row: date, problem, minutes to first line, solved without help (yes/no), all tests passed (yes/no). The target is first line within 5 minutes on at least 4 of 5 problems by Dec 24. If the numbers don't move by Dec 18, we change the drills, not the hours.

## Next steps

- I can run the `semelenchus-examiner` agent for your baseline: it gets only the goal, the core list and the date, and grades you cold. Tell me when you're ready to start.
- Once this sheet is drafted, I can run the `semelenchus-reviewer` agent on it to find weak points in the plan.
- I haven't set up a ledger file yet. Say the word and I'll create one so the weekly numbers are kept.
