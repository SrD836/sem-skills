<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semelenchus.svg" alt="semelenchus: what it does and how it scored with and without the skill" width="560">
</p>

# semelenchus

> **Turn "I keep watching tutorials" into a plan built on attempts, corrections and cold recall, with a judge and a date.** In a blind test on a new case written after the last edit, answers with the skill passed 11 of 14 checks (Haiku) and 13 of 14 (Sonnet), against 2 and 2 without it. One case, one run per model ([details](https://github.com/SrD836/sem-skills/blob/main/evals/semelenchus/README.md)).

**Install:** `/plugin marketplace add SrD836/sem-skills`, then `/plugin install semelenchus@sem-skills`. Or [download the zip](https://semanalia.com/skills/semelenchus.zip). Other agents: copy `skills/semelenchus/` into your skills folder.

**Example.** 40 hours of Spanish lessons in 6 weeks and 0 attempts: the count says input, not practice. The first study action is a recorded 60-second answer sent to a judge, then returns scheduled back from the interview date. More in the [worked example](https://github.com/SrD836/sem-skills/blob/main/plugins/semelenchus/skills/semelenchus/SKILL.md) inside `SKILL.md` and a [full real run](https://github.com/SrD836/sem-skills/blob/main/examples/semelenchus/real-case.md). Source post: [011-learn-fast-get-corrected](https://semanalia.com/posts/011-learn-fast-get-corrected/).

**Does it trigger by itself?** With all 21 plugins loaded and Haiku answering, it was invoked in 2 of 6 runs (2 relevant requests, 3 repetitions each; 4 of 6 before the description was rewritten) and in 0 of 3 runs of 1 near-miss request ([results](https://github.com/SrD836/sem-skills/blob/main/evals/semelenchus/trigger_results.json)). If it does not fire, name it: "use the semelenchus skill".

Plan and run the learning of a skill by being corrected instead of by watching. You give it the skill, the date you need it and your real hours; it counts your input against your real attempts, picks one skill and one honest judge, lists the boring core to learn first, makes you try before you study, closes every study block with a cold recall, schedules your returns from the date you need the skill and keeps a ledger of attempts and corrections.

From the Semanalia post [Do You Learn at the Speed You Get Corrected?](https://semanalia.com/posts/011-learn-fast-get-corrected/), which reads and fact-checks msclz's article "Learn Anything So Fast People Think You're Cheating" on X. The article's thesis is that you learn at the speed you get corrected, not the speed you study. The fact-check found that the core holds (testing yourself beats rereading, spacing works, feedback is among the strongest influences on learning), with limits the article leaves out (feedback made performance worse in over a third of interventions in one review, the best review gap depends on when you need the knowledge, the "weeks instead of years" promise has no data, and the free text leads to a paid archive). This skill turns the part that holds into a procedure and the rest into questions it asks.

The name is the Greek word for cross-examination, the method Socrates used to show where a person's knowledge ended.

## The agent system

| Part | What it does |
|---|---|
| `skills/semelenchus` | The method in 8 phases, three modes (plan, check a viral thread, quiz) and the rules about evidence. |
| `agents/semelenchus-tutor` | Intake, diagnosis, core list, schedule, one core item at a time, the ledger and the weekly review. Never marks its own teaching. |
| `agents/semelenchus-examiner` | Tests you cold with no notes and no hints, rates your confidence first, grades each point ok, partial or wrong and logs it. Never sees the tutor's lesson. |
| `agents/semelenchus-reviewer` | Read-only audit of the learning sheet and the ledger: no judge, no dated first attempt, rereading instead of recall, promised results. |
| `commands/learn.md` | `/semelenchus:learn <skill and date, a pasted thread, or a ledger path>`. |
| `scripts/` | Python, standard library only: `diagnose.py`, `review_schedule.py`, `ledger.py`, `calibrate.py` and `selftest.py`. |

In a chat with no agents, one assistant plays the roles in turn: use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semelenchus.md).

## What it does

1. **Diagnoses.** Hours of input against attempts and corrections, per week and per 10 hours. A cold test of the last thing you studied.
2. **One skill, one judge.** A person, a test, a recording with a checklist, or an AI examiner only for knowledge items, and a date for the first real attempt inside week 1.
3. **The boring core.** 5 to 10 ordered actions from the best person you can reach or a published standard.
4. **Try before studying,** with a timed first attempt, and study in short blocks that end with a blank-page recall and a confidence rating.
5. **Schedules returns** from the date you need the skill (gap as a share of the days left, equal gaps, misses back the next day) and mixes old and new items, with the exception for word lists.
6. **Keeps a ledger** and reads corrections next to the cold-recall rate and the gap between how sure you were and how you did, with numeric decisions each week.
7. **Checks a viral learning thread** claim by claim against `references/evidence.md` and says what its author sells.

## Before and after

We tested the skill on three requests (a Spanish speaker with an interview in English in 63 days, a beginner with a 30-minute Python screen in 28 days, and a viral guitar thread plus a learner with a 70-day goal) with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. The checks ask for the parts of the method (input against attempts, a judge, a dated first attempt, cold recall, calibration, return dates from the deadline, a ledger with a numeric rule), so the baseline answers score low even though they gave sensible general advice (for example, not to buy the course, a hint ladder and mock screens). Without the skill: 0 of 42 for Haiku and 2 of 42 for Sonnet. With it, round 1: 33 and 40 of 42. After a round of edits written from the failures of the same three cases (a gap table by days left, the word-list exception in every plan, the length of the first attempt), round 2 scored 27 and 40, which is not independent evidence and did not improve Haiku. Raw answers, grades and the superseded first run are in [`evals/semelenchus`](https://github.com/SrD836/sem-skills/blob/main/evals/semelenchus/README.md). One run per cell, so treat the numbers as a sanity check, not a benchmark. The scripts have a `selftest.py` that prints OK; the examiner and the reviewer were each run once by hand on a small case (the examiner graded a 5-point recall and logged it with `ledger.py`; the reviewer flagged a promised result, an undated first attempt and rereading); the tutor was not run on its own.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semelenchus@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semelenchus/` (with its `references/` and `scripts/` folders) into your agent's skills folder. The `agents/` files are Claude Code subagents; in other tools, paste their instructions into a separate session.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semelenchus.md).

Then ask: "I need to learn X by this date, I have N hours a week, plan it" or "Is this learn-fast thread worth following?"

## Limits

- It plans from what you tell it. It cannot see your real week and it will ask when a number it needs is missing.
- An AI examiner can mark a correct answer wrong and cannot hear an accent, see a stance or run code. For those, the judge is a person, a recording with a checklist, a buyer or a test.
- Most of the evidence comes from lab or classroom studies of facts and school tasks. It says less about speaking a language, an instrument, a sport or selling. The log-scale interpolation of the review gap, the 25-minute block, the 10-minute first attempt, the 12-corrections-a-week rule of thumb and the weekly decision thresholds are conventions or its own assumptions, and the skill says so each time.
- It promises no speed. The nearest public benchmark is the Foreign Service Institute's 24 to 30 weeks (600 to 750 class hours, full time) for a language close to English.
- It does not diagnose learning disorders, ADHD, anxiety or burnout, and it is not for training where a mistake can hurt someone.

## Inspired by

- [Anki](https://github.com/ankitects/anki) and [FSRS](https://github.com/open-spaced-repetition/free-spaced-repetition-scheduler): review schedules computed from your results and scheduled by days instead of by feeling. Nothing was copied; this skill uses a gap rule from one published study instead of a memory model.
- [grilling and grill-me](https://github.com/mattpocock/skills) by Matt Pocock (MIT): asking the few questions that change the plan before giving one.
- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output, and "evidence before assertions".

No text or code was copied from these projects.

## Evidence

Every claim and number the skill uses, with the source, what was read and its limits, is in [EVIDENCE.md](EVIDENCE.md).

## Sources

msclz, "Learn Anything So Fast People Think You're Cheating" (X, 29 November 2026); Roediger and Karpicke (2006); Karpicke and Blunt (2011); Adesope and others (2017); Rowland (2014); Dunlosky and others (2013); Karpicke, Butler and Roediger (2009); Cepeda and others (2006, 2008); Karpicke and Roediger (2007); Brunmair and Richter (2019); Kornell, Hays and Bjork (2009); Sinha and Kapur (2021); Hattie and Timperley (2007); Kluger and DeNisi (1996); Macnamara and others (2014); Ericsson and others (1993); Rozenblit and Keil (2002); Yoo and others (2007); Diekelmann and Born (2010); Murre and Dros (2015); Foreign Service Institute, Foreign Language Training.

License: MIT · Author: Semanalia
