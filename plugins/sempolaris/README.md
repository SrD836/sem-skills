<p align="center">
  <img src="https://github.com/SrD836/sem-skills/blob/main/assets/skills/sempolaris.svg?raw=true" alt="sempolaris: what it does and how it scored with and without the skill" width="560">
</p>

# sempolaris

> **What you get:** turn what you value into a few weekly rules that fit the hours you really have, then check them against a log each week and change one thing at a time. In our test (one round, `SKILL.md` edited once afterwards and not rerun) it passed 34 (Haiku) and 39 (Sonnet) of 42 checks with the skill against 23 and 21 without.

**Install** (Claude Code):

```
/plugin marketplace add SrD836/sem-skills
/plugin install sempolaris@sem-skills
```

Or [download the zip](https://semanalia.com/skills/sempolaris.zip), or use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/sempolaris.md) in a browser. From the Semanalia post [Do goals really not work?](https://semanalia.com/posts/026-goals-or-values/).

**Example**

Input: an invented person's compass (three values, six rules, 8.0 of 16.0 free hours planned) and three weeks of her log.

> **3.6 h done of 8.0 h planned.** The website rule and Sunday lunch held for three weeks. The walk fell from 100 % to 40 % to 20 %, and the call to a friend went dormant this week. Change one thing: cut the walk to 3 x 10 minutes with a cue you can name, and look again next week. Before touching the call, ask what happened: "no session" is a question, not a verdict.

Turn your values into a few weekly rules that fit the hours you really have, keep a goal only where a goal helps, and check the plan against a log every week. A value is a direction you never finish ("keep learning hard things"); a goal can be crossed off ("pass the A2 Dutch exam"). The skill makes each value pass that test, writes 1 to 3 rules per value (cue, dose, minimum version for a bad day, and the activity it replaces), refuses a plan that does not fit the free hours, and then reads a CSV log to see what held.

From the Semanalia post [Do goals really not work?](https://semanalia.com/posts/026-goals-or-values/), which checks the essay "Goals don't work" by Adam Arutyunov (12 November 2026) against studies on goal setting, habits and resolutions. The essay is one person's account and nothing here proves that values-first planning beats goals; read [EVIDENCE.md](EVIDENCE.md) for what is and is not supported.

## What is in the box

| Part | What it does |
|---|---|
| `skills/sempolaris/SKILL.md` | The method, in four modes: build a compass, weekly review, repair a failing plan, decide system or goal for one item |
| `skills/sempolaris/scripts/compass_lint.py` | Checks a `compass.json`: values that read like goals, rules with a vague cue or no swap, minimum doses that are not small, two rules in one slot, a weekly budget that does not fit, goals without a measure or feedback |
| `skills/sempolaris/scripts/week_report.py` | Reads `compass.json` and `log.csv`: sessions against plan, minutes by value, time against free hours, and flags for stalled, dormant or creeping rules |
| `agents/sempolaris-reviewer.md` | Read-only subagent that reviews the compass and a proposed weekly change: finish test, five-part rules, budget, goals, promises, unsupported numbers |
| `agents/sempolaris-ledger.md` | Cheap-model subagent that turns a calendar export or notes into log rows, only appends, never edits the compass |
| `commands/steer.md` | `/sempolaris:steer build|week|repair|decide <folder>` |
| `skills/sempolaris/references/` | File format, rule patterns, system-or-goal decision table, wiring for an agent system |
| `skills/sempolaris/examples/` | An invented clean compass with three weeks of log, and a messy one with every common mistake |

The scripts need only Python 3.8 or newer. `python skills/sempolaris/scripts/test_sempolaris.py` runs 23 tests on the examples. Try them:

```
python skills/sempolaris/scripts/compass_lint.py skills/sempolaris/examples/messy/compass.json
python skills/sempolaris/scripts/week_report.py skills/sempolaris/examples/marta/compass.json skills/sempolaris/examples/marta/log.csv --week 2026-11-23
```

## Before and after

We tested the method (not the scripts) on three plain-text scenarios: a designer with eight wishes and 14 days of real numbers who wants a plan from Monday, a weekly review with a rule falling apart and three tempting additions, and a decision about dropping goals after reading the essay. One run per case, graded blind on 14 yes/no checks (42 in total). Without the skill, Haiku passed 23 of 42 and Sonnet 21. With it, Haiku passed 34 and Sonnet 39. The baselines did the arithmetic well; what they skipped was the five-part rule (a minimum version and what it replaces), a cap on how much to start with, an honest line that the whole approach is untested, a review date tied to a count, and leaving the values to the person. Treat the numbers as a sanity check, not a benchmark. The scenarios and the raw answers are in [`evals/sempolaris`](https://github.com/SrD836/sem-skills/tree/main/evals/sempolaris).

One honest note: after reading round 1 we changed `SKILL.md` once (one sentence telling the model to name studies in words and not by the evidence codes, because one answer printed "E3" and "E15" to the user). We did not rerun the tests after that edit.

## Evidence and limits

Every number in the skill is traced to a source in [EVIDENCE.md](EVIDENCE.md), checked on 2026-12-04. The goal-setting results come from lab and work studies; the resolution studies are self-reported; the habit study had 96 volunteers. The limits of 3 values, 3 rules per value and 3 goals, the 20% slack and the "one change a week" rule are our design choices, not results. The scripts count; they do not judge.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install sempolaris@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/sempolaris/` (with its `references/`, `scripts/` and `examples/` folders) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/sempolaris.md). It cannot run scripts, so it works from what you paste.

Then ask: "Turn my values into a weekly plan that fits my free hours", and paste your values and two weeks of what you did.

## License

MIT.
