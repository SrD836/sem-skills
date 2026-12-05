# Short answer

**Don't buy the course now.** Your 12 weeks show a shortage of attempts that someone corrected, not a shortage of input. You have a 30-minute screen in 4 weeks, so the 20 hours go to timed attempts against tests you can't see.

## The numbers (done by hand, since I didn't run the scripts)

| | Your last 12 weeks | Reference |
|---|---|---|
| Input (videos) | 60 h, so 5 h/week | |
| Real attempts | 3 scripts plus a few challenges, roughly under 1 a week | |
| Corrections (an attempt showed an error and you fixed it) | About 0. No tests were run and nobody read your code. Opening the solution after 5 minutes is input, not a correction. | The "12 a week" is my working convention, not a finding. |

Feedback is among the strongest influences on learning, with a mean effect of 0.79 over 196 studies. Practice tests also beat restudying (Roediger and Karpicke, 2006). Your routine of watching, taking notes and highlighting produces the feeling of knowing, not the ability to start from a blank line. Getting stuck on line one fits that pattern.

A "data structures in a weekend" course is more input. If it takes the weekend it advertises, it would use a large share of your 20 hours. I don't know its content.

**When to revisit:** after week 2, check your ledger. If you've missed the same data-structure operation (dict, set, sorting) in two different weeks, and the official Python docs plus a fix-and-retry haven't solved it, the course becomes a reasonable option. It's your money, and I'm not saying never.

## Learning sheet

**Skill:** write a working Python function in 30 minutes, on screen, against unseen tests, while talking to an interviewer.
**Good enough:** pass the tests of a typical easy problem and narrate what you're doing. I'm assuming the problems are loops, strings, lists and dicts. I don't know your screen, so please ask the recruiter what the format covers.
**Hours:** 5 a week, 20 in total (three 1-hour weekday evenings and 2 hours on Sunday).

**Judges (none of them is the course):**
- **Unit tests.** For every problem, you or the examiner write hidden `assert` tests, and the machine decides pass or fail.
- **A person.** A developer friend, a mock-interview partner, or a code review on Python Discord or r/learnpython. They read one recorded mock solution and say what's wrong with the task, not with you. **First human review by day 7.**
- **AI examiner.** Use it for knowledge items and runnable code. It can't judge how you sound or think under observation, and it can mark a correct answer wrong. Treat surprising corrections as claims to check.

**First real-situation attempt:** a 30-minute timed mock with screen recording, thinking aloud, and hidden tests, on day 2 or 3 at the latest.

**Core list (actions, ordered; 5 to 10 items is a working range):**
1. Turn a problem into a function signature plus 3 example `assert`s before writing any body.
2. Loop over a list or string and build a result (count, sum, filter).
3. Count or group with a dict.
4. Handle edge cases: empty input, one item, duplicates.
5. String tools: split, join, strip, lower, slicing.
6. Sort with `key`, use a set, write a list comprehension.
7. Run the tests, read a traceback, fix the line.
8. When stuck: write plain-English steps as comments, then the slow version, and say the plan out loud.

**Weekday evening (60 min):**
- **10 min:** rewrite one old solution from a blank file, with no peeking.
- **10 min:** first attempt at a new problem for today's item. This 10 minutes is a convention. For you it replaces "open the solution at 5 minutes".
- **25 min:** study only what broke, with a hint or the docs rather than the full solution. Then close everything. 25 minutes is also a convention.
- **10 min:** cold recall of the item. Rate your confidence 0 to 100 first, then write it from nothing and run the tests.
- **5 min:** ledger row (date, item, result, confidence, fix).

**Sunday (2 h):**
- 30 min timed mock with recording.
- 30 min reviewing the misses against the recording and tests.
- 30 min mixed set, old items first, in unpredictable order.
- 20 min weekly review (attempts, corrections, cold-recall rate, confidence gap, one decision).
- 10 min spare.

**Four weeks:**
- **Week 1:** items 1 to 3. Baseline mock on day 2 or 3. Human review by day 7.
- **Week 2:** items 4 to 5. Add 3 asserts to your CSV script and get a person to read it.
- **Week 3:** items 6 to 7. Two full mocks.
- **Week 4:** no new items. Mixed sets and mocks only. In the last 24 hours, do only your misses, and sleep.

**Returns:** a missed item comes back the next day. After that, gaps are about 5 to 7 days. That is my estimate from interpolating published spacing data between a 1-week and a 1-year delay. It is an assumption, not a measured optimum.

**Weekly decisions (starting values, not research):**
- Cold recall under 50% two weeks running: cut the list to your 3 weakest items.
- 90% or more two weeks running: move on to the next item.
- Under 12 corrections a week: shift input hours to attempts.
- Confidence minus score over 15 points: recall before any rereading.
- The same item wrong in two different weeks: change how you practise it, not how long.

**Not verified:** the format of your screen, and whether this will be enough. I can't predict that. The first recalls will feel bad, and a blank page is the measurement, not a failure.

## Do today (15 minutes or less)

Set a 10-minute timer with nothing else open. Take this problem: "return the largest number in a list, without using `max()`." Write the signature, three `assert` examples, and as much body as you can. Save the file. That is your baseline, and the first ledger row.

If you'd like, I can create `ledger.csv`, write the hidden tests for each core item, and quiz you cold as the examiner. Tell me your date for day 28 and I'll turn the return gaps into calendar dates.
