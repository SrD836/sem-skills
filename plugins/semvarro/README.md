<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semvarro.svg" alt="semvarro: what it does and how it scored with and without the skill" width="560">
</p>

# semvarro

<!-- glance -->
**What you get:** A loop that keeps what a team of agents knows true: where each kind of knowledge lives, how agents flag gaps, and how a curator fixes them in small changes a person reviews.

**Measured:** On a new case (refund agents still applying an old return rule), Haiku passed 8 of 8 checks with the skill and 3 of 8 without it; Sonnet 8 of 8 against 4 of 8. One case, one run per cell, graded blind; details in [evals/semvarro](https://github.com/SrD836/sem-skills/tree/main/evals/semvarro).

**Install in Claude Code:**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semvarro@sem-skills
```

**Or download:** [semvarro.zip](https://semanalia.com/skills/semvarro.zip) · **From the post:** [A knowledge factory for your AI agents](https://semanalia.com/posts/015-knowledge-factory/) · **Worked example:** [see the full case](https://github.com/SrD836/sem-skills/tree/main/plugins/semvarro/skills/semvarro/examples/revenue-report)

> **You ask:** Our report agent has run for three weeks and flags keep piling up. What do we change?
>
> **You get:** A table of four documents with the evidence for each: two safe fixes now, one that waits for its owner, and one flag whose text tells an agent to email an export, which a person reads before anything is applied.
<!-- /glance -->

Build and keep honest the knowledge loop of a team of AI agents that do a recurring job for a company. It sorts what the agents need into skills, domain knowledge and data-access guidance, gives them a tool to flag what is missing or wrong, turns the flags and the corrections people make by hand into a ranked queue, applies a curator's small changes to a new copy of the knowledge (never the live one) and measures whether fixed problems stay fixed.

From the Semanalia post [A knowledge factory for your AI agents](https://semanalia.com/posts/015-knowledge-factory/), which checks Harrison Chase's article "How to build a knowledge factory" (21 November 2026) against studies on what happens when several agents write to the same document. Chase's company, LangChain, sells the tools the article mentions and the article publishes no results, so read [EVIDENCE.md](EVIDENCE.md) and the sources, not only this page. Anthropic also builds the models used to write and test this skill.

Named after Varro, the Roman scholar Caesar appointed to oversee the public library of Rome.

## What is in the box

| Part | What it does |
|---|---|
| `skills/semvarro/SKILL.md` | The method, in six modes: design, audit, flag channel, curator cycle, measure the loop, decide whether to build |
| `skills/semvarro/scripts/kf_audit.py` | Audits a knowledge folder: owners, sources, check dates, stale and review-due documents, two documents defining one term, fast-changing numbers inside domain knowledge, data pointers with no how-to or check, broken or deprecated links, near-duplicates, skill headers, secrets (never printed), text that gives orders to agents |
| `skills/semvarro/scripts/kf_flags.py` | The flag tool for agents: evidence rule, secret refusal, order-like text marked `tainted`, duplicate linking, a limit per run, human corrections, an append-only log |
| `skills/semvarro/scripts/curator_plan.py` | Ranks flags, corrections and audit findings into a queue: act now, a person first, watch; calls out problems that came back after a fix |
| `skills/semvarro/scripts/apply_delta.py` | Applies a curator's deltas to a new copy: refuses rewrites, ambiguous matches, unknown signals and unsafe text; parks changes that wait for an owner or a check; keeps a changelog; the input is never touched |
| `skills/semvarro/scripts/loop_metrics.py` | Flag-to-fix time, fixes that came back, acceptance, corrections per week, evidence share |
| `agents/semvarro-curator.md` | Subagent that writes the deltas and applies them to a new folder, never acting on tainted signals or approving its own domain changes |
| `agents/semvarro-reviewer.md` | Read-only subagent that checks a result: traceability, rewrites, approval gates, lost documents, new findings |
| `agents/semvarro-scout.md` | Subagent that dry-runs real tasks against the folder before launch and flags every gap |
| `commands/factory.md` | `/semvarro:factory design|audit|drill|curate|measure <folder>` |
| `skills/semvarro/references/` | Kinds of knowledge, the flag protocol, the curator playbook, storage and formats, measurement |
| `skills/semvarro/examples/revenue-report/` | A small folder with planted problems, an event log and sample deltas |

The scripts need only Python 3.8 or newer. `python skills/semvarro/scripts/test_semvarro.py` runs 34 tests on the sample folder.

## Before and after

We tested the method (not the scripts and not the subagents) on three plain-text scenarios: a report agent with a messy knowledge folder and a manager who wants nightly rewrites, a design for a support team of 6 agents, and a go or no-go on a 40,000-dollar vendor platform for one monthly report. One run per case, graded blind on 14 yes/no checks (42 in total).

| Round | Haiku without / with | Sonnet without / with |
|---|---|---|
| 1 | 27 / 32 | 26 / 37 |
| 2 | 24 / 37 | 25 / 41 |

Round 1 gave +1.7 checks on average for Haiku and +3.7 for Sonnet, short of the bar we set (3 on average for both). We then changed `SKILL.md` once (an explicit answer contract that short and no-go answers must also meet, and a cheap version of the method for a no-go) and ran round 2. Round 2 is not independent evidence: the skill was changed after seeing round 1 on the same scenarios. The baselines were already good at security and at rejecting the nightly rewrite; what they skipped was sorting the knowledge, flag fields, a separate curator with a cadence, a new copy with a changelog, a recurrence measure and a with-versus-without baseline. Treat the numbers as a sanity check, not a benchmark. Scenarios and raw answers are in [`evals/semvarro`](https://github.com/SrD836/sem-skills/tree/main/evals/semvarro).

## Evidence and limits

Every number in the skill is traced to a source in [EVIDENCE.md](EVIDENCE.md), checked on 2026-12-04. The idea itself has no published measurements. The nearest numbers come from other settings: a test where several agents writing one table lost facts (Anthropic), a study where a full rewrite of a context erased detail (Zhang and colleagues) and a vendor's own report on a sales agent with no control group. The audit rules and the metric thresholds are ours and give leads, not verdicts.

## Self-test

From `skills/semvarro/scripts/` run `python -m unittest test_semvarro -v` (34 tests, Python 3.8 or later, nothing else).

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semvarro@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semvarro/` (with its `references/`, `scripts/` and `examples/` folders) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semvarro.md). It cannot run scripts or start subagents, so it works from what you paste.

Then ask: "Audit the knowledge folder my agents read" and point it at the folder and, if you have them, the flags and corrections.

## License

MIT.
