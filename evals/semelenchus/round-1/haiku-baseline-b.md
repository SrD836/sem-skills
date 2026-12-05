## Short answer: don't buy the €49 course

You've already done about 60 hours of video, and the gap you describe is not knowledge. You freeze on the first line of a problem, and you have never run code against tests or had anyone read it. Another course adds more of the input you already have a lot of. Your bottleneck is producing code under mild pressure, and only practice builds that.

If you later find a specific gap, such as not knowing how dictionaries or slicing work, look up that one topic in the free Python docs. Don't buy a weekend course for it.

## What the screen probably tests

Based on your description, the interviewer will give you a function spec and examples, you'll write the function, and hidden tests will check edge cases. What matters:

1. Turning a spec into code without freezing.
2. Handling edge cases: empty input, duplicates, zero, `None`, and strings with unusual characters.
3. Talking through your thinking while you work.

Plain Python with lists, dicts, sets, string methods, loops, and sorting covers most junior screens. You don't need data structures theory to pass one.

## Your 20 hours (5 hours/week, 4 weeks)

Your schedule: three 1-hour weekday evenings plus a 2-hour Sunday session.

**Rules for every session**
- **No videos during practice.** Watching is not practice.
- **Start with a blank file.** Write the function signature and a docstring first.
- **Stuck for 10 minutes?** Write the dumbest possible version, even a brute-force loop. Then improve it. A working ugly function beats a blank screen.
- **Never open a solution before you have a real attempt.** If you do peek, close it and retype the solution from memory the next day.
- **Use `assert` or pytest.** Write your tests from the examples before the function, so you know what "done" means.
- **Say your plan out loud** before you type. In the interview you'll talk anyway, so practice it now.

**Week 1: Fill the blank-page gap (5 h)**
- Mon/Tue/Wed (1 h each): 3–4 small exercises a session on strings, lists, dicts, and loops. Examples: count words, reverse a list without `[::-1]`, find the most frequent item. Use Exercism's Python track or Codewars.
- Sun (2 h): Pick 3 problems. Time yourself: 20 minutes max per problem, then check against tests. Log time-to-first-line; that's your key metric.

**Week 2: Common patterns (5 h)**
- Same weekday structure. Focus on: counting with dicts or `collections.Counter`, sorting with `key=`, set membership, two-pointer or sliding-window problems on strings or lists, and string parsing.
- Sun: One 45-minute timed set of 3 problems, then 15 minutes reviewing what you got wrong and why.

**Week 3: Your own code and first mock interviews (5 h)**
- Weekdays: Take your three existing scripts. Add pytest tests for each, then refactor one function. Someone has to read your code eventually, and this is your first real review.
- Sun: Two 30-minute mock interviews. Have a friend, a peer, or a recording of yourself play the interviewer. Talk aloud the whole time, and ask clarifying questions about inputs and edge cases.

**Week 4: Taper and simulate (5 h)**
- Mon/Tue (1 h each): Redo the three problems you failed most in Week 2 and Week 3, from scratch.
- Wed (1 h): One final timed mock with a fresh problem.
- Sun (2 h): Light review only. Reread your practice log, then do one easy warm-up problem. Stop at least 12 hours before the interview.

## Practice log (keep it simple)

Record, for every problem: date, problem name, minutes to first line, minutes total, all tests passing (yes/no), and what tripped you up. Your time-to-first-line should drop over four weeks. That's your evidence that the plan works.

## What to expect in the real session

- **Ask questions first.** "What should happen with an empty list?" is a good question, not a sign of weakness.
- **Say your approach before coding.** A short "I'll loop once and keep a count in a dict" gives the interviewer something to follow.
- **If you're stuck, say so and describe what you're trying.** Interviewers usually give hints to people who think out loud. They rarely do it for people who go silent.

If you tell me the exact format (the platform, whether pytest is allowed, and the language version), I can suggest a more specific set of practice problems.
