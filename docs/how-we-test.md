# How we test the skills

Every skill is tested before it is published, and the raw material stays in [`evals/`](../evals): the sample projects, the criteria, every answer as the model wrote it, the scores and the trigger queries. This page explains what each test measures and, as important, what it cannot tell you.

A skill can fail in three separate ways, so there are three separate checks. None of them replaces the others.

| Question | Check | Script | Measures |
|---|---|---|---|
| Does the assistant pick the skill from a plain request? | Trigger test | `scripts/run_trigger.py` | Discovery: the description |
| Once the skill is loaded, is the work better than without it? | With and without | `scripts/run_eval.py` | Procedure: the body of `SKILL.md` |
| Does the skill say what the post says? | Fidelity review | by hand, see below | Faithfulness to the source |

## 1. Trigger test (discovery)

`run_trigger.py` sends each query in `evals/<skill>/trigger_eval.json` to Claude Haiku. The queries are plain requests such as "We sign our JWTs with RS256. Do we need to replace that before quantum computers arrive?", with no mention of any skill. Half of them should fire the skill and half are near misses that should not.

- Every plugin in `plugins/` is loaded at the same time with `--plugin-dir`, because that is how a real user has them. A skill has to win against its neighbours, not only against an empty room.
- The run uses `--setting-sources ""` and `--strict-mcp-config`, with no user settings, no `CLAUDE.md` and no extra connectors, so the only difference between runs is the plugins.
- A query counts as fired when the model calls the Skill tool for the skill under test. The script also records any other skill that fired.
- Results go to `evals/<skill>/trigger_results.json`: query, should it fire, did it fire, which skills fired, date and model. A new run keeps the earlier summary under `history`, so a description change can be compared before and after.

```
python scripts/run_trigger.py semqcrypt semdynamo     # the queries in each trigger_eval.json
python scripts/run_trigger.py --all --limit 3         # a quick pass: 3 + 3 queries per skill
python scripts/run_trigger.py semqcrypt --query "Are we quantum-safe?" --expect yes
```

What it does not show: one run per query, one model, and the model's choice can change from run to run. A miss does not prove the description is bad and a hit does not prove it always fires. Use the rate over all queries, and treat a gap of one or two queries as noise.

## 2. With and without the skill (procedure)

`run_eval.py` answers a different question. Its "with" prompts start with "Use the `<skill>` skill for this request", so the skill is loaded and named. That measures whether the procedure produces better work once the assistant is following it. It does not measure whether the assistant would have found the skill on its own; the trigger test does.

Cases. Each skill has about three requests, the same for every run: usually two sample projects or documents with a known set of problems planted in them, and one question with no files. The planted problems are written down before any run, so the answer key exists before the answers.

Criteria. Each answer is scored pass or fail on the checks in `criteria.md` next to the cases. They cover completeness (every planted problem found, with the file and line or the real source), correctness (no false alarms, no invented numbers), prioritisation, a concrete next step, the output format and tone.

Models. Claude Haiku and Claude Sonnet, in separate temporary folders that contain only the sample files. The "with" runs load the plugin; the "without" runs never see it. Nothing else differs between a pair: same prompt, same model, same files.

Blind grading. The answers are copied under random labels. A separate grader model receives the criteria, the real sample files and the labelled answers, without being told which model or condition produced them. It scores every check and verifies file and number claims against the real files. The key that maps labels to conditions is written only after grading.

```
python scripts/run_eval.py <skill> --round 2
```

`run_eval.py` reads the scenarios from files named `a-*.md`, `b-*.md` and so on, plus one `criteria.md`. A skill whose cases are folders of code (semqcrypt) is run by hand following its `run.md`, and the answers are graded the same way.

The latest published round is written to `evals/<skill>/results.json` (round, whether it is independent, date, top score, scores for Haiku and Sonnet with and without the skill, and the trigger counts when they exist). The table in the root [README](../README.md) is built from those files by `scripts/build_readme_table.py`, so every number there traces to a file.

The format, with made-up numbers to show the fields (`scripts/validate.py` checks them):

```json
{
  "round": 2,
  "independent": false,
  "date": "2026-01-01",
  "max": 42,
  "haiku": {"without": 20, "with": 35},
  "sonnet": {"without": 22, "with": 39},
  "trigger": {"should": 10, "fired": 8, "should_not": 10, "false_fires": 0}
}
```

"Independent" means that nobody edited the skill after seeing the answers to the same cases. If a skill was edited after an earlier round on the same cases, the later round is marked not independent: it shows the edit helped on those cases, not that it would on new ones.

## 3. Fidelity to the post

A separate reviewer reads the post and the skill. It lists the ideas in the post that a reader can act on, marks each as covered, partly covered or missing, and lists anything in the skill that contradicts the post or adds claims the post does not make. The result is a percentage and a list of fixes. After the review, the gaps are fixed in the skill. Each skill has its review in `evals/<skill>/fidelity.md`.

## What this does not show

- One run per case. A model gives a different answer each time. A gap of a few points can be noise.
- Small samples. About three cases per skill, built to contain specific traps. They test whether the skill catches those traps, not how it performs on every real project.
- We wrote the skills and the criteria. The checks reflect what the skill is meant to do, which favours the skill. That is why graders are blind and verify claims against the files, and it is still a limit.
- Graders are models too. Claude models graded the answers, against the real files; a human has not re-graded the full set.
- Claude models only. Everything ran on Claude Haiku and Claude Sonnet. The skill files are plain Markdown and should work in other agents, but we have not tested that.
- Early rounds were run before this protocol was fixed. For example the first semtiller round copied the skill folder next to the files instead of loading the plugin (its [run.md](../evals/semtiller/run.md) says so). Where a result predates the script, the skill's `evals/<skill>/README.md` says how it was run.
- Edits after a round. If a skill changed after its last round, its `README.md` in `evals/` says what changed and whether the round was repeated.

## Repeat it

Each skill has the steps in `evals/<skill>/run.md`. To check the repository itself, run `python scripts/validate.py`. To check that the marketplace file and the README table are current, run `python scripts/sync_marketplace.py --check` and `python scripts/build_readme_table.py --check`. The scripts have their own tests: `python -m unittest discover scripts`.
