<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semtabula.svg" alt="semtabula: what it does and how it scored with and without the skill" width="560">
</p>

# semtabula

<!-- glance -->
**What you get:** A way to find out what you think by writing: a messy first draft you keep, a ledger of claims with a test for each, a plain statement and a record of what changed in your mind. You hold the pen.

**Measured:** On a new case (a founder's notes on dropping free trials), Haiku passed 7 of 8 checks with the skill and 2 of 8 without it; Sonnet 8 of 8 against 2 of 8. One case, one run per cell, graded blind; details in [evals/semtabula](https://github.com/SrD836/sem-skills/tree/main/evals/semtabula).

**Install in Claude Code:**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semtabula@sem-skills
```

**Or download:** [semtabula.zip](https://semanalia.com/skills/semtabula.zip) · **From the post:** [Writing to find out what you think](https://semanalia.com/posts/025-writing-to-think/) · **Worked example:** [see the full case](https://github.com/SrD836/sem-skills/blob/main/plugins/semtabula/skills/semtabula/examples/pricing-session/README.md)

> **You ask:** I cannot decide whether to move to annual pricing. Everyone says annual is better. Our monthly churn is 4.1 %.
>
> **You get:** A ledger of claims with a test each; "4.1 % is low" fails the calculation (0.959^12 = 0.605, so about 39.5 % of customers leave within a year); a plain statement of at most 45 words and a cold read before you decide.
<!-- /glance -->

Turn a fuzzy idea or an undecided question into a text that clarifies what you think. You write a messy first draft; scripts freeze it, pull out its claims, recompute its numbers and measure what an editing pass changed; one agent asks questions when you are stuck; another reads the result cold and checks it against a thinking receipt. The agents ask, check and review. They do not hold the pen.

From the Semanalia post [Writing to find out what you think](https://semanalia.com/posts/025-writing-to-think/), which checks Murat Demirbas's essay "Writing as a thinking tool" (7 November 2026) against the studies on writing and learning. Anthropic builds the models used to write and test this skill, so read [EVIDENCE.md](EVIDENCE.md) and the sources, not only this page.

## What is in the box

| Part | What it does |
|---|---|
| `skills/semtabula/SKILL.md` | The method, in four modes: run a session, audit a finished text, set up a writing cadence, recover a text an agent wrote. Includes a ten-point contract for answering in one message |
| `skills/semtabula/scripts/workspace.py` | Creates the session folder, freezes the first draft with a hash and reports whether it was altered, says which stage is next |
| `skills/semtabula/scripts/draftstats.py` | Sentence length, hedges per 100 words, hand-wave phrases with line numbers, open questions (English and Spanish) |
| `skills/semtabula/scripts/claims.py` | Pulls claims out of a draft into a ledger and checks that none is marked done without a real test |
| `skills/semtabula/scripts/tidy_diff.py` | What an editing pass kept, reworded and cut; parked sentences that came back; verified claims that vanished |
| `skills/semtabula/scripts/receipt_check.py` | Checks the thinking receipt is complete and consistent with the drafts; flags text that was generated and records no human input |
| `skills/semtabula/scripts/cadence.py` | Writing log, report on sessions against a plan, and a calendar file of writing slots |
| `agents/semtabula-interviewer.md` | Asks one sharp question when you are stuck, or names the steps your draft skips; never writes |
| `agents/semtabula-reviewer.md` | Read-only reviewer: cold read first, then the receipt against the drafts, the numbers and the sources |
| `commands/think.md` | `/semtabula:think session|audit|cadence|recover <question or path>` |
| `skills/semtabula/references/` | Drafting protocol, claim tests, agent roles, thinking receipt |
| `skills/semtabula/examples/pricing-session/` | A finished session with invented data: the messy dump, ledger, tidy pass and receipt |

The scripts need only Python 3.8 or newer. `python skills/semtabula/scripts/test_semtabula.py` runs the tests; on a machine where each Python start takes seconds the full run takes a few minutes.

## Before and after

We tested the method (not the scripts) on three plain-text scenarios: a manager's messy dump about rewriting a service, a memo an AI wrote from a 60-word prompt, and a writer who waits for inspiration. One run per case, graded blind on 12 yes/no checks (36 per model and condition).

| Model | Round 1 without skill | Round 1 with skill | Round 2 without skill | Round 2 with skill |
|---|---|---|---|---|
| Haiku | 16 | 23 | 15 | 34 |
| Sonnet | 14 | 33 | 14 | 36 |

Round 1 is the first run of the skill as first written. Between the rounds I edited `SKILL.md` once, after reading round 1, by adding a ten-point contract for single-message answers, so round 2 is not independent evidence; it shows the edit closed the gaps the grader found. What the baselines skipped: a messy draft kept as a baseline, a ledger of claims with a test each, a before-and-after record of belief, a cap on the plain statement, an independent cold read, and honest limits. They did the arithmetic well and often wrote the memo for the user. Treat the numbers as a sanity check, not a benchmark. The scenarios and the raw answers are in [`evals/semtabula`](https://github.com/SrD836/sem-skills/tree/main/evals/semtabula).

## Evidence and limits

Every number in the skill is traced to a source in [EVIDENCE.md](EVIDENCE.md), checked on 2026-12-04. The research on writing-to-learn finds small average effects that depend on how people write, mostly with students; the claim that a well-written text no longer proves thinking rests on logic and on one small preprint with published criticism. The skill promises a method, never a result. The time boxes and thresholds are defaults of this skill, labelled as such.

## Self-test

From `skills/semtabula/scripts/` run `python -m unittest test_semtabula -v` (21 tests, Python 3.8 or later, nothing else).

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semtabula@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semtabula/` (with its `references/`, `scripts/` and `examples/` folders) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semtabula.md). It cannot run scripts, so it works from what you paste and asks you to write.

Then say: "I cannot settle whether to rewrite our billing service, help me think it through by writing", or point it at a memo and ask whether the thinking behind it is visible.

## License

MIT.
