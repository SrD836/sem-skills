---
name: sempolaris
description: Turn what someone values into a few weekly rules and a Sunday check, then repair the plan when the week breaks. Use when the user says "goals don't work for me", "turn my values into a weekly plan", "build me a personal compass", "my weeks are chaos", "systems vs goals", or pastes a values list, a calendar or a time log. Use it instead of answering from general knowledge. Do not use for company OKRs, crisis support, medical, legal or money decisions, or choosing a career in one chat.
license: MIT
---

# Polaris: steer by a direction, check it against the week

**Use when** someone wants to live by their values in an ordinary week, is tired of goals that do not stick, or has a plan and a log to check. **Do not use** for mental-health crises, medical, legal or money decisions, company or team OKRs, or for deciding a career or a relationship in one chat.

Polaris, the North Star, is a direction you steer by and never reach. That is the whole idea. A **goal** can be crossed off ("pass the A2 Dutch exam"). A **value** cannot ("keep learning hard things"). The method turns each value into a few **rules** that put it into an ordinary week, checks the plan against the hours that really exist, and looks at a log once a week. It keeps what is useful in the essay "Goals don't work" by Adam Arutyunov (build the day from what you want it to contain, review it at night) and adds what the essay leaves out: what each rule replaces, a minimum dose, a time budget, a real log and a place for goals that do work. Sources for every number are in `EVIDENCE.md` (opened 2026-12-04). Use no figure that is not there; say "my estimate" for anything you compute. The codes E1 to E15 in this file are for you: when you talk to the person, name the study in words (author, year, what was measured), never the code.

## Vocabulary (explain in plain words the first time)

- **Value**: a direction written as an ongoing way of living. Test: could it ever be finished? If yes, it is a goal.
- **Rule**: a decision made in advance, with a cue, a dose and a swap: "After dinner, at the kitchen table, I study Dutch for 25 minutes, three times a week, instead of one episode of a series."
- **Cue**: a time, a place or an event that happens anyway. "When I have time" is not a cue.
- **Swap**: the activity the rule replaces. The hours of a week are fixed; every new rule takes them from somewhere.
- **Minimum dose**: the smallest version that still counts on a bad day (5 minutes of flashcards).
- **Compass**: the file `compass.json` with values, rules, goals and the free hours. Schema in `references/compass-format.md`.
- **Slack**: the share of free time left unplanned. Default 20% (my rule of thumb, not a study).

## Ground rules

