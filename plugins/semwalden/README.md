<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semwalden.svg" alt="semwalden: what it does and how it scored with and without the skill" width="560">
</p>

# semwalden

<!-- glance -->
**What you get:** A priced, testable plan for a protected block of focused time on a project of your own, and a check of what a viral routine is really selling.

**Measured:** On a new case (a teacher with 40 free minutes a night and a 299 euro course on offer), Haiku passed 6 of 8 checks with the skill and 2 of 8 without it; Sonnet 7 of 8 against 2 of 8. One case, one run per cell, graded blind; details in [evals/semwalden](https://github.com/SrD836/sem-skills/tree/main/evals/semwalden).

**Install in Claude Code:**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semwalden@sem-skills
```

**Or download:** [semwalden.zip](https://semanalia.com/skills/semwalden.zip) · **From the post:** [Can One Hour Every Morning Change Your Life?](https://semanalia.com/posts/005-dan-koe-deep-work/) · **Worked example:** [see the full case](https://github.com/SrD836/sem-skills/blob/main/examples/semwalden/README.md)

> **You ask:** A thread says 1 hour every morning for a year changes your life. I have a job, a 90-minute commute, a toddler and a partner on nights.
>
> **You get:** Your real week holds about 3.5 hours, so 42 hours in the first 12 weeks, not 365; one project with a first deliverable, a finished if-then sentence, and a four-week test with a stop rule.
<!-- /glance -->

Test a plan to protect a daily block of focused time for your own project, or a viral routine you are thinking of copying ("1 hour every morning", "deep work routine"). It counts the hours you really have, picks one project with a first deliverable, chooses the slot from your own data, sets a four-week test with a stop rule, and says what the author of the advice sells.

From the Semanalia post [Can One Hour Every Morning Change Your Life?](https://semanalia.com/posts/005-dan-koe-deep-work/), which reads and fact-checks Dan Koe's article "The deep work routine that changed my life (1 hour every morning)". The article promises that 365 hours of focused work will change your life. The fact-check found that protecting a small, fixed block is sound, that the count of 365 hours does not match the article's own time frame, that "do it in the morning" has no general rule, and that the business recipe rests on one person's story and on a platform he sells. This skill turns the sound part into a procedure and the rest into questions it asks before it plans.

The name comes from Thoreau, who wrote in *Walden* that the cost of a thing is the amount of life required to be exchanged for it. The skill prices an hour in that way before it promises anything.

## What it does

1. **Reads the claim.** What the routine promises, what it asks for, what proof it gives and what its author sells.
2. **Prices the hour.** Builds your week from your own numbers and gives hours per week and per 12 weeks. A year of daily hours is 365 only if every day is used; six months is about 182.
3. **Picks one project** you can show to someone in four weeks, with a first deliverable.
4. **Chooses and protects the slot.** A five-day focus log instead of "mornings are best", a finished if-then sentence, three interruptions with an action each, a two-line closing note, and a floor for bad days.
5. **Checks the leverage claim** (only for plans about money): the arithmetic with your own numbers in a low, middle and high case, and a case where the result is zero.
6. **Checks the source:** what it sells and what it leaves out.
7. **Sets a four-week test** with weekly inputs (sessions, minutes, things finished), a review date and a stop rule written as a number.

With no plan yet, it asks five questions and gives a short plan.

## Before and after

We tested it on three requests (a parent with a long commute and a toddler, a person who wants to quit a job on the strength of a viral thread, and a nurse on rotating shifts asking whether mornings are really best), with Claude Haiku and Claude Sonnet, graded blind on 16 checks per answer, one run per case. Without the skill the models gave sensible general advice: 25 of 48 for Haiku and 28 of 48 for Sonnet. With it they scored 36 and 45 in the first round (the table, the raw answers and the scores are in [`evals/semwalden`](https://github.com/SrD836/sem-skills/blob/main/evals/semwalden/README.md)). After fixing what the grader found (blanks left in the if-then sentence, files named in the answer), a second round scored 45 and 48 of 48, which is not independent evidence because the fixes were written after reading failures in the same three cases. A later fidelity review added five more edits that have not been run. A worked case is in [`examples/semwalden`](https://github.com/SrD836/sem-skills/blob/main/examples/semwalden/README.md). One run per cell, so treat the numbers as a sanity check, not a benchmark.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semwalden@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semwalden/` (with its `references/` folder) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semwalden.md).

Then ask: "Should I follow this routine? Here is my week" or "How do I protect an hour a day for my project?"

## Limits

- It plans from what you tell it. It cannot see your real week, your contract or your savings, and it will ask when a number it needs is missing.
- The evidence behind each step is modest and is listed with its limits in [EVIDENCE.md](EVIDENCE.md). Nothing in it shows that a given length of daily block, or a given time of day, produces a better result.
- It does not forecast income, validate a business idea, or give medical, legal or tax advice. If you describe exhaustion or a health problem, it tells you that is outside what it can judge.
- Most figures it uses come from US and EU data. There is no Spanish study behind the status point.
- It is a planning aid. A plan is a hypothesis you test for four weeks with your own numbers.

## Inspired by

- [grilling and grill-me](https://github.com/mattpocock/skills) by Matt Pocock (MIT): asking the questions that change the plan before giving one, one at a time, instead of answering a vague request.
- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output, and "evidence before assertions" as a rule (its verification-before-completion skill).
- Cal Newport, *Deep Work* (2016): the idea of protected, distraction-free blocks of effort. A book, not code; nothing was copied from it.

No text or code was copied from these projects.

## Evidence

Every claim and number the skill uses, with the source, how it was read and how strong it is, is in [EVIDENCE.md](EVIDENCE.md). The short version: the studies support the parts (attention residue and switching costs, if-then plans, habits that survive a missed day, a personal best time of day, what typical entrepreneurs earn). They do not test the skill as a whole, and the framework is the Semanalia author's design.

## Sources

Dan Koe, "The deep work routine that changed my life (1 hour every morning)" (X, 25 November 2026); Leroy (2009) and Leroy and Glomb (2018) on attention residue; Mark, Gudith and Klocke (2008); Rubinstein, Meyer and Evans (2001); Lally and others (2010); Gollwitzer and Sheeran (2006); Ericsson, Krampe and Tesch-Römer (1993); Macnamara, Hambrick and Oswald (2014); Hamilton (2000); Hurst and Pugsley (2011); Bellezza, Paharia and Keinan (2017); Thoreau, *Walden* (1854).

License: MIT · Author: Semanalia
