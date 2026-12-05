# How to repeat the semscribe evals

You need the Claude Code CLI and a shell. Run everything from the repository root. One run per case, as in the published rounds, so expect some spread between runs. The three scenarios are plain text messages (no sample project), so each run needs no working files.

## 1. Automatic: with and without the skill, graded blind

```
python scripts/run_eval.py semscribe
```

This runs Haiku and Sonnet on each scenario with the plugin loaded and with it absent, in empty folders with user settings and project files switched off, then asks a grader model to score every answer on the 14 checks in `criteria.md` without knowing which condition produced it. Results go to `evals/semscribe/round-1/`, with the blind scores in `grades.md` and the label key at the end of that file. Use `--round 2` after changing the skill; a second round on the same scenarios is not independent evidence.

## 2. By hand

1. Make one clean working folder per run:
   ```
   mkdir -p /tmp/sem/a-with /tmp/sem/a-without
   ```
2. Run the "with" case with the plugin loaded and the "without" case with it absent, same model for each pair, and give the whole text of the scenario file as the prompt:
   ```
   cd /tmp/sem/a-with && claude -p --model sonnet --plugin-dir <repo>/plugins/semscribe "$(cat <repo>/evals/semscribe/a-friday-email.md)" > ../a-with.md
   cd /tmp/sem/a-without && claude -p --model sonnet "$(cat <repo>/evals/semscribe/a-friday-email.md)" > ../a-without.md
   ```
   Repeat for `b-overnight-loop.md` and `c-new-job-no-files.md`, and again with `--model haiku`.
3. Copy the answers to files with random labels, keep the key in a separate file, and give a different session `criteria.md`, the three scenario files and the labelled answers. Ask it to score each of the 14 checks as 0 or 1 and to check the arithmetic against the scenario numbers.

## 3. What the scores can and cannot show

Each cell is one run of one model on one scenario, so one check is one yes or no, and three scenarios give 42 checks per condition. The scenarios were written by the skill's author. `SKILL.md` was edited once after we had read earlier rounds on these same scenarios, so `round-1/` (the published numbers) is not independent evidence.

### Rounds that do not count

- `round-0-skill-not-loaded/`: the headless harness refused the Skill tool, so the skill never loaded; it is kept only to show why `scripts/run_eval.py` now allows that tool.
- `superseded/round-1/` and `superseded/round-2/` (with-skill 26 and 30 of 42, then 31 and 34, against 18 and 23, then 19 and 18 without): they ran while the plugin had a command file named `semscribe.md` next to the skill `semscribe`. Claude Code names both `semscribe:semscribe`, so the "with skill" runs loaded the command text (a short list of steps) instead of `SKILL.md`. They did not test the skill. The command is now `commands/setup-job.md` (`/semscribe:setup-job`, first called `audit`). Do not name a command after its skill.

The published round is `round-1/`, run after the rename: Haiku 18 to 24 of 42 and Sonnet 17 to 31 of 42.
