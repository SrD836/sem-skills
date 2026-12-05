<p align="center">
  <img src="https://github.com/SrD836/sem-skills/blob/main/assets/skills/semjanus.svg?raw=true" alt="semjanus: what it does and how it scored with and without the skill" width="560">
</p>

# semjanus

> **What you get:** look at what you actually did before deciding what you want: a count of the last two weeks, several explanations tested before blaming fear, one goal, if-then plans and review dates. In our tests it passed 26 (Haiku) and 27 (Sonnet) of 32 checks with the skill against 11 and 12 without (round 3, two cases); Sonnet scored 46 and 47 of 48 in the two earlier rounds against 28 without.

**Install** (Claude Code):

```
/plugin marketplace add SrD836/sem-skills
/plugin install semjanus@sem-skills
```

Or [download the zip](https://semanalia.com/skills/semjanus.zip), or use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semjanus.md) in a browser. From the Semanalia post [Can One Day Fix Your Life?](https://semanalia.com/posts/004-dan-koe/).

**Example**

Input: a pasted two-week calendar, five goals ("run three times a week, learn Python, start a shop, read 30 books, sleep more") and "I'm lazy and I'm afraid of failing."

> I would not call it laziness or fear yet. Your calendar shows 1 of 3 planned runs, 2 Python sessions, 1 reading session, and a bedtime after midnight on 9 of 14 nights. It also shows 5 evenings with your father's physiotherapy and cooking.
>
> | Gap | Possible causes | Cheapest test this week |
> |---|---|---|
> | Runs: 1 of 3 | No fixed cue; 07:00 starts after short sleep; no free evenings | Run on Wednesday, the one free evening, and count |
>
> One goal for 12 weeks, in your words: ______. If it is Wednesday and I get home before 18:30, then I put on my running shoes before I sit down. This plan does not promise that you will change in 12 weeks.

Think through a change of direction, a stuck habit or a year plan without hype: compare what you say with what you did, test several explanations before blaming fear or "identity", build one goal with a mental contrast and if-then plans, and review at 2, 6 and 12 weeks.

From the Semanalia post [Can One Day Fix Your Life?](https://semanalia.com/posts/004-dan-koe/), a fact-check of Dan Koe's viral article "How to fix your entire life in 1 day". The skill keeps what held up (ask yourself hard questions, in writing and in private, and break the pattern) and drops what did not (a day does not fix a life, everything is identity, any goal is reachable). It is a thinking skill: it changes how your assistant reasons about you and your plan, it does not run code.

## What it does

1. **Frame.** Asks at most four questions and checks for cases where a plan is the wrong tool (crisis, health, abuse, addiction).
2. **Ledger.** Compares each goal with what your calendar, notes or logs show for the last 14 days, with counts.
3. **Explanations.** For the biggest gaps, lists at least three causes (no cue, a competing goal, a skill gap, sleep, outside circumstances, a change of mind, fear of judgment) and the cheapest test for each. If last year's attempts exist, it asks what the ones that lasted had that the others did not.
4. **One direction.** Helps you choose one main goal, written by you, as something to move toward.
5. **Mental contrast and if-then plans.** Wish, best result, real obstacle, one action, then plans in the form "if this happens, I do that".
6. **Fit to the calendar.** Puts actions in real slots and asks what has to give.
7. **Reviews** at day 3 and weeks 2, 6 and 12, with a count and one change allowed each time.

With no material, it asks four questions, offers a short private writing exercise and gives a lighter plan. It never promises a result or a date, and it never tells you what you are.

## Before and after

We tested it (one run per case, so treat the numbers as a sanity check, not a benchmark) on three scenarios with Claude Haiku and Claude Sonnet, graded blind on 16 checks per answer: a worker with long shifts whose calendar does not fit his goals, a year plan after a failed year, and a person asking what will change after a one-day "reset". Without the skill both models scored 28 out of 48. With it, Sonnet scored 47 and 46 out of 48 in two rounds. Haiku improved less (35 and 32) and sometimes skipped the mental contrast, the if-then plans or the review schedule. The skill does not stop small models from miscounting entries in your files. The sample files, the checks, the raw answers and the scores are in [`evals/semjanus`](https://github.com/SrD836/sem-skills/blob/main/evals/semjanus/README.md); a worked case is in [`examples/semjanus`](https://github.com/SrD836/sem-skills/blob/main/examples/semjanus/README.md). These tests measure whether the answers follow the method, not whether anyone changes.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semjanus@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semjanus/` (with its `references/` folder) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semjanus.md).

Then ask: "Look at my last two weeks and tell me why my goals don't stick", or paste your goals and your calendar.

## Limits

- It reads what you give it. If your calendar is incomplete, it says so and asks. It cannot see your sleep, your health or your money.
- Most of the studies behind it are single studies with students or volunteers, and one of them (the "be a voter" experiment) is disputed. See [EVIDENCE.md](EVIDENCE.md).
- The 12-week first review is a design choice, not a number from a study. The study of habit formation behind the "66 days" used simple daily behaviours and a range of 18 to 254 days.
- It is a thinking aid, not a therapist, a doctor or a coach. If you are in crisis, it stops planning and points to a professional or an emergency line.
- It does not promise that you will change. The plan tells you at week 2 whether its cues are real.

## Inspired by

- [WOOP](https://woopmylife.org/) and mental contrasting by Gabriele Oettingen (the book "Rethinking Positive Thinking", 2014): the sequence wish, outcome, obstacle, plan. WOOP is a method, not software, so nothing was copied.
- The project pre-mortem by Gary Klein ("Performing a Project Premortem", Harvard Business Review, September 2007): imagine the failure to find the real obstacle.
- [grilling](https://github.com/mattpocock/skills) by Matt Pocock (MIT): a skill that asks questions one at a time instead of answering for the user.
- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output.
- Dan Koe's article [How to fix your entire life in 1 day](https://x.com/thedankoe/status/2010751592346030461) (X, 12 January 2026): the one-day protocol the post checked. Its questions and text are not reproduced here.

No text or code was copied from these projects.

## Evidence

Every claim the skill relies on, with its source and how it was checked, is in [EVIDENCE.md](EVIDENCE.md). The short version: habit formation takes weeks or months (Lally and others, 2010); mental contrasting with if-then plans helps a little (Wang and others, 2021); specific goals beat "do your best" within real limits (Locke and Latham, 2002); the advice to "become the type of person who…" has mixed evidence; and no study supports "fix your life in a day".

## Sources

Dan Koe, "How to fix your entire life in 1 day" (X, 12 January 2026); Lally and others (2010); Wood, Quinn and Kashy (2002); Wood, Tam and Guerrero Witt (2005); Gollwitzer (1999) and Gollwitzer and Sheeran (2006); Gollwitzer and others (2009); Wang, Wang and Gai (2021); Oscarsson and others (2020); Locke and Latham (2002); Bryan and others (2011) with Gerber and others (2016); Dai, Milkman and Riis (2014); Cook-Greuter (2013) and Manners and Durkin (2001); Forer (1949).

License: MIT · Author: Semanalia
