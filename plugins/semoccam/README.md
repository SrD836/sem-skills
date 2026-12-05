<p align="center">
  <img src="https://github.com/SrD836/sem-skills/blob/main/assets/covers/semoccam.svg?raw=true" alt="semoccam: trim your agent's context, and prove it" width="720">
</p>

# semoccam

> **What you get:** cut an AI coding agent's instructions, tools and context down to what the model still needs, and prove each cut with a with-and-without test. In our test (round 2, not independent) it passed 32 (Haiku) and 38 (Sonnet) of 42 checks with the skill against 14 and 14 without.

**Install** (Claude Code):

```
/plugin marketplace add SrD836/sem-skills
/plugin install semoccam@sem-skills
```

Or [download the zip](https://semanalia.com/skills/semoccam.zip), or use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semoccam.md) in a browser. From the Semanalia post [Do Coding Agents Work Better With Fewer Instructions?](https://semanalia.com/posts/020-habits-gemini-4-neon/).

**Example**

Input: the files in `skills/semoccam/examples/stack/` (a user rules file, a project file, a system prompt and six tool definitions).

> Four layers load on every request: 964 tokens, 0.1 % of a 1,000,000-token window. The size is not the problem. The findings are a conflict (`NEVER add comments` against `ALWAYS write docstrings`), eight dated lines in the user file that are a log, not rules, and a deploy-approval rule that stays because it protects something. Each cut gets a with-and-without run on your own tasks before it is deleted.

Audit the instructions, tools, skills and session habits of an AI coding agent when its model changes (or when its setup has grown for a year), and write a context diet sheet. For each rule, tool description, example, project file and skill it decides keep, cut, move (into a tool schema, a skill, a script or a linter) or test; it finds rules that contradict each other, counts what is loaded on every request, plans a with-and-without test before anything is deleted, and sets a handoff-file and compaction policy from your own numbers.

From the Semanalia post [Do Coding Agents Work Better With Fewer Instructions?](https://semanalia.com/posts/020-habits-gemini-4-neon/), which reads and fact-checks Philipp Schmid's X article "5 Habits i changed when working with Gemini 4 Neon" (25 November 2026). Schmid works at Google DeepMind. The article says to delete strict rules, state each tool rule once in its schema, drop most project files and load skills on demand, use screenshots as the spec and the check, and hand off with a file instead of compacting. The fact-check found that the direction has support (a study of context files, measurements of what compaction does to the cache, Anthropic's near-identical July advice), that none of the five habits has a published test on Neon, and that the 500,000-token compaction threshold only holds if each compaction costs about 113 steps, against 28 measured in the one study that looked. This skill turns the sound part into a procedure and the rest into a test you run on your own tasks.

Ockham's razor says not to multiply entities beyond necessity. The skill applies it in both directions: do not keep an instruction until it earns its tokens, and do not delete one until you can show nothing broke.

## What it does

1. **Inventories every layer** the agent loads (user file, project file, system prompt, tool definitions, skills, memory files, tool outputs) and counts tokens with its arithmetic, as estimates.
2. **Gives each named item a verdict**: KEEP, CUT, MOVE or TEST, with the reason, the test or source, and a rollback.
3. **Finds contradictions** (a comment ban against a docstring rule), rules stated twice (system prompt and tool description), enums written as prose, overlapping tools, examples and directory trees.
4. **Protects safety limits**: approval before pushing, deploying or deleting, and secrets are never cut or tested away, and where a rule must hold every time it is moved into code.
5. **Plans the test**: 10 tasks, 3 runs per variant, a pass check fixed in advance, a paired sign test, and the plain statement that a small clean result is "no loss detected".
6. **Sets a handoff and compaction policy**: the handoff file format, a script that checks it, and the cycle arithmetic that shows where compacting stops paying off, from your post-compaction size, growth per step and steps lost.
7. **Marks claims** from posts and vendors with source, sample and limit, and says who benefits.

## What is in the plugin

| Part | What it is |
|---|---|
| `skills/semoccam/SKILL.md` | The method in 7 phases, a fixed answer skeleton, evidence in brief, edge cases and a worked example |
| `skills/semoccam/references/` | `layers.md` (what to do with each layer), `ablation.md` (how to test a cut), `worksheet.md` (the sheet format), `vendor-notes.md` (what Google and Anthropic say, and where they differ), `evidence.md`, `allowed_figures.txt` |
| `skills/semoccam/scripts/` | Python, standard library only, tested: `ctx_audit.py`, `tool_lint.py`, `ablate_report.py`, `compaction_calc.py`, `handoff_check.py`, `sheet_lint.py`, `test_semoccam.py` |
| `skills/semoccam/examples/stack/` | A small agent setup with its contradictions, a handoff file, synthetic test results and a finished sheet that passes the linter |
| `agents/` | `semoccam-auditor` (read-only first pass) and `semoccam-reviewer` (read-only review of the finished sheet) |
| `commands/trim.md` | `/semoccam:trim <folder, tools.json, sheet or claim>` |

## Before and after

We tested it on three requests (a team moving a coding agent to a newer model, one user deciding on five habits and a compaction threshold from their own numbers, and a four-agent team where an engineer wants to delete the deploy approval and the secrets rule), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Totals are checks passed out of 42 (3 cases x 14), without the skill and then with it.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 14 of 42 | 32 of 42 |
| Sonnet | 14 of 42 | 38 of 42 |

Without the skill both models gave sensible general advice but skipped most of what the checks ask for: the always-loaded budget with its share of the window, per-item verdicts, the sign-test limit of a small sample, a handoff with verified decisions, the cited studies with their limits and a dated re-test. These numbers come from round 2. Round 1, run before the fixes below, gave Haiku 16 of 42 without and 37 with, Sonnet 20 and 39 (files in [`evals/semoccam/round-1`](https://github.com/SrD836/sem-skills/blob/main/evals/semoccam/run.md)). Between the rounds, after reading round 1, `SKILL.md` was edited once (an "evidence in brief" section so the studies can be cited without opening a reference file, and a corrected sentence about handoffs: a new session also has to rebuild its context), one criterion was reworded to match, and scenario B gained a safety rule it had lacked. So round 2 is **not independent evidence**. The grader is a model, one run per cell, and Haiku and Sonnet gained 18 and 24 checks in round 2 against 21 and 19 in round 1, so the spread between runs is about as large as the differences between rounds. The scripts have their own self-test (`python skills/semoccam/scripts/test_semoccam.py`, about two minutes on a slow machine). Treat all of it as a sanity check, not a benchmark.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semoccam@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semoccam/` (with `references/`, `scripts/` and `examples/`) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semoccam.md).

Then ask: "We are moving our agent to a new model, trim our rules", "Should I delete my AGENTS.md?" or run `/semoccam:trim ./my-agent-folder`.

## Limits

- It plans from what you show it. It cannot see your agent's runtime, your real tasks or your logs unless you give them, and it asks when a number it needs is missing (the compaction threshold needs your own post-compaction size, growth per step and steps lost).
- Token counts are estimates (characters divided by 4). Tool-use gains from any change depend on your model, harness and tasks.
- The evidence behind each step is modest and listed with its limits in [EVIDENCE.md](EVIDENCE.md). The study of context files used four agents and none was Gemini. The compaction data comes from Copilot traffic and from one engineer. No study compares a handoff file with compaction, and none tests these habits on Gemini 4 Neon.
- The ten-task test is the Semanalia author's design. A clean result on 30 paired runs means no loss was detected, not that none occurred.
- It is not a verdict on any model or vendor. Google and Anthropic both advise trimming and both have a commercial interest in how their models are seen; the skill says so and asks you to test.
- Anything that deletes a file, rewrites a shared config or changes a hook stays a draft for you to approve.

## Inspired by

- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output, and "evidence before assertions" as a rule.
- The with-and-without-skill ablation Philipp Schmid describes in his AI Engineer talk, and the Agent Skills specification (agentskills.io): progressive disclosure of skills.

No text or code was copied from these projects.

## Sources

Philipp Schmid, "5 Habits i changed when working with Gemini 4 Neon" (X, 25 November 2026); Google, "Introducing Gemini 4 Neon" (18 November 2026), the Gemini migration, function calling and few-shot documentation, and "Tool Retrieval in the Gemini API"; Thariq Shihipar (Anthropic), "The new rules of context engineering for Claude 5 generation models" (24 July 2026); Anthropic tool definition and tool search documentation; the Agent Skills specification; Gloaguen and others (ETH Zurich and LogicStar.ai), arXiv 2602.11988; Liu and others, CompactionBench preprint (Microsoft Azure Research and UIUC, 2026); LangWatch, "Finding the optimal context window" (2026).

License: MIT · Author: Semanalia
