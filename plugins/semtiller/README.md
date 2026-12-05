<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semtiller.svg" alt="semtiller: what it does and how it scored with and without the skill" width="560">
</p>

# semtiller

<!-- glance -->
**What you get:** A calm review of a career or income decision prompted by AI news: what is measured, who sells what, the options compared and a cheap test with a stop rule.

**Measured:** On a new case (a paralegal told to quit and become an AI consultant), Haiku passed 8 of 8 checks with the skill and 4 of 8 without it; Sonnet 8 of 8 against 3 of 8. One case, one run per cell, graded blind; details in [evals/semtiller](https://github.com/SrD836/sem-skills/tree/main/evals/semtiller).

**Install in Claude Code:**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semtiller@sem-skills
```

**Or download:** [semtiller.zip](https://semanalia.com/skills/semtiller.zip) · **From the post:** [Does Becoming "Unemployable" Save You From AI?](https://semanalia.com/posts/006-hussain-ibarra/) · **Worked example:** [see the full case](https://github.com/SrD836/sem-skills/blob/main/examples/semtiller/README.md)

> **You ask:** A viral thread says I must build a personal brand or become irrelevant, and that I should quit now. I have 18,000 euros saved and 2,400 euros of monthly costs.
>
> **You get:** Do not quit on the strength of the thread: 18,000 / 2,400 is 7.5 months of runway. The thread's claims are marked unverified, the course it sells is named, and a 10-week test with an affordable loss and a stop rule replaces the leap.
<!-- /glance -->

Review a career or income decision made out of fear of AI. It separates what has been measured from what is promised, checks the quotes and numbers behind the fear, asks how many people try something and fail, shows who sells what, keeps what is good in the advice, compares your options by cost and reversibility, and designs a cheap, time-boxed test with a stop rule before you take the leap.

From the Semanalia post [Does Becoming "Unemployable" Save You From AI?](https://semanalia.com/posts/006-hussain-ibarra/), which reads and fact-checks Hussain Ibarra's X article "How smart people will succeed in the next 10 years". The article says AI will take so many jobs that you should build a personal brand and your own business. The fact-check found a useful core (initiative can be exercised inside a job, small tests beat big bets) wrapped in a stretched quote, unverified income stories and two sales offers with deadlines. This skill is the checking turned into a procedure. A tiller is the bar that steers a boat; the point is that you steer, not fear and not an ad.

## What it does

1. **Intake.** Asks up to five short questions (country, role, runway, what you are considering, what you read) and does the arithmetic with your own numbers.
2. **Claims against evidence.** Marks each claim as checks out, checks out with a caveat, contradicted, unverified or sales, with a source and a date, and checks the exact wording of quotes.
3. **Exposure is not displacement.** Places you without drama and separates fear from what has been measured, with the dates of the figures.
4. **Base rates.** Puts the reference group next to the success story and says "no published rate" when there is none.
5. **Follow the money.** Names who profits if you believe the advice, including deadlines and guarantees.
6. **What the source gets right.** Keeps what is worth keeping, with its limits.
7. **Options, compared** by gain, risk, reversibility and cost to test, always including "stay and grow" and "do nothing for now".
8. **A cheap test.** An affordable loss, a time box, a metric with a threshold, a stop rule and an owned channel, followed by a pre-mortem.
9. **Agency inside the job:** two or three small things to do in the next 30 days.

It ends with a fixed report: bottom line, claims table, where you stand, what holds up, options table, the test, the pre-mortem and what would change its mind.

## Before and after

We tested it (one run per case, so treat the numbers as a sanity check, not a benchmark) on two sample situations and one question with no files, with Claude Haiku and Claude Sonnet, graded blind on 16 checks per answer. Without the skill the models gave kind, cautious advice ("keep your job, test on the side") but mostly skipped the checks: 22 and 26 points out of 48. With it they scored 38 and 45 out of 48: they corrected the stretched quote, did the runway arithmetic, named who was selling, compared options and proposed a test with a stop rule. The skill did not help the smaller model on the question with no files (8 out of 16 with it, 9 without), and part of the gain comes from the dated facts the skill carries, not from better reasoning. The scenarios, the checks, the raw answers and the scores are in [`evals/semtiller`](https://github.com/SrD836/sem-skills/blob/main/evals/semtiller/README.md); a worked case is in [`examples/semtiller`](https://github.com/SrD836/sem-skills/blob/main/examples/semtiller/README.md).

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semtiller@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semtiller/` (with its `references/` folder) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semtiller.md).

Then ask: "Review my plan to quit and build a personal brand because of AI" or paste a thread or a course pitch and ask "Is this legit, and what should I do?"

## Limits

- It does not know your situation beyond what you tell it. Savings, dependants, health and your local labour rules change the answer; it asks, and it cannot check your answers.
- The data in `references/evidence-and-base-rates.md` are from 3 December 2026 and some come from summaries, not the original source (see [`EVIDENCE.md`](EVIDENCE.md)). Labour-market data change often: if your assistant can search, it should check for newer data.
- There is no published rate of how many people who follow one influencer's recipe make a living. The skill says so and gives the nearest base rates (creators, self-employment), which come from other times and places.
- It is not financial, tax or legal advice. It does not quote self-employment fees or benefits; it sends you to a professional in your country.
- A small model may follow only part of it when the question is short (see the test results).
- The latest changes after the fidelity review were not re-tested.

## Inspired by

- [grill-me / grilling](https://github.com/mattpocock/skills) by Matt Pocock (MIT): interviewing the user about a plan one decision at a time before giving an answer.
- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered steps with a fixed output and evidence required before claiming something.
- Gary Klein's pre-mortem and Saras Sarasvathy's affordable-loss principle, which are methods in the literature, not skills.

No text or code was copied from these projects.

## Evidence

The facts, quotes and base rates the skill relies on, with their sources, dates and how each was checked, are in [`EVIDENCE.md`](EVIDENCE.md). The main ones: Axios and Fortune (what Dario Amodei actually said, May 2025, and how he reframed it in May 2026), Anthropic (March 2026), Stanford Digital Economy Lab (August 2025), the Yale Budget Lab (updated 1 December 2026), the OECD Employment Outlook 2026, the ILO (May 2025), Pew Research (June 2026), Goldman Sachs Research (April 2023) and Hamilton (2000) on the earnings of the self-employed, plus Klein (2007) and Sarasvathy (2001) for the methods.

License: MIT · Author: Semanalia
