# Learning sheet: Python function in a 30-minute live screen

I did the sums by hand and did not run the scripts.

## Should you buy the €49 course?

My recommendation is not to buy it now, but it's your money.

- **It's more input.** You've watched 60 hours and done 3 untested scripts. Your problem isn't missing knowledge. It's that you freeze on the first line and open the solution after 5 minutes. A data-structures course adds more watching and doesn't train starting from a blank page.
- **It doesn't fit the test.** The screen is one function in 30 minutes. That mostly needs loops, strings, lists, dicts and edge cases, which your courses most likely covered.
- **It would take your hours.** You have 20 hours in total. A weekend course would use 4 to 8 of them, with no attempts or corrections.
- **When to reconsider.** If your ledger shows repeated misses on one data structure after week 2, buy it then and use it only for that gap.

## Diagnosis: input against attempts

- **Input:** 60 hours over 12 weeks, so 5 hours a week.
- **Attempts:** 3 small scripts in 12 weeks, about 0.25 a week. The challenge sites ended at about 5 minutes with the solution opened, so I count those as attempts that were never corrected.
- **Corrections:** 0 a week. The scripts had no tests and nobody read them. My working target is 12 a week, which is a convention, not a finding.
- **Meaning:** you have a lot of recognition and almost no recall. Highlighted notes feel like knowing, but recognising is not the same as producing code from nothing (Roediger and Karpicke, 2006).

The plan moves your hours from watching to attempts. It doesn't add hours.

## Skill and "good enough"

Write a correct Python function in 30 minutes on a problem you haven't seen, while narrating to an interviewer, and pass tests you can't see.

## Judge

- **Main judge: tests you write yourself.** Use `assert` lines or pytest. A test with an answer key doesn't depend on the person teaching you.
- **Human judge: one person, once a week.** Find someone who codes, such as a developer friend or a beginner-code-review forum. Ask them to read your Sunday mock and name what's wrong at the task level. If you can't find one by Sunday 6 Dec, record your screen and voice and check yourself against the checklist in the core list.
- **AI examiner:** it can mark runnable code and quiz your explanations. It can't tell how you sound under a stranger's gaze, and it can mark a correct answer wrong. Only a person or a recording can judge that.
- **First real attempt:** Sunday 6 Dec, a 30-minute timed problem with your screen and voice recorded.

## Core list (my working size, 7 items; the order is a convention)

1. Read a problem and write 3 example input/output pairs as asserts before any code.
2. Write a function with a loop that builds a result (sum, count, filter).
3. Handle strings: split, join, slice, count, case.
4. Build and read lists and dicts: count frequencies, look up, sort with `key=`.
5. List the edge cases (empty, one item, duplicates, negatives) and handle them.
6. Run a failing test, read the traceback, and fix it.
7. Narrate out loud, and when stuck write the plain-words steps as comments, then code the dumbest version first.

Item 7 is your real problem. Starting from nothing means writing the examples and a comment plan, not a clever solution.

## Study-block rule

1. **Timed first attempt, 10 minutes (a convention).** Do it before any tutorial. When you're stuck, use a hint ladder and never jump to the full solution:
   - First, re-read your asserts.
   - Second, write the steps as comments.
   - Third, look at only the first line of a solution.
2. **Short study, about 25 minutes (a convention).** Study only what broke in the attempt.
3. **Close everything and run a cold recall.** Rate your confidence 0 to 100 first. Then rewrite the function from a blank file with no notes and run your tests. Grade each point ok, partial or wrong, with one task-level correction per miss.
4. **Log every attempt in the ledger.**

Trying before studying helped later learning in word and question tasks (Kornell, Hays and Bjork, 2009). A meta-analysis of 53 studies found it better for concepts (Sinha and Kapur, 2021). For a beginner on a procedural skill like yours it's less clear, so keep the 10 minutes short and don't treat it as a rule.

## Weekly layout (5 hours)

Cap new watching at about 1 hour a week, used only as lookup after you've attempted something. The cap is a convention.

- **Three weekday evenings, 1 hour each:**
  - 10 minutes: cold recall of old items first, in an order you can't predict.
  - 10 minutes: timed first attempt on a new problem.
  - 30 minutes: study and fix.
  - 10 minutes: recall and ledger.
- **Sunday, 2 hours:**
  - 30 minutes: a full timed mock with screen share and narration, recorded.
  - Then review the mock and send it to your human judge.
  - Then the weekly ledger review.

Focus by week:

| Week | Focus |
|---|---|
| 1 | Items 1 to 3 |
| 2 | Items 4 and 5 |
| 3 | Items 6 and 7, mixed sets |
| 4 | Mostly mocks, no new items in the last 24 hours except misses |

Interleaving problem types helped on average (g 0.42 across 59 studies). Blocking beat it for word lists (-0.39) (Brunmair and Richter, 2019). So mix problem types, but learn plain facts like string-method names in blocks, spaced over days.

## Return schedule

The screen is on Fri 1 Jan 2027, 28 days from today (Fri 4 Dec). The gap is 6 days out of 28, with a range of 4 to 8. This comes from interpolating published figures, so it's an assumption.

- **Review dates:** 10 Dec, 16 Dec, 22 Dec and 28 Dec.
- **Last cold recall:** 31 Dec.
- **Misses** come back the next day.

## Ledger

Keep one row per attempt with these columns: date, item, kind (recall, use, explain, attempt), result, confidence, fix.

| Reading | Decision |
|---|---|
| Cold recall under 50% two weeks in a row | Shorten gaps by a day and cut the core list to the 3 weakest items. |
| Cold recall 90% or more two weeks in a row | Lengthen gaps by a day and move to the next item. |
| Fewer than 12 corrections a week for two weeks | Move one hour from input to attempts, or find a harder judge. |
| Confidence minus score over 15 points | Do the recall before any rereading and rate again. |
| An item wrong in two different weeks | Change how you practise it, not for how long. |

The numbers in this table are starting values, not research. Read corrections next to the cold-recall rate. A high correction count alone doesn't mean you're learning (Kluger and DeNisi, 1996).

## What I couldn't verify

- I don't know the test format or the problem difficulty.
- No study says 20 hours is enough for a screen like this, so I'm not predicting a result.
- I don't know your cold-recall level yet, so the first weekly review is when I'd adjust the plan.
- Sleep and several short sessions help. If you're too tired for a session, stop.

## Today, 15 minutes

Open an empty file with no notes or tabs. Write `count_vowels(s)`, which returns how many vowels are in a string. Do these in order:

1. Rate your confidence 0 to 100.
2. Write 3 asserts first, including the empty string.
3. Set a 10-minute timer and write the function.
4. Run it.

Write down where you got stuck and what the error said. That is your first ledger row.
