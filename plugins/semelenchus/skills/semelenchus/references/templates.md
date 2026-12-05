# Templates

## The learning sheet (`learning-sheet.md`, at most 45 lines)

```
Skill: <one sentence>            Good enough means: <observable, e.g. a 5-minute conversation, a passing test suite>
Needed on: <date or "no date">   Hours per week really free: <number, with the table if irregular>
Last <N> weeks: <h> hours of input, <a> attempts, <c> corrections  ->  <per week and per 10 hours>
Judge: <who or what>             First real attempt: <date, inside week 1>
Core list (actions, in order):   1. ... 2. ... 3. ...  (5 to 10)
Study block: <one item, 25 min as a convention>, then cold recall: confidence 0-100, blank page, grade, log misses.
Returns: <gap> days (range <lo>-<hi>), dates: <list>. Misses return next day. Mix old items first.
Ledger: ledger.csv. Weekly: stats + calibrate, five lines, one decision from the table.
Decision rules (starting values, not research): recall <50 % twice -> shorten gaps; >=90 % twice -> lengthen; <12 corrections a week twice -> move an input hour to attempts; gap >15 points -> recall before rereading.
Not verified: <list>
Today (15 minutes or less): <one action>
```

## Ledger columns

`date,item,kind,result,confidence,fix`

- `kind`: `recall` (cold, no notes), `use` (real situation), `explain` (out loud or on paper), `attempt` (first try before studying).
- `result`: `ok`, `partial`, `wrong`. A `partial` or `wrong` row needs a `fix`: what the correction was, in the learner's words.
- `confidence`: 0 to 100, written before the attempt.

## Examiner brief (what to give the examiner agent)

Give: the goal and its "good enough" definition, the core list, the date, the ledger path, and the learner's answers. Do not give: the tutor's lesson text, notes, links to the material, or the previous answers' marks if they would hint the answer.

## Rubric for grading one point

- **ok**: the learner produced it from nothing, correct in meaning and, for language or code, in form.
- **partial**: the idea is there but incomplete or with a form error that changes nothing important. Write what is missing.
- **wrong**: absent, reversed or wrong in a way that would matter in use. Write the correction.

Corrections name the task or the process ("the ending agrees with the subject, here it should be -an"), not the person. Never "good job" in place of a correction. If two readings of the answer are possible, grade the weaker one and say why.

## Examiner session script

1. "Rate from 0 to 100 how much of this you expect to get right." (log it)
2. "Write or say everything you remember about <item>, no notes, no hints." (wait)
3. Grade each point with the rubric. List the misses with one line of correction each.
4. "Now explain it to someone who knows nothing about it." (only when the item is a concept)
5. Log each point with `ledger.py add`. Give the next return date from the schedule.

## Weekly review (five lines)

1. Attempts and corrections this week, and the week before.
2. Cold-recall rate.
3. Calibration gap (confidence minus score, in points).
4. Items wrong in two different weeks.
5. One decision, from the table, with its number.

## Reviewer questions (yes or no, each needs evidence from the files)

1. Is there a judge that is not the teacher?
2. Is the first real attempt dated inside week 1?
3. Are hours of input and number of attempts both written down?
4. Does each study block end with a cold recall?
5. Is confidence rated before each recall?
6. Do the return dates come from the date the skill is needed?
7. Does the ledger show corrections and cold-recall rate side by side?
8. Does any rule promise a speed or a result?
9. Are conventions (25 minutes, 10 minutes, 12 a week) marked as conventions?
10. Are there misses with no fix?
