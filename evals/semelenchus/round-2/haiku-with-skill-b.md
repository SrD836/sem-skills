## Short answer: don't buy the €49 course now

Your numbers say the problem is not missing knowledge. You have about 60 hours of input and no measured attempts or corrections:

| Measure (last 12 weeks) | Your number | Note |
|---|---|---|
| Input hours | ~60 | Video, notes, highlights |
| Scripts written | 3 | Never run against tests, never reviewed |
| Corrections | 0 | Nothing has told you where you were wrong |
| Cold recalls (no notes, no help) | 0 | Not yet tested |
| Corrections per 10 input hours | 0 | Target is well above this |
| Timed challenge attempts | Unknown, about 5 min each before you open the solution | Count these from now on |

I did these sums by hand. The gap is attempts under time pressure, and the first-line freeze. A "data structures in a weekend" course would add more input in the exact place you already have too much. For this screen you need about six structures used fluently: list, dict, set, str, tuple, and sorting with a key. Python's official tutorial and `collections` docs cover that. If the ledger later shows one specific structure you cannot use cold, look for a resource for that one item then.

## The plan

**Judge.** Your own test file, written from the problem statement before you code, including edge cases (empty input, one item, duplicates, negatives). That is the closest practice to hidden tests. Also get one live mock from a person (a developer you know, a peer, or a mock-interview service) by Sunday 20 December. If none is available, record yourself talking aloud and check it against a short checklist: did you restate the problem, name edge cases, plan before code, run the tests, and say the complexity?

**First real attempt:** Sunday 6 December, the first session below.

**Core list (actions, in order):**
1. Plan before code: restate the problem, write the signature and two examples as comments, and list edge cases. Start with the simplest correct version.
2. Write a function that loops over a list and returns a count, sum or filtered list, from a blank page.
3. Use a dict or set for lookup and counting, from a blank page.
4. Write a string function (split, strip, join, slicing), from a blank page.
5. Write a test file for one of your own functions and find at least one bug.
6. Read a failing traceback and fix the code within 5 minutes, without help.
7. Think aloud: say your plan in one sentence before the first line.
8. Timed run: 30 minutes, screen-shared style, talking aloud, recorded.

**Schedule (20 hours total):**

| Week | Sessions | Items | Checkpoint |
|---|---|---|---|
| 0 | Sun 6 Dec, 2 h | 1, 5 | Baseline: test one of your 3 scripts, log every bug |
| 1 | Mon 7, Tue 8, Wed 9 (1 h each), Sun 13 (2 h) | 1, 2, 5 | Timed attempt, logged |
| 2 | Mon 14, Tue 15, Wed 16, Sun 20 (2 h) | 3, 4, 6 | Live mock with a person by Sun 20 |
| 3 | Mon 21, Tue 22, Wed 23, Sun 27 (2 h) | 7, 8 | Second recorded mock, Sun 27 |
| 4 | Mon 28, Tue 29, Wed 30 (1 h each) | Review only | Last cold recall of misses, Wed 30 or Thu 31 (15 min) |

That totals 20 hours. The screen is 28 days after today (Friday 4 December), which is Friday 1 January 2027. Check the real date, since 1 January is a holiday in many countries.

**Each 1-hour session:**
- 25 min: practise one core item with no video. Write code, don't watch.
- 5 min: cold recall. Rate your confidence (0–100), then write the key points on a blank page.
- 25 min: a timed problem (30 min for later weeks). Write your own tests first, then code, talking aloud.
- 5 min: log each attempt in `ledger.csv` (date, item, kind, result, confidence, fix).

The 25-minute blocks, the 30-minute timed problems and the sessions per week are conventions, not research findings.

**Return schedule.** Your interview is 28 days away, so the gap between reviews is about 6 days (my estimate, interpolated from published spacing studies, not a measured optimum). Review dates: 10 Dec, 16 Dec, 22 Dec, 28 Dec, and a final cold recall on 31 Dec. Anything you miss comes back the next day.

**Mixing.** Shuffle old and new problems in each session, so you cannot predict which type comes next. This helps for similar problem types, but blocked practice works better for memorising lists of words, so do not apply mixing to plain word lists.

**Weekly decisions** (starting values, not research):

| Reading | Decision |
|---|---|
| Cold-recall rate under 50% two weeks in a row | Shorten the gap by a day and cut the core list to your three weakest items |
| Cold-recall rate 90% or more two weeks in a row | Lengthen the gap by a day and move to the next core item |
| Fewer than 12 corrections a week (convention) | Move one hour of input to attempts, or get a harder judge |
| Confidence minus score above 15 points | Do the blank-page recall before any rereading, then rate again |
| Same item wrong in two weeks | Change how you practise it (explain it aloud, rewrite it from scratch), not how long you spend |

**Sleep:** don't cram the night before. Sleep helps consolidate what you practised.

## What an AI examiner cannot judge

An AI can check code correctness and knowledge questions. It cannot judge how you sound under pressure, whether you talk while coding, or how you handle a hint. Those need a person or a recording.

## First action today (15 minutes)

Set a 10-minute timer. Solve this with no solution open: *given a list of numbers, return the second-largest distinct value, or `None` if there isn't one.*

- Minute 0–3: write the signature, two examples and edge cases as comments.
- Minute 3–5: if you have no code yet, write the slowest correct version.
- Before coding, rate your confidence (0–100). After it, log the result and the first thing that went wrong in `ledger.csv`.

That first log line is your baseline. It replaces "I have studied for 60 hours" with a number you can track.
