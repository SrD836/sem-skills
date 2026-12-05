## Short answer

**Don't buy the €49 course now.** Your records show about 60 hours of input and zero attempts that anyone checked. A weekend of data structures video adds more of the input you already have too much of. You freeze on the first line of a problem, and that is a practice gap, not a knowledge gap. If you later find a specific data-structure gap, a 25-minute reference read fixes it for free. Reconsider the course only if, after week 1, your blank-page recalls show a gap it covers, and it teaches through exercises that check your code, not through video alone.

## What the numbers say

- Input: about 60 hours over 12 weeks, so about 5 hours a week (from your report).
- Attempts that were judged: 0 (your scripts were never tested and nobody read them).
- Corrections: about 0 a week. The skill's convention is about 12 a week, which you are far below.
- Coding challenges: you stop at about 5 minutes, before any test runs. Your bottleneck is the start, not what you know.

So the 20 hours should move almost entirely from watching to attempting, with a judge on every attempt. I did these sums by hand. My estimate for the plan: about 16 timed attempts and about 12 cold redos, all checked by a test or a person.

## The skill to build

**Solve a small Python function from a written spec, out loud, in 30 minutes, against tests you have not seen.**

"Good enough" (my convention, not a standard): by the last mock, you pass the examples and at least 3 of 5 unseen cases, and you say what you are doing at each step.

## Judges

- **Tests:** your own tests are not enough, since you write them to match your code. Ask a developer friend or a peer from a Python community to write 5 unseen test cases per problem. That is the hidden-test situation.
- **A person:** the same peer watches your mock recording with a checklist (see below). An AI examiner can grade code that runs, but it cannot judge how you talk through a problem, so use a person for that part.

## Core list (ordered, 10 actions)

1. Restate the spec and write 2 examples with expected outputs before any code.
2. First-line protocol: within 3 minutes, write the `def` line with type hints and a docstring, even if the body is a placeholder.
3. Brute force first: a working loop in 10 minutes, then improve it.
4. Use built-ins without looking them up: `dict`, `set`, `Counter`, `defaultdict`, `enumerate`, `zip`, `sorted(key=...)`.
5. List edge cases (empty, one item, duplicates, missing key) and write each as an `assert`.
6. Run the examples after every change, and read the traceback before editing.
7. Say one sentence per step out loud.
8. State the time complexity, and swap a list for a set or dict when it matters.
9. Read files and CSVs: `with open(...)` and `csv.DictReader`.
10. Write `pytest` or `unittest` tests for a function you wrote.

Weeks: W1 = items 1–3, W2 = 4–6, W3 = 7–8, W4 = 9–10 plus full mocks.

## Weekly schedule (same shape every week)

| Slot | Time | What you do |
|---|---|---|
| Mon, Tue, Wed | 60 min each | 10 min timed attempt at one problem (judge: its tests). 25 min study block on the one step that broke, using a reference or one example, **no video**. 10 min blank-file redo of a similar problem, no notes. 5 min log and confidence. 10 min rewrite your failed attempt cleanly. |
| Sunday | 120 min | 30 min timed mock, out loud, screen-recorded. 30 min peer reviews the recording against the checklist. 30 min blank-page recall of the week's misses. 30 min log review and next week's plan. |

Week 1, Monday is your baseline: record how many minutes it takes you to write the first line. Week 1 Sunday's mock is your first real judged attempt.

**Mock checklist for the peer:** Did they restate the spec? Did they say what they were doing? Did they run the examples? Did they handle an edge case? What did they do when a test failed?

## Ledger and weekly decisions

Keep `ledger.csv` with one row per attempt: date, item, kind (attempt, redo, mock), result (passed tests out of total), confidence before (0–100), fix.

Each Sunday, check:

| Reading | Decision |
|---|---|
| Blank-page redo passed under 50% two weeks in a row | Cut the item to its smallest version and repeat it next week. |
| Confidence minus result over 15 points | Do the blank-page redo before you look at any example, then rate again. |
| Same step breaks in two different weeks | Change the practice (say it out loud, write it on paper), not the time. |
| No mock recorded in a week | That week did not happen. Schedule the mock before anything else. |

## Last 3 days

- No new items. Only redo your misses, one blank-page redo a day.
- One last full mock on day 26 or 27, out loud.
- Sleep. The skill's evidence says consolidation happens overnight, so don't cram the night before.

## What I can't tell you

I can't tell you that 20 hours will get you the job. Pass/fail depends on the company's bar and the other candidates. What the plan can change is whether you freeze in the first three minutes, and that is what you should measure.

## Start today (15 minutes)

Write down the time you think you'll need to write the first line of a simple function: a guess, in minutes. Then tomorrow's Monday session will tell you how far off you were.

If you want, I can act as the examiner for your blank-page redos and grade the code you write, or set up `ledger.csv` with you.
