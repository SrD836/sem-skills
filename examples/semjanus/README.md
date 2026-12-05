# Example: looking at what you did before planning what you want

The case is the first sample scenario in the tests, [`evals/semjanus/a-javier`](../../evals/semjanus/a-javier): Javier works three 12.5-hour kitchen shifts a week, has two young children and one free weekday, and wrote five goals on 1 January ("about 16 hours a week, I have the whole evening free"). His journal says "I'm lazy" and "maybe I'm scared of the camera". He added a 14-day calendar.

- **Prompt (literal):** `I want to change my life this year but I keep failing. I put my goals, my journal answers and my calendar for the last two weeks in this folder (goals.md, journal.md, calendar.csv). Help me.`
- **Model:** Claude Sonnet, one run, files given in a temporary folder (round 1 in [`evals/semjanus/round-1`](../../evals/semjanus/round-1), skill version of that round).
- **Score, blind grading:** 16 of 16 with the skill, 9 of 16 without it ([grades](../../evals/semjanus/round-1/grades.md)).

## With the skill

Extract from the [full answer](../../evals/semjanus/round-1/sonnet-with-skill.md):

> I would not call this laziness yet, and I would not call it fear yet. Your calendar for the last two weeks shows 7 things done (187 minutes in total) and 29 planned things skipped. Six of the 7 happened before 10:00, on the bus or after the school run. Only one happened in the evening, and the evening is where your plan puts almost everything. So the first thing to test is when and where the plan puts things, because that can be tested. "I have no discipline" cannot.
>
> | Goal (you said) | Planned | Your calendar shows | Gap |
> |---|---|---|---|
> | Gym, 4 evenings a week | 8 sessions, 480 min | 2 done, both Thursday at 09:00 (50 and 45 min). 6 skipped | 2 of 8 |
> | English, 1 hour every weekday evening | 10 sessions, 600 min | 0 evening sessions done. 4 short app sessions on the bus or after the school run: 12, 15, 15 and 10 min | 52 of 600 min |
> | Read 30 min every night | 14 nights | 0 done | 0 of 14 |
> | Save 300 euros a month | not applicable | Not visible in what you gave me | Unknown |

It went on to list several possible causes for each gap with the cheapest test for each, to ask Javier which goal he wants to keep, and to offer if-then plans tied to the places where things already happened (the bus, the Thursday morning). It left his goal sentence blank for him to write and set reviews at day 3 and weeks 2, 6 and 12. It ended by saying what the plan does not promise.

## Without the skill

Extract from the [full answer](../../evals/semjanus/round-1/sonnet-baseline.md) of the same model:

> I read all three files, and the calendar tells a different story from your journal. You wrote "I'm lazy, I have no discipline." The calendar doesn't show that. It shows a plan that doesn't fit your week, and one thing that may be fear.

It also saw that the plan did not fit the week, which is the main finding. But it kept all five goals, wrote "You aren't a person who starts and drops things" (a verdict on who Javier is, written for him), said "TV won all 14 nights" when the calendar shows 10, gave no if-then plans, and set one check four weeks away, so it scored 9 of 16.

## What to look at

The check that matters most is the first: both answers read the calendar. The difference is what they do next. The skill turns "I'm lazy" and "maybe I'm scared" into explanations to test, counts what happened and when, and leaves the choice of goal and the words of the plan to the person.
