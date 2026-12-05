**Don't buy the course.** You have about 60 hours of video and can't write a first line under time pressure. More content won't fix that. What's missing is practice writing code while someone watches, and the course would take hours that belong to that practice. It's also not a weekend's worth of material for a junior screen, and €49 is not the bottleneck.

Revisit the decision only at the end of week 2. If your mock reviews show one specific gap, such as how a dict or set behaves, look up that single topic for free in the Python docs or a short video. Buy a course only if it covers that exact gap.

## The 20-hour plan

**Rule for these 4 weeks:** no new videos. When you want to learn something, you solve a problem with it.

**Weekday sessions (3 × 1 hour per week)**
- 5 min: rewrite a small function you've already written, such as your CSV reader, from memory, without looking.
- 40 min: two timed problems, 20 minutes each. Use Easy-level Python exercises (Exercism, Codewars 7–6 kyu, or LeetCode Easy).
- 10 min: for each problem, write one sentence on what stopped you.
- If you have no working code after 12 minutes, read one hint. Don't read the solution.

**Sunday sessions (2 hours per week)**
- 30 min: a mock interview. Pick a problem you haven't seen, set a 30-minute timer, and talk out loud the whole time. Ideally a friend or a recording does this with you.
- 60 min: review. Close the solution, rewrite your answer from scratch, and add 3 tests with pytest.
- 30 min: pick the next week's focus from what failed.

**Week by week**

| Week | Hours | Focus | Goal by end of week |
|---|---|---|---|
| 1 | 5 | Fix the freeze. Easy string and list problems only. Practice the opening routine below. | First line of code within 3 minutes, most of the time |
| 2 | 5 | Core structures: dicts as counters, sets for "seen", `sorted(key=...)`, slicing, comprehensions | Solve Easy problems in under 15 minutes |
| 3 | 5 | Patterns: two pointers, sliding window, prefix sums, stacks, simple recursion, basic loops over nested lists or dicts. Add pytest tests to your CSV script as a portfolio item. | Medium problems solved with at most one hint in 30 minutes |
| 4 | 5 | Taper. Redo your failed problems from scratch with no notes. Do two full mocks under exact conditions. No new topics in the last 2 days. | Two clean mocks, and sleep |

**Opening routine (use it every time, in the real screen too)**
1. Read the problem twice. Restate it out loud in your own words.
2. Ask about edge cases: empty input, duplicates, negative numbers, very large input, and what to return when nothing matches.
3. Write 2–3 example inputs and expected outputs as comments.
4. Write the naive, slow version first. A correct slow answer beats a blank screen.
5. Run the examples. Then improve it, and say what you're changing and why.

The point is to get a working naive version by minute 10–12. Most of your freeze comes from waiting for the perfect first line.

**Before the screen, ask the recruiter:** which Python version, whether you can run code, whether you can use the docs or search, and whether the editor autocompletes. Then practice in a plain editor with no autocomplete, since that's probably what you'll face.

If you have to choose between two things in any week, choose timed writing over watching.
