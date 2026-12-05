<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semscribe.svg" alt="semscribe: what it does and how it scored with and without the skill" width="560">
</p>

# semscribe

<!-- glance -->
**What you get:** A written setup for one job you repeat with an AI agent (brief, short memory, one-page skill, pass/fail test) and a way to tell a real improvement from luck.

**Measured:** On a new case (a prompt that went from 7 of 12 to 10 of 12), Claude Sonnet passed 8 of 8 checks with the skill and 3 of 8 without it; Haiku 5 of 8 against 3 of 8. One case, one run per cell, graded blind; details in [evals/semscribe](https://github.com/SrD836/sem-skills/tree/main/evals/semscribe).

**Install in Claude Code:**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semscribe@sem-skills
```

**Or download:** [semscribe.zip](https://semanalia.com/skills/semscribe.zip) · **From the post:** [Can a Folder of Text Make You Better at AI Than 99.9% of People?](https://semanalia.com/posts/007-dangerously-good-ai-agents/) · **Worked example:** [see the full case](https://github.com/SrD836/sem-skills/blob/main/plugins/semscribe/skills/semscribe/SKILL.md#example)

> **You ask:** My loop took my prompt from 14 of 20 to 18 of 20. That is 30 points better, right?
>
> **You get:** It is 20 points, the ranges (48 to 85 % and 70 to 97 %) overlap, a keep-if-higher loop gains about 18 points even when nothing improves (my simulation), and the keep rule needs 6 cases better and none worse. Say "18 of 20 on cases I tuned on" until held-out cases confirm it.
<!-- /glance -->

Turn one job you repeat with an AI agent into a written setup (a five-line brief, a short memory folder, a one-page skill and a pass/fail test) and score every change with its noise, so you can tell whether something helped or you just got lucky. It also checks an existing memory folder, an overnight improvement loop or a pile of eval results.

From the Semanalia post [Can a Folder of Text Make You Better at AI Than 99.9% of People?](https://semanalia.com/posts/007-dangerously-good-ai-agents/), which reads and fact-checks Greg Isenberg's guide "How to get dangerously good with AI agents". The guide says the edge is in what you write around the model: a brief, a memory, skills and tests. The fact-check found that the method has support (agents do tend to agree with you, a judge model should not grade its own work, a one-file loop comes from Karpathy's autoresearch), that "better than 99.9% of people" cannot be measured, that a small test moves by chance (one case out of 20 is 5 points, and a loop that keeps any higher score gained 18 points in a simulation where nothing improved), and that the guide links paid services at the end. This skill turns the sound part into a procedure and gives it the arithmetic the guide leaves out.

The name comes from the scribe: the person who writes down what others keep in their heads.

## What it does

1. **One job.** It picks the repeated task you like least and parks the rest.
2. **The brief.** Five fields filled in with your real details, and a line that asks the agent for questions first.
3. **The memory.** At most three files under a page each, dated facts, what to leave out. `scripts/audit_memory.py` flags files that are too long, secrets, undated facts, duplicates and vague rules.
4. **The skill.** Your corrections turned into steps with reasons, checks and dated mistakes.
5. **The test.** Cases from real runs, a third hard, a quarter held out, yes or no checks from failures you saw, a judge on another model that you check against your own grading (`scripts/judge_check.py`), three runs per case.
6. **The decision.** `scripts/score.py` gives "k of n" with a 95 % range and compares case by case with an exact sign test: keep a change only at 6 to 0, 8 to 1, 10 to 2 or 12 to 3 or better. `scripts/noise_sim.py` shows how much a keep-if-higher loop gains when nothing improves.
7. **More agents and routines.** Separate workspaces, a reviewer on another model, drafts first.

It ships two agents (`semscribe-judge` grades one output pass or fail, `semscribe-reviewer` reviews the whole setup read-only) and a command, `/semscribe:setup-job`.

## Before and after

We tested it on three requests (a person who drafts a Friday client email and wants to keep a prompt change, a person who ran an overnight loop and wants to announce "30 points better", and a new employee with only a chat window), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Without the skill the models gave sensible advice: 18 of 42 for Haiku and 17 of 42 for Sonnet. With it: 24 and 31, a gain of 2.0 and 4.7 checks per answer. The skill made the biggest difference on the checks that need numbers: a keep rule with counts, a range for each score, the size of one held-out case and the inflation of a loop. Haiku gained little (it still skipped the brief fields and the dated plan in some cases) and Sonnet gained clearly.

An honest account of the rounds: the first three rounds we ran were invalid and are kept in `evals/semscribe/round-0-skill-not-loaded/` and `evals/semscribe/superseded/`. The first run never loaded the skill (the headless harness denied the Skill tool); after that was fixed, the next two rounds ran while the plugin had a command file called `semscribe.md` next to the skill `semscribe`, and Claude Code gives both the same name, so the "with skill" runs loaded the short command text and not `SKILL.md`. The command is now `commands/setup-job.md` (`/semscribe:setup-job`; it was `audit` until 5 December 2026, to avoid sharing a name with other plugins), and the numbers above come from a fresh round run after that rename, with the current `SKILL.md`. That `SKILL.md` was edited once after we had read the earlier rounds on the same three cases, so the new round is not independent evidence either. One run per case means a few checks of spread, and the cases were written by the skill's author. Details in [evals/semscribe](https://github.com/SrD836/sem-skills/tree/main/evals/semscribe).

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semscribe@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semscribe/` (with its `references/` and `scripts/` folders) into your agent's skills folder. The scripts need Python 3.8 or later and nothing else.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semscribe.md). It has no scripts, so it carries the rules and the numbers to apply by hand.

Then ask: "Set up my Friday report for an agent and tell me how to test it", "Review my memory folder" or "I changed my prompt and the pass rate went from 14 of 20 to 17, is that real?"

## Self-test

The five scripts have a test file. From `skills/semscribe/scripts/` run `python -m unittest test_scripts -v` (15 tests, about 20 seconds; Python 3.8 or later, nothing else). Writing them turned up a wrong figure in the skill: 14 of 20 has a 95 % range of 48 to 85 %, not 48 to 86 %. It is fixed.

## Limits

- It plans from what you tell it. It cannot see your files unless you share them, and it asks when a number it needs is missing.
- The keep rule is a screening rule for small tests, not proof. It needs per-case results; totals alone cannot apply it. With fewer than 8 cases it reports counts only.
- The 20 cases, the third of hard ones, the 10 hand-graded results and the quarter held out are working rules. No study tests this skill as a whole; the pieces are listed with their limits in [EVIDENCE.md](EVIDENCE.md).
- The study of context files covers coding agents and code repositories, not the memory of a person or a business.
- The loop simulation treats every run as an independent draw. Repeated runs of one case are correlated, so the real inflation with several runs sits between the one-run figure and the others. It is not zero.
- It does not choose products, train models, or give medical, legal or tax advice. It promises no result and no percentile.

## Inspired by

- [karpathy/autoresearch](https://github.com/karpathy/autoresearch) (March 2026): a loop with one editable file, a fixed metric and keep-or-discard, and a human who edits the instructions, not the code.
- [anthropics/skills](https://github.com/anthropics/skills), its `skill-creator`: skills as folders with a description that decides when they load, and a habit of testing them.
- [mattpocock/skills](https://github.com/mattpocock/skills) (MIT): asking the questions that change the plan before giving one, one at a time.

No text or code was copied from these projects.

## Evidence

Every claim and number the skill uses, with the source, how it was read and how strong it is, is in [EVIDENCE.md](EVIDENCE.md). The short version: the parts have support (context files for coding agents, sycophancy, judge self-preference, pass/fail grading, error bars for evals). The skill as a whole has only the blind tests above.

## Sources

Greg Isenberg, "How to get dangerously good with AI agents (Claude, Grok Bot, Gemini etc)" (X, 3 December 2026); Gloaguen and others (2026) on context files; Sharma and others (2023) on sycophancy; Panickssery, Bowman and Feng (2024) on self-preference; Husain (2024) on pass/fail judges; Miller (2024) on error bars for evals; Hong, Troynikov and Huber (Chroma, 2025); Karpathy (autoresearch, 2026); Claude Code documentation on `CLAUDE.md` and `AGENTS.md`.

License: MIT · Author: Semanalia
