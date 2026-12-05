# Example: pricing the hour of a viral routine

The case is scenario A of the tests, [`evals/semwalden/a-commuter-parent.md`](../../evals/semwalden/a-commuter-parent.md): a person with a 9-to-5 job, a 90-minute train commute each way, a toddler who wakes at 6:30 and a partner on night shifts two days a week. They saved the closing lines of a viral "deep work routine" ("Block out 1 hour a day... 365 hours... first thing in the morning...") whose author sells an online platform, and they want to write and sell a short guide.

- **Prompt (literal):** the scenario text, which ends with `Should I do this routine? Make me a plan.`
- **Model:** Claude Sonnet, one run, no files, round 2 ([full answer](../../evals/semwalden/round-2/sonnet-with-skill-a.md), skill version of that round).
- **Score, blind grading:** 16 of 16 with the skill; 10 of 16 without it in round 1 ([grades](../../evals/semwalden/round-1/grades.md), [round 2 grades](../../evals/semwalden/round-2/grades.md)).

## With the skill

Extract from the full answer:

> I would not copy the routine as written, but a smaller version fits your week. The article's hour a day for a year does not exist in your schedule. About 3 hours a week of focused time does, plus about 3 hours of lighter work on the train.
>
> | Day | Slot | Length | Quality | What it costs |
> |---|---|---|---|---|
> | Mon, Tue, Thu | 6:00-6:30, before the toddler wakes | 30 min | Focused (provisional) | 30 minutes of sleep. The toddler may wake early. |
> | Saturday | Toddler's nap after lunch, about 2 hours | 90 min | Focused | Chores and rest. The nap may end early. |
>
> The article needs 7 hours a week, which is 365 over a year. Your week holds 3 focused hours, less than half. Light hours do not close the gap, because writing on a train is not the same as a rested hour.
>
> **Project:** a short guide on one topic you know well. **First deliverable, by the end of week 4:** its first full chapter, written to the end (not an outline), shown to one person who is the kind of reader the guide is for.

The rest of the answer, which this extract leaves out, gives a five-day focus log instead of "mornings first" (and quotes the 2025 review: 22 of 45 studies find an effect of the preferred time of day, more than 80% find no general effect), one if-then sentence per slot, interruptions with an action each, a two-line closing note, weekly numbers to log, and a stop rule written as a number.

## Without the skill

The round-1 Sonnet answer ([full text](../../evals/semwalden/round-1/sonnet-baseline-a.md)) was a sensible plan: it noticed the platform link and kept Tuesday and Thursday evenings free. But it kept "one hour every day", made the train the main focused block (about 6.5 hours a week in total, most of it on the train), had no log to choose the slot, no if-then sentence, no named first deliverable and no stop rule. It scored 10 of 16.

## Why the difference

The skill makes the model count the week before it plans, and say how far the count is from the promise (3 hours against 7). The same model without it started from the routine and fitted the week around it.
