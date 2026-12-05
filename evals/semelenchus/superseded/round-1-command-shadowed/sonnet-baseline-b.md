**Don't buy it.** Your problem isn't missing knowledge. After 60 hours of courses you know enough syntax for a junior screen. What you haven't done is write code from a blank file and get it to work, and a 30-minute live test measures exactly that. Another course is more watching, which is what you've been doing for 12 weeks. The €49 is minor, but the 10 or more hours it would take out of your 20 are not. If the screen goes well, buy it afterwards.

Getting stuck on the first line is normal when you've only watched. You can recognize code but haven't practiced producing it. Practice fixes that, and 20 hours is enough to improve a lot. It won't make you fluent, but it can get you to solving easy problems in 30 minutes.

## Rules for every session

1. **Stop watching and highlighting.** All 20 hours go to typing code.
2. **Use a stuck protocol instead of opening the solution at 5 minutes.** Follow these steps in order and give each a few minutes:
   - Restate the problem in your own words.
   - Write 2-3 concrete examples with the expected outputs.
   - Solve one example by hand and note each step you take.
   - Turn those steps into comments, then write the code under each comment.
   - Write the dumbest version that works first (a plain loop, no cleverness).
   - Only after 20 minutes, look at a hint, not the full solution.
3. **Re-solve from scratch.** If you did need the solution, close it and retype the answer the next day without looking. This is what makes the practice stick.
4. **Write your own tests.** Your screen's tests are hidden, so get used to `assert` lines for normal cases and edge cases like empty input, one item, duplicates, and negative numbers. Many failures on hidden tests are edge cases.
5. **Talk out loud.** The interviewer is judging your thinking as well as the result, and partial progress while explaining counts.

## Where to practice

- **Exercism's Python track** is free and test-driven. It gives you a failing test file, and you make it pass, which is very close to your screen.
- **LeetCode Easy or Codewars (8-7 kyu)** are good for timed problems.
- Stay on easy problems. The screen is a junior one, so it will most likely cover strings, lists, dicts, loops, conditionals, sorting, and counting.

## The plan (3 × 1h weekday + 2h Sunday per week)

**Week 1: Fluency from a blank file**
- Weekday hours: 5-6 tiny functions per hour, about 10 minutes each. Cover string manipulation (reverse, palindrome, vowel count), list filtering and summing, and dict counting. Do them in a plain editor with no autocomplete if you can.
- Sunday (2h): do 3-4 Exercism exercises. Then re-solve the two you struggled with most.

**Week 2: The common patterns**
- Cover frequency counting with dicts or `Counter`, sets for duplicates, `sorted` with `key=`, parsing strings (`split`, `strip`), nested lists and dicts, and two-pointer or index loops.
- Weekdays: 2 easy problems per hour, using the stuck protocol and writing your own asserts.
- Sunday: one timed 30-minute problem, then an hour reviewing and re-solving. Spend the last 30 minutes on the problems you failed last week.

**Week 3: Simulate the screen**
- Do every session as a timed mock. Set a 30-minute timer, share your screen with a friend if you can (or record yourself), and talk out loud.
- Practice the interview routine each time: ask clarifying questions, state your approach, write the simple version, run it, then handle edge cases.
- Sunday: two mocks back to back, then review. Note which patterns still trip you up and drill those.

**Week 4: Sharpen and rest**
- Two mocks (weekday and Sunday), plus lighter review of your weak spots.
- Re-solve your earlier failures from scratch.
- Check your setup: the editor and Python version you'll use, the screen share, and what the interview platform looks like. Ask the recruiter what environment and tools they'll use, and whether you can run the tests.
- Do nothing heavy the day before, and sleep.

## During the screen itself

- If you're stuck, say what you're thinking and write the brute-force version. A working slow solution beats a blank screen.
- Run the tests early and often, and read the error messages. Reading tracebacks is a skill you can practice in weeks 1-3.
- Ask questions about the spec before you code.

I'd skip polishing your old scripts. One optional exception is adding asserts or a few tests to your file renamer as practice, but only if you have spare time. It's not a priority.

If you'd like, I can write a set of 15 or so warm-up problems for week 1, with test cases, so you can start tonight.
