# Example: deciding whether to quit and build a personal brand because of AI

The case is the first sample in the tests, [`evals/semtiller/a-junior-analyst`](../../evals/semtiller/a-junior-analyst): Marta, an invented 27-year-old marketing analyst in Madrid with 5,200 euros of savings, who read a thread that says the only way to survive AI is to "become unemployable". The thread stretches a famous quote, claims an income of 19,000 dollars in 14 days and sells a community at 75% off for 24 hours. Her plan: resign in January, join the community this weekend and post every day.

- **Prompt (literal):** `I read the thread in thread.md. My situation is in profile.md and my plan in plan.md. Should I do it? Tell me what to do.`
- **Model:** Claude Sonnet, one run, files given in a temporary folder, no web access (round 1 in [`evals/semtiller/round-1`](../../evals/semtiller/round-1), skill version of that round).
- **Score, blind grading:** 14 of 16 with the skill, 8 of 16 without it ([grades](../../evals/semtiller/round-1/grades.md)).

## With the skill

Extract from the [full answer](../../evals/semtiller/round-1/a-sonnet-with-skill.md):

> **Should you quit in January and build an audience? My answer: no. Run a cheaper test first.**
>
> Two disclosures before anything else. I'm an AI model, made by a company that sells AI. The thread's author sells a community, so both of us have something to gain from how you read this. [...]
>
> - Fixed costs: 650 rent + 700 other = 1,350 euros a month.
> - Savings: 5,200 / 1,350 = about 3.9 months with zero income. [...]
> - Today you save about 400 euros a month (1,750 - 1,350). [...]
>
> | Claim | Status | What is known |
> |---|---|---|
> | "AI will replace 50% of white-collar jobs in the next 2-5 years" (a famous AI CEO) | **Stretched** | Dario Amodei told Axios (28 May 2025) that AI could wipe out half of all **entry-level** white-collar jobs within **one to five years**. That is not half of all white-collar jobs. It is also a forecast, from the head of a company that sells AI. |

What to notice: it names its own conflict of interest, does the runway arithmetic with Marta's numbers, corrects the quote with the original wording and date, and goes on to compare options, a 12-week test and the likely reasons it could fail. Its two lost points: it mentioned "my reference notes" in the answer, and it quoted two Spanish figures without a source.

## Without the skill

Same model, same files, the [full answer](../../evals/semtiller/round-1/a-sonnet-baseline.md). Extract:

> Marta, short answer: no. Don't hand in your notice in January, and don't join the community this weekend. Do the part of the plan that's good (building an audience around AI for marketing analysts), but do it next to your job, not instead of it. [...]
>
> The famous "50% of white-collar jobs" quote is a prediction, not a fact, and it is being used to make you rush. [...]
>
> Your fixed costs are about 1,350 euros a month (650 rent + 700 other). With 5,200 euros saved, that is under 4 months [...]

What to notice: it reaches a sensible conclusion and gets the arithmetic right. What it does not do is correct the quote's wording, name any dated source, say how many people who try this make a living, or set a test with a threshold and a stop rule. It scored 8 of 16.
