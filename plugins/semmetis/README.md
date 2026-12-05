<p align="center">
  <img src="https://github.com/SrD836/sem-skills/blob/main/assets/covers/semmetis.svg?raw=true" alt="semmetis: keep your own judgement while the agent does the work" width="720">
</p>

# semmetis

> **What you get:** sort the work you give an AI agent into delegate, delegate with gates, steer yourself, or do by hand, and catch the habit of approving without reading. In our test (third round, not independent) it passed 35 (Haiku) and 41 (Sonnet) of 42 checks with the skill against 8 and 10 without.

**Install** (Claude Code):

```
/plugin marketplace add SrD836/sem-skills
/plugin install semmetis@sem-skills
```

Or [download the zip](https://semanalia.com/skills/semmetis.zip), or use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semmetis.md) in a browser. From the Semanalia post [Are You Still Thinking When the Agent Does the Work?](https://semanalia.com/posts/024-resisting-cognitive-surrender/).

**Example**

Input: "I have 30 hours a week for coding and eight tasks next week. I click yes on most of what the agent proposes."

> **Triage: 8 tasks: 1 by hand, 2 drive, 3 delegate with gates, 2 delegate. Hours you must hold: 6 + 10 + 5 = 21 of 30 hours = 70 %.**
>
> | Task | Cost if wrong | Ease of checking | Class |
> |---|---|---|---|
> | Payment retry logic | 5 | 4 | By hand |
> | Session handling refactor | 4 | 3 | Drive |
> | CSV export in the admin report | 2 | 2 | Delegate with gates |
> | Rename CSS classes | 1 | 1 | Delegate |

Keep your own judgement while an AI agent does the work. It sorts the tasks you are about to hand over into four classes (delegate, delegate with gates, drive, do by hand), writes a delegation sheet with a deterministic check, a metric you read yourself, a rollback and a named owner for every handed-over task, sets a floor of hand work, raises an alarm when you are rubber-stamping, calibrates your predictions against what happened and, for a pipeline of agents, puts the human checkpoints where they cannot be skipped.

From the Semanalia post [Are You Still Thinking When the Agent Does the Work?](https://semanalia.com/posts/024-resisting-cognitive-surrender/), which reads and fact-checks the essay "Resisting Cognitive Surrender" by Kunal (knlb.dev, 1 November 2026; 350 points and 164 comments on [Hacker News](https://news.ycombinator.com/item?id=50323123)). The essay names a habit: accepting whatever an agent outputs without thinking, because it is fast, not tiring and seductive. Its answer is not to stop using agents but to choose where to surrender and where to spend your own time. The fact-check found that the direction is backed by small studies (a preprint with 54 people, a randomised trial with 52 developers, a survey of 319 workers), that none measures months of work on a real system, and that the right approval threshold and the right amount of hand work are not measured by anyone. This skill turns the sound part into a procedure and the rest into questions.

Metis is the Greek word for knowledge that comes from practice. The skill keeps that practice alive on purpose.

## What it does

1. **Triages the work.** Three scores per task (what a wrong result costs, how cheaply you can check it, how often someone will have to understand it later) plus two flags (are you learning it, is it sandboxed) give one of four classes by a written rule you can change.
2. **Adds the gates to what you hand over.** A check the agent cannot edit, a number from a source the agent does not produce, a rollback and an owner who is a person.
3. **Sets how you drive** the tasks you steer yourself: small steps, the agent explains, you can say afterwards what changed. Paste-ready lines for the agent's instructions.
4. **Sets a hand floor** in hours per week, labelled as your hypothesis (nobody has measured the dose), and rotates the work in it.
5. **Catches rubber-stamping.** A script reads a session and reports the longest run of "yes, continue".
6. **Calibrates.** Predicted minutes against real minutes, bias and error, with a warning when the sample is too small to say anything.
7. **Designs for a system of agents.** Who decides at each stage, what must live outside the model, a risk-weighted sample of agent-written changes drawn with a written seed.
8. **Judges claims** about "AI makes us dumber" with sample sizes, sources and limits, including who has an interest.

## What is in the plugin

| Part | What it is |
|---|---|
| `skills/semmetis/SKILL.md` | The method in 8 phases, with a fixed answer skeleton, edge cases and a final check |
| `skills/semmetis/references/` | `worksheets.md` (templates and score anchors), `delegation-patterns.md` (how to run each class), `agent-systems.md` (human checkpoints in a pipeline), `claims.md` (what holds up), `evidence.md` (every figure with source, size and limits), `allowed_figures.txt` |
| `skills/semmetis/scripts/` | Python, standard library only, tested: `triage.py`, `rubber_stamp.py`, `calibration.py`, `review_sample.py`, `gate_check.py`, `test_semmetis.py` |
| `skills/semmetis/examples/` | A task ledger, a session with a run of approvals, a calibration log, a change list and a good and a bad delegation sheet to try the scripts on |
| `agents/` | `semmetis-triager` (read-only: finds and scores the tasks) and `semmetis-reviewer` (read-only: reviews the finished sheet) |
| `commands/triage.md` | `/semmetis:triage <tasks, a backlog, a session log or a sheet>` |

## Before and after

We tested it on three requests (a solo developer with seven tasks and a session full of "yes", a team lead whose CTO claims a 30 % speed-up, and a company whose pipeline of agents reviews itself), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Totals are checks passed out of 42 (3 cases x 14), without the skill and then with it.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 8 of 42 | 35 of 42 |
| Sonnet | 10 of 42 | 41 of 42 |

Without the skill both models gave sensible general advice, but they skipped most of what the checks ask for: four named ways of working, the load of human judgement against capacity, a count of the approvals in a session, checks the agent cannot edit, an owner for each task, a hand floor and a reading plan with its arithmetic. Several answers also miscounted the session or cited studies that were not in the allowed list. These numbers come from the third run of the evals. Rounds 1 and 2 (kept in [`evals/semmetis/superseded`](https://github.com/SrD836/sem-skills/blob/main/evals/semmetis/README.md)) gave Haiku 15 to 33 and 9 to 32, and Sonnet 17 to 37 and 14 to 38. After round 1 `SKILL.md` was edited once (a stricter answer skeleton), and after round 2 two scenarios were reworded because they said "next two weeks" while giving hours per week, which made some answers divide by 40 instead of 20. So the final result is **not independent evidence**: the skill and the test were tuned after reading failures in the same three cases. The grader is a model, and all the models are Anthropic's, which also ran one of the studies the skill cites. The scripts have their own self-test (`python skills/semmetis/scripts/test_semmetis.py`). One run per cell, so treat the numbers as a sanity check, not a benchmark.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semmetis@sem-skills
```

**Codex, Cursor, Gemini CLI and other tools that read `SKILL.md`:** copy `plugins/semmetis/skills/semmetis/` into the skills folder of the tool.

**Any chat:** paste [`chat/semmetis.md`](https://github.com/SrD836/sem-skills/blob/main/chat/semmetis.md) before your request. It works without files or scripts.

## Try the scripts

```
python skills/semmetis/scripts/test_semmetis.py
python skills/semmetis/scripts/triage.py skills/semmetis/examples/tasks.csv --capacity 25
python skills/semmetis/scripts/rubber_stamp.py skills/semmetis/examples/session-approvals.txt
python skills/semmetis/scripts/calibration.py skills/semmetis/examples/calibration.csv
python skills/semmetis/scripts/review_sample.py skills/semmetis/examples/changes.csv --seed 4
python skills/semmetis/scripts/gate_check.py skills/semmetis/examples/sheet-good.md
```

All of them read files and print; none writes, deletes or sends anything.

## Limits

- The four classes are the essay's rule of thumb written down. Nobody has tested that this triage gives better results than another.
- The threshold of 5 approvals in a row, the 25 % band, the 20 tasks and the review rates are choices of this skill, not findings.
- The studies it cites are small or self-reported; the evidence file says which. Anthropic made Claude and ran one of them, and the essay's author works at an AI lab.
- It does not give medical, legal or compliance advice and it does not judge exhaustion or cognitive decline.

## Credit

The method follows Kunal's essay [Resisting Cognitive Surrender](https://knlb.dev/essays/surrender); the figures come from the sources in [`EVIDENCE.md`](EVIDENCE.md). The code is MIT licensed.
