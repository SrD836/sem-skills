# Worksheets

Copy the block you need into the answer and fill it with the user's numbers. Keep the headings: `plan_lint.py` looks for them.

## 1. Inventory (phase 1)

CSV for `decay_audit.py`, one row per thing that can decay. Cover eight areas so nothing hides: body, home, money, people, work, skill, belief, system (checklists, automations, routines, agents).

```
item,category,last_touched,cadence_days,matters,upset,falls_in_90d,minutes_per_session,sessions_per_month,owner,expires
Sales pipeline,work,2026-11-25,7,5,5,y,60,4,me,
Backup job,system,2026-08-10,30,4,5,y,15,1,,
Business licence,other,2026-01-15,365,5,5,y,60,1,me,2027-01-15
Guitar,skill,2026-05-01,7,2,3,n,20,8,me,
```

Ask for dates the user can check (a calendar, a file date, a sent-mail folder), not for their memory. If they do not know `last_touched`, leave it blank and say the item has no evidence of upkeep. Put every renewal, key, licence or certificate date in `expires`.

## 2. The 90-day test (phase 2)

For each item: "If nobody touched this for 90 days, what would start to fall apart, and how bad is it?"

| item | what breaks in 90 days | how bad (1-5) | who notices first | decision |
|---|---|---|---|---|

Then the two questions from the post: "Does this actually matter to me?" and "Would I be upset if this fell apart?" Two noes mean the item is a candidate to abandon: cancel it, sell it, shut it down, tell the five people who use it.

## 3. Two lists (phase 2)

```
## Maintain
(items that stay, with the dose in section 4)

## Let rot
- <item>: decided <YYYY-MM-DD>, why, what I accept losing, revisit <YYYY-MM-DD>
```

A "let rot" item without a date and a named loss is not a decision, it is drift.

## 4. Smallest effective dose (phase 3)

| item | cadence | dose | trigger | owner | floor (worst week) | how I will know it worked |
|---|---|---|---|---|---|---|

- Cadence: a day and a slot ("Friday 15:00"), or an event ("the day the invoice arrives"). Never "when I feel like it".
- Dose: the least that you believe keeps it alive. Start lower than feels right; a plan you skip is worth zero. Say it is a hypothesis.
- Floor: what you do in a week with the flu. One line, five minutes.
- How I will know: a number you can read in four weeks (messages sent, days since last backup, hours of practice logged).

## 5. Budget and slack (phase 4)

```
## Budget
Upkeep planned: X h/week of Y h/week available, utilisation Z %.
```

Run `slack_calc.py --capacity Y --committed X`. If utilisation is above 80 %, the sheet must say what leaves.

## 6. Reviews: systems need systems (phase 5)

```
## Reviews
- Every week: delete anything on the to-do list I know I will not do.
- Every 3 months (next: YYYY-MM-DD): cross out checklist items that no longer apply; check every automation and agent still runs and still does what it was built for.
- Every year (next: YYYY-MM-DD): does the whole system fit the life I have now?
- Rule for deleting: an item not done in 90 days is deleted or moved to Let rot, not carried over.
```

## 7. Pre-mortem (phase 6)

"It is a year from now and this failed. Write down all the reasons." At least five lines, at least two about upkeep (got bored, no time to keep it current, did not foresee the support load, renewal missed, nobody owned it). Then one of: accept the cost and add it to the budget, change the plan, or do not start.

## 8. Maintenance sheet (the final output)

```
# Maintenance sheet: <what> (<date>)

## Maintain
| item | cadence | dose | owner | floor |
|---|---|---|---|---|

## Let rot
- <item>: decided <date>, accepts losing <what>, revisit <date>.

## Budget
Upkeep X h/week of Y h/week, utilisation Z %.

## Reviews
<the three review lines and the deletion rule, with dates>

## Pre-mortem
1. ...
2. ...
3. ...

## Open questions
(numbers the user must supply, and anything that is outside what the skill can judge)
```

Run `python scripts/plan_lint.py sheet.md` before delivering it.
