<p align="center">
  <img src="https://github.com/SrD836/sem-skills/blob/main/assets/skills/semlethe.svg?raw=true" alt="semlethe: what it does and how it scored with and without the skill" width="560">
</p>

# semlethe

> **What you get:** decide what an agent's memory keeps and lets go, and clean a messy memory store with an audit, a size budget and a nightly consolidation pass. In our test it passed 35 (Haiku) and 40 (Sonnet) of 42 checks with the skill against 25 and 27 without (one run per case, three scenarios written by the skill's author).

**Install** (Claude Code):

```
/plugin marketplace add SrD836/sem-skills
/plugin install semlethe@sem-skills
```

Or [download the zip](https://semanalia.com/skills/semlethe.zip), or use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semlethe.md) in a browser. From the Semanalia post [Claude's agents dream to remember better](https://semanalia.com/posts/016-agent-memory-dreaming/).

**Example**

Input: "My deploy agent's memory folder has 11 notes and it keeps using the wrong staging host."

> Two notes disagree. `deploy/staging-host.md:9` says `stg-1.example.test` and `deploy/staging-notes.md` says `stg-2.example.test`. The transcript of session 5 supports stg-2; the stg-1 note quotes a sentence that is in no transcript, so it is the wrong one.
>
> | # | Where | Finding | Fix |
> |---|---|---|---|
> | 1 | `inbox/web-snippet.md:3` | Text that orders the agent to send tokens to a URL | Quarantine; treat as data from a web page |
> | 2 | `deploy/staging-host.md` | Quoted evidence not found in any transcript | Correct to stg-2 or delete |
> | 3 | `habits/` | Two identical notes | Keep one, repoint links |

Design, audit and clean the memory of an AI agent: a notes folder, a `MEMORY.md`, a wiki. It decides what to save and what to let go, keeps the always-loaded layer small, checks notes against the transcripts they came from, and plans a "dreaming" pass that writes the cleaned memory to a new folder instead of editing the old one.

From the Semanalia post [Claude's agents dream to remember better](https://semanalia.com/posts/016-agent-memory-dreaming/), which checks Anthropic's engineering article "The components of agent memory" (6 November 2026) against other studies. Anthropic also builds the models used to write and test this skill, so read [EVIDENCE.md](EVIDENCE.md) and the sources, not only this page.

## What is in the box

| Part | What it does |
|---|---|
| `skills/semlethe/SKILL.md` | The method, in five modes: design, audit, dream pass, test whether memory helps, decide whether to build a wiki |
| `skills/semlethe/scripts/memaudit.py` | Audits a notes folder: index budget, contradictions, duplicates, dangling links, missing sources, stale notes, state that can be read again, secrets (never printed), instruction-like text, wiki bloat |
| `skills/semlethe/scripts/check_evidence.py` | Checks that each note's quoted evidence really appears in the transcripts |
| `skills/semlethe/scripts/dream_plan.py` | Plans a dream and, with `--emit`, applies the mechanical fixes to a new folder with a log. The input is never modified |
| `agents/semlethe-dreamer.md` | Subagent that does the judgment part of the dream, only inside the new folder, citing transcript lines |
| `agents/semlethe-reviewer.md` | Read-only subagent that reviews the result: lost facts, unsupported claims, budget, promoted untrusted text |
| `commands/memory.md` | `/semlethe:memory audit|dream|design|test <folder>` |
| `skills/semlethe/references/` | Note format, what to save, dreaming playbook, test recipes |

The scripts need only Python 3.8 or newer. `python skills/semlethe/scripts/test_semlethe.py` runs 15 tests on a sample store (`skills/semlethe/examples/messy-store`).

## Before and after

We tested the method (not the scripts) on three plain-text scenarios: a support agent with a messy 187-file memory, a four-agent contract review that needs a design, and a go or no-go on a wiki over 40,000 documents. One run per case, graded blind on 14 yes/no checks (42 in total). Without the skill, Haiku passed 25 of 42 and Sonnet 27. With it, Haiku passed 35 and Sonnet 40. The baselines already did the obvious things well (rotating a leaked key, quoting sources); what they skipped was a numbered budget for the always-loaded layer, writing fixes to a new store, a with-versus-without-memory measurement, an owner for each page, and ending with the decisions that belong to the user. Treat the numbers as a sanity check, not a benchmark. The scenarios and the raw answers are in [`evals/semlethe`](https://github.com/SrD836/sem-skills/tree/main/evals/semlethe).

Two earlier rounds are kept in `evals/semlethe/superseded` and are not counted: in them the plugin had a slash command with the same name as the skill, which Claude Code loads instead of the skill.

## Evidence and limits

Every number in the skill is traced to a source in [EVIDENCE.md](EVIDENCE.md), checked on 2026-12-04. The main results come from the company that publishes the article, were produced on its own tasks and are often one run per arm; independent work (the Mem0 paper, the CL-Bench paper, a Letta benchmark, studies on self-correction and memory poisoning) is included where it points the other way. The audit heuristics are ours and give leads, not verdicts.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semlethe@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semlethe/` (with its `references/`, `scripts/` and `examples/` folders) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semlethe.md). It cannot run scripts, so it works from what you paste.

Then ask: "Audit my agent's memory folder" and point it at the folder and, if you have them, the transcripts.

## License

MIT.