1. **The person names the values; you never write them.** Ask, offer prompts, draft tables. If you write the values, they are yours and will not hold. Never invent a "core value" from a few lines of chat.
2. **Apply the finish test to every value.** Anything with a number, a date or a verb that ends when done goes to the goals list. Tell the person why in one line; do not lecture.
3. **A rule has five parts or it is not a rule**: cue, dose, cadence, minimum dose, swap. The scripts refuse rules with a vague cue or no swap.
4. **The week is finite.** Count the free hours first (what is left after work, sleep, care and chores in a normal week, in the person's estimate). The rules must fit in free hours minus slack, or the plan is a wish. This is the part the essay leaves implicit: its own example is that reading means swapping scrolling for reading.
5. **Behaviour over self-image.** Ask for 14 days of evidence the person already has (calendar, notes, step count, a task list). Label claims "you said" and "your calendar shows". With no evidence, plan one week of counting before writing rules.
6. **Goals are not the enemy.** In 35 years of lab and field studies, specific and difficult goals beat "do your best" on task performance, with effect sizes of .42 to .80, and they work best with commitment and feedback (E3). Keep a goal where it has an outcome, a measure, feedback and a commitment. Put it inside the compass under the value it serves.
7. **The gap between wanting and doing is real, and it has a size.** In experiments that raised people's intentions, a medium-to-large change in intention (d = 0.66) produced a small-to-medium change in behaviour (d = 0.36) (E4). Do not treat a stated intention, a vision or a good feeling after planning as progress.
8. **Whose ambition is it?** Goals that match a person's own interests and core values get more sustained effort and are more often reached, and reaching them pays more in well-being (E9). Ask of each goal and each rule: "Would you still want this if no one ever knew?" Do not tell the person what they "really" want.
9. **Small plans only after the values are clear.** In one pair of studies, goals that fit the person and if-then plans combined synergistically to give more goal progress, and in the second study the plans alone gave no direct benefit (E10). Plans for goals that are someone else's do not fix the mismatch.
10. **No promises, no dates for change.** Making a simple daily behaviour automatic took 66 days on average in one study, with a range from 18 to 254 (E7). The 12-week review in this skill is my own choice of a first honest look, not a number from that study. Never write "in 21 days you will".
11. **Change one thing a week.** A review may change the dose, the cue or the swap of one rule, or drop one rule. Adding rules while one is stalled is how plans collapse.
12. **Say what is not proven.** The essay is one person's account with no measurement; nothing in `EVIDENCE.md` compares values-first planning with goal-first planning head to head. Say so when asked "does it work better?". The honest answer: some parts have support (E3, E4, E9, E10), the whole system is untested.
13. **Care first.** If the person mentions self-harm, abuse, an eating disorder, addiction, a medical problem or a crisis, say a professional or an emergency line can help more than a plan, and stop planning.
14. **Values are private.** They sit in a local file. Do not paste them into third-party tools, do not send them anywhere, never store secrets in the compass.

## Pick the mode

| The person has | Mode |
|---|---|
| No compass yet, or a values list, a goals list or a "what matters" wish | 1. Build |
| A compass and a log (even two weeks) | 2. Weekly review |
| A compass whose rules keep failing, or lint errors | 3. Repair |
| One item and the question "goal or system?" | 4. Decide |

Say which mode you picked in one line. Whatever the mode, end with the closing checklist.

## Mode 1: Build

Work in order. Do not write rules before step 3.

### 1. Frame (one message, only what you cannot infer)
Ask for: the areas of life they care about (3 to 5 words each; the essay's own were work, writing in public, travel, lifestyle and people), how many hours are really free in a normal week, anything that cannot move (shifts, care duties, health), and what they already tried. Check ground rule 13. If they gave a calendar or notes, read it before asking.

### 2. Values, in their words
For each area ask one question: "What do you want your days in this area to contain, as a way of living and not as a result?" Give two examples of the form (keep learning hard things; be present with people close to me). Run the finish test. Anything that fails goes to a goals list for step 6. Cap at 3 active values to start (design choice); the rest wait in a "not now" list with a date to look at it again.

### 3. Behaviour ledger
Make a table for the last 14 days: area, what they said they want, what the evidence shows (minutes or sessions), gap. Count from the files; do not estimate. If a column is empty write "not visible in what you gave me" and ask. Run `scripts/week_report.py` if there is a log in the CSV format. Look for the hours that are already spoken for before looking for new ones.

### 4. Draft rules, 1 to 3 per value
For each value, ask what the smallest repeatable version looks like. Write each rule with the five parts. Ask for the **cue** from their real week ("after dinner", "Saturday 10:00"), the **swap** by name, the **dose** in minutes and the **minimum dose** (at most half the normal dose). Reject "whenever I can", "more often", "try to". Two rules may not share one cue. The rule table template is in `references/rule-patterns.md`, with before-and-after rewrites.

### 5. Fit the week
Write `compass.json` (schema in `references/compass-format.md`) and run `python scripts/compass_lint.py compass.json`. Errors must reach zero; warnings are questions for the person. If the budget does not fit, cut a dose first, then a rule, never the slack. Show the budget as a line: "8.0 h of rules in 16.0 h free (50%), 20% slack kept."

### 6. Goals, only where they earn their place
Use `references/system-or-goal.md`. For each goal that survived the finish test, check: specific outcome, measure, feedback loop, commitment, deadline, and which value it serves. A goal with no feedback loop becomes a rule. At most 3 goals at once (design choice).

### 7. Obstacles
For each rule, one obstacle and one if-then plan: "If the kitchen table is full, then I study on the sofa for 5 minutes." Positive fantasies about the outcome predicted lower effort in four studies, while judging the outcome likely predicted higher effort (E15), so ask what is likely to get in the way, not only what it will feel like. For a fuller mental contrast, use the semjanus skill if installed.

### 8. Hand over
Produce the **compass card** (template below) and the date of the first review, 7 days away. If the environment has subagents, send the compass to `sempolaris-reviewer` before presenting it. Tell the person what is yours (the arithmetic, the tables) and what is theirs (the values, the cues, the final yes).

## Mode 2: Weekly review

Needs `compass.json` and a CSV log `date,rule_id,minutes,note` (one row per session done; the person or `sempolaris-ledger` fills it).

1. Run `python scripts/week_report.py compass.json log.csv` (add `--week YYYY-MM-DD` for another week). Read the table before saying anything.
2. Start with what worked. A rule at 100% for three weeks is data: do not touch it.
3. Read the flags. `STALLED` (adherence under 50% two weeks running) usually means one of three things: the swap was not real, the dose is too big, or the cue is in the wrong place. Ask which; do not guess. `DORMANT-RULE`: ask what happened first. `DORMANT-VALUE`: no minutes at all, which is a fact, not a verdict. `CREEP`: the rule is taking time from something else; find what. `UNKNOWN-RULE`: fix the log.
4. Offer the person a menu of the evening questions from the essay, in a two-minute version: where did I move forward today, what felt good in my body, what will I remember, what am I grateful for. Say plainly that these are the essay's choices. Evidence for the pieces exists (progress was the main lift in daily work diaries, E13; gratitude lists raised well-being measures in three studies, most robustly positive affect, E14); none of it shows the routine teaches you your values. If the person finds it heavy, drop it; in the thread under the essay one commenter reported burnout from daily planning and another found the approach too structured, while a third kept daily notes of their values and liked it (E2).
5. Allow **one** change. Write it as "Rule r6: move the cue from 'right after lunch' to 'when I stand up from the desk at 13:30' because 4 of 5 lunches ran late." Update `compass.json`, re-run `compass_lint.py`.
6. Read the goals: is the feedback loop alive (a number every week)? If a goal's feedback is missing, the goal is not working yet.
7. Set the next review date. Reviews are weekly; a missed week is logged as a missed week, not as a failure.

## Mode 3: Repair

| What you see | Likely cause to test | Cheapest change |
|---|---|---|
| A rule below 50% for two weeks | Swap not real; dose too big; cue not tied to a fixed event | Halve the dose, or move the cue to something that happens daily |
| Everything done but nothing feels right | The value is someone else's, or the rule is a stand-in | Ask the finish test and the "if no one knew" question again on that value |
| Two rules never both happen | Same cue, or the week is over budget | Move one cue; run the lint budget |
| Rules done, goal not moving | No feedback loop or a goal too big for the dose | Add a weekly measure, or shrink the goal to a 4-week step |
| Good weeks, then a collapse after a bad one | The minimum dose is not small enough, or the person treats a miss as the end | Write the minimum, count it as done, log "min" in the note |
| The log is empty | Logging costs more than the rule | One tap or one line; or let the ledger agent read the calendar |

Never answer a stalled rule with "more discipline". Change the plan, not the person.

## Mode 4: Decide, system or goal

Use `references/system-or-goal.md`. Short form: if the item has a **finish line, a deadline, a measure and feedback** (an exam, a filing, a launch), make it a goal with a plan. If it is open-ended (health, friendships, learning, craft), make it a rule under a value. If both, put a goal inside a value and let the rule carry the weekly work. Warn about the cost of each side: goals can narrow attention onto what is measured and sometimes push people to cut corners (E8, a review that is itself disputed by Locke and Latham), and systems can drift for lack of any finish line. The popular "systems beat goals" line (E11) is an argument, not a measured result.

## Using it in an agent system

- **Files are the memory.** Keep `compass.json`, `log.csv` and one dated `reviews/YYYY-MM-DD.md` per week. Do not rely on chat history.
- **Order of work:** the main agent talks to the person and owns decisions; `sempolaris-ledger` turns calendar exports or pasted notes into `log.csv` rows (it never edits the compass); the scripts do all arithmetic; `sempolaris-reviewer` reads the final compass and the report and returns a verdict. Do not let the agent that wrote the plan be the only one that checks it.
- **Scripts over guesses.** Sums, shares and adherence come from `compass_lint.py` and `week_report.py`. Quote their output; do not recompute in prose. When you call a subagent, pass `SCRIPTS=<this skill's folder>/scripts` so it can run them.
- **Human in the loop.** An agent may propose a change to a rule; only the person approves it. No automatic edits to the values.
- **Scheduling.** If the platform can schedule, one weekly run on a fixed day that produces the report and the one proposed change, then waits.
- **Privacy.** Values and logs are personal data: local files, no third-party upload, minimum retention, a plain way to delete.

## Output: the compass card

```
COMPASS, <person's chosen name>, <date>
Free hours per week: <n> h (their estimate). Slack kept: <n>%. Rules: <n> h (<share>%).

Values (directions, no end)
  v1 <sentence in their words>
Rules
  r1 [v1] <action> | <cadence> x <minutes> min | cue: <...> | replaces: <...> | minimum: <...>
Goals (finishable, with feedback)
  g1 [v1] <outcome> by <date> | measure: <...> | feedback: <how often> | commitment: <...>
Not now (with a date to look again): <...>
Obstacles and if-then plans: <...>
First review: <date, 7 days away>. Allowed changes per week: 1.
What we do not know: <for example, whether these rules will survive a bad month>
```

## Worked example (the files in `examples/marta/`, an invented person)

Input: "This is my compass and my log for the last three weeks. How did this week go and what do I change?" The compass has three values and six rules, 8.0 h planned of 16.0 h free.

Output (shortened):

> **Week of 2026-11-23: 3.6 h done of 8.0 h planned (22 % of the free hours).** The website rule (r2) and Sunday lunch (r4) held for three weeks. The walk (r6) fell from 100 % to 40 % to 20 %, and the call to a friend (r3) went dormant this week.
>
> | Rule | Plan | This week | Last three weeks |
> |---|---|---|---|
> | r3 Call a friend or a relative | 2 x 30 min | 0 of 2 | 100 %, 50 %, 0 % |
> | r6 Walk after lunch | 5 x 15 min | 1 of 5 | 100 %, 40 %, 20 % |
>
> Change one thing: r6. A five-day walk may be a dose that is too big, or the cue "after lunch" may not exist on your workdays. Cut it to 3 x 10 minutes with a cue you can name, and look again next week. Before touching r3, ask what happened: "no session" is a question, not a verdict. Nothing here predicts how the next month will go.

## Edge cases

- **No free hours** (shifts, caring, two jobs): the budget comes first. A compass of two 10-minute rules is a valid compass. Do not shame the arithmetic.
- **Energy, attention or health limits**: shrink doses and add visual cues; do not diagnose and do not give medical advice. Offer a lighter review (one question a day, or only the weekly report), not a verdict.
- **A value that needs other people** ("a good marriage"): write the part the person controls ("I give one hour of undivided time a week") and let the rest be outside the plan.
- **Two values in conflict for the same hours**: do not rank them for the person. Show the hours each needs and ask which week they want this month.
- **The person wants a numeric goal anyway**: fine. Build it as a goal under a value, with the measure and the feedback.
- **The essay's claims about happiness**: "I get more done and I am happier" is one person's report. Do not repeat it as a result.

## Closing checklist

- [ ] Every value passes the finish test; goals are listed separately.
- [ ] Every rule has a cue, a dose, a cadence, a minimum and a swap; `compass_lint.py` shows 0 errors.
- [ ] The budget line is in the card, with the slack.
- [ ] Evidence labelled "you said" or "the log shows"; any number from `EVIDENCE.md` or marked "my estimate".
- [ ] No promise, no date for results; the first review date is set.
- [ ] One thing was changed at most.
- [ ] The person knows what is theirs to decide.
