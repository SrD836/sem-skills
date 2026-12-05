**Don't buy it.** Your problem isn't missing knowledge. You've done 60 hours of lessons and finished both courses. What's missing is practice turning a problem statement into code. Getting stuck on the first line and opening the solution after 5 minutes is a skill gap that more videos can't close. A data structures course would be more watching and highlighting, which is the habit that got you here. It also doesn't match the test: a 30-minute junior screen is almost always loops, strings, lists, dicts, sets, sorting, counting and edge cases. Trees and graphs are very unlikely. And a "weekend" course is about 16 hours, which is nearly your whole remaining budget. If you hit a specific gap in week 2 or 3, use a free resource for that one topic.

## Rules for all 20 hours

- **Stop watching and start writing.** About 90% of your time should be code you write yourself, and the rest is review.
- **Use the same routine on every problem.** This is what fixes the stuck-on-line-one problem:
  1. Write the function signature and a docstring in your own words.
  2. Write 3 examples as `assert` lines before any logic. Include one edge case: empty input, one element, duplicates, or negative numbers.
  3. Solve one example by hand and write the steps as comments.
  4. Turn each comment into code. The first version can be slow and ugly.
  5. Run your asserts and fix what fails.
- **Use a hint ladder instead of opening the solution at 5 minutes.**
  - 0–15 minutes: no help.
  - 15–25 minutes: read only a hint or the approach, not the code.
  - 25 minutes or later: read the solution, close it, and retype it from memory the next day.
- **Talk out loud while you code.** The interview is on a shared screen, and narrating is a skill you need to practice.

## Where to practice

- **Exercism's Python track** (free) is the best match for your screen. It gives you a function to complete and a hidden-feeling test file, and you run it with pytest.
- **Codewars 8 kyu to 7 kyu, or LeetCode Easy,** is good for extra volume. Stay on the easy problems.

## The 4-week plan

Each week has three 1-hour weekday sessions and one 2-hour Sunday session.

**Week 1: build the routine (untimed).**
- Weekdays: one easy problem per session, using the full 5-step routine. Pick problems on strings and lists.
- Sunday: do 2 more problems, then spend 30 minutes writing a pytest file for your CSV script. It's your only real code so far, and this practices reading tests.

**Week 2: dicts, sets and edge cases.**
- Weekdays: 1–2 problems per session. Focus on counting with dicts, de-duplicating with sets, sorting with `key=`, and string splitting.
- Sunday: do 3 problems. Then retype 1–2 problems from earlier that you needed the solution for.

**Week 3: add the clock.**
- Weekdays: 1 problem per session with a 30-minute timer, narrating aloud. Review for the last 20 minutes: what stalled you, and what would the first step have been?
- Sunday: do a full mock. Take 2 unseen problems at 30 minutes each, with a screen recording or a friend watching. Review the weak spots for the rest of the 2 hours.

**Week 4: simulate, then taper.**
- Weekdays: 2 timed mocks and 1 light session reviewing your notes on common patterns.
- Sunday: do 1 final mock, then stop. Spend about 30 minutes setting up your editor and Python environment and checking that you can run tests quickly. Rest before the screen.

## Interview-day habits

- Read the spec twice, then ask about edge cases out loud (empty input, types, duplicates).
- Write the simplest correct version first. A brute-force solution that passes beats an elegant one that doesn't.
- If you're stuck, say what you're thinking. Interviewers score that more kindly than silence.

## Track one number

Check how long it takes you to write your first line of real code on a new problem. If it falls from "stuck" to under 5 minutes by week 3, the plan is working. If you're still stuck on line one at week 3 after following the routine, tell me which problems, and we'll fix that specific gap.
