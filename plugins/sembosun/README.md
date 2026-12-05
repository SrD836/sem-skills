<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/covers/sembosun.svg" alt="sembosun: decide what to keep up, and what to let rot" width="720">
</p>

# sembosun

> **Turn what you have to keep up into a one-page maintenance sheet: what to maintain, what to let rot, the smallest dose of upkeep and whether the week has slack.** In a blind test on a new case written after the last edit, answers with the skill passed 12 of 14 checks (Haiku) and 14 of 14 (Sonnet), against 4 and 3 without it. One case, one run per model ([details](https://github.com/SrD836/sem-skills/blob/main/evals/sembosun/README.md)).

**Install:** `/plugin marketplace add SrD836/sem-skills`, then `/plugin install sembosun@sem-skills`. Or [download the zip](https://semanalia.com/skills/sembosun.zip). Other agents: copy `skills/sembosun/` into your skills folder.

**Example.** You have 6 hours a week for upkeep and 6 committed: load 100 %, so 1.2 hours must go to reach 80 %. Adding a 2-hour podcast makes it 133 %, and the pre-mortem's decision is to skip it until the load is lower. More in the [worked example](https://github.com/SrD836/sem-skills/blob/main/plugins/sembosun/skills/sembosun/SKILL.md) inside `SKILL.md` and a [full real run](https://github.com/SrD836/sem-skills/blob/main/examples/sembosun/real-case.md). Source post: [014-assume-entropy](https://semanalia.com/posts/014-assume-entropy/).

**Does it trigger by itself?** With all 21 plugins loaded and Haiku answering, it was invoked in 5 of 6 runs (2 relevant requests, 3 repetitions each; 3 of 6 before the description was rewritten) and in 0 of 3 runs of 1 near-miss request ([results](https://github.com/SrD836/sem-skills/blob/main/evals/sembosun/trigger_results.json)). If it does not fire, name it: "use the sembosun skill".

Audit what you have to keep up, whether it is a project, a routine, a business, a set of friendships or a system of AI agents, and turn it into a one-page maintenance sheet. It asks what would fall apart in 90 days, splits the list into "maintain" and "let rot" on purpose, sizes the smallest dose of upkeep, checks that the load leaves slack, sets dated reviews for the checklists and automations themselves, and runs a pre-mortem on anything new.

From the Semanalia post [Does Everything Decay If You Stop Tending It?](https://semanalia.com/posts/014-assume-entropy/), which reads and fact-checks JA Westenberg's article "Assume Entropy." (X, 23 November 2026). The article argues that everything you create decays unless you keep up the upkeep, and that you should budget for it and choose what to let rot. The fact-check found that the direction holds (muscle, friendship and software all get worse without care), that "entropy as disorder" is a metaphor, and that several figures have no source: bridges costing ten times more, the Checklist Manifesto attribution, a monthly message keeping friendships. This skill turns the sound part into a procedure and the rest into questions it asks before it plans.

A bosun is the crew member who looks after the ship while everyone else sails it. The skill does that job for you.

## What it does

1. **Takes an inventory** of everything that can decay, across body, home, money, people, work, skills, beliefs and systems, using dates you can check rather than memory.
2. **Runs the 90-day test.** For each item: what breaks if nobody touches it for 90 days. Two lists come out: maintain, and let rot (a decision with a named loss and a revisit date).
3. **Prices the upkeep.** Hours per week for what you keep, and what the things you own cost to keep over the years.
4. **Sizes the smallest dose.** A day and slot, a dose you can read in four weeks, an owner and a floor for a bad week, all labelled as hypotheses.
5. **Checks the slack.** Utilisation and what running tight costs, with the arithmetic, and how many hours must go to reach 80 %.
6. **Reviews the system itself.** Dated reviews of the checklists, automations and agents, and a deletion rule.
7. **Runs a pre-mortem** on anything you are about to add.
8. **Applies the same audit to a system of AI agents:** stale prompts and skill files, scheduled jobs with no owner, models that changed under an untouched prompt, keys about to expire.

## What is in the plugin

| Part | What it is |
|---|---|
| `skills/sembosun/SKILL.md` | The method in 8 phases, with a fixed answer skeleton |
| `skills/sembosun/references/` | `worksheets.md` (templates), `evidence.md` (every figure with its source), `claims.md` (what holds up in the essay), `agent-systems.md` (the audit for agents), `allowed_figures.txt` |
| `skills/sembosun/scripts/` | Python, standard library only, tested: `scan_decay.py` (folder scan), `decay_audit.py` (maintain, let rot, review), `upkeep_cost.py`, `slack_calc.py`, `plan_lint.py`, `test_scripts.py` |
| `agents/` | `sembosun-auditor` (read-only inventory) and `sembosun-reviewer` (read-only review of the finished sheet) |
| `commands/upkeep.md` | `/sembosun:upkeep <what to audit, a folder, a CSV or a sheet>` |

## Before and after

We tested it on three requests (a freelance translator whose week is 100 % full, someone reading a viral thread with six claims, and a team whose AI agents and cron jobs have gone unreviewed), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Totals are checks passed out of 42 (3 cases x 14), without the skill and then with it.

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 5 of 42 | 39 of 42 |
| Sonnet | 5 of 42 | 41 of 42 |

Without the skill both models gave sensible general advice but skipped most of what the checks ask for: a utilisation figure, two named lists with accepted losses, owners, floors, dated reviews of the system itself and a pre-mortem. These numbers come from the fourth run of the evals. Three earlier runs, kept in [`evals/sembosun/superseded`](https://github.com/SrD836/sem-skills/blob/main/evals/sembosun/README.md), were made while a command with the same name as the skill shadowed it, so they did not measure the skill; in them, Sonnet scored 9 of 42 without and up to 40 with it, and Haiku 7 and 12. Between those runs `SKILL.md` was edited twice after reading failures in the same three cases (first an answer skeleton, then "print the whole sheet in the reply" with a load line first), so the final result is **not independent evidence**: the skill was tuned to these cases. The grader is a model, and its list of allowed facts omitted one figure the skill uses (Spain's CPI in October 2026), which cost a few points. The scripts have their own self-test (`python skills/sembosun/scripts/test_scripts.py`). One run per cell, so treat the numbers as a sanity check, not a benchmark.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install sembosun@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/sembosun/` (with `references/` and `scripts/`) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/sembosun.md).

Then ask: "Audit what I'm neglecting. Here is my list", "What will fall apart if I stop for three months?" or run `/sembosun:upkeep my agents and cron jobs`.

## Limits

- It plans from what you tell it. It cannot see your real week, your files or your agents' runtime unless you show them, and it asks when a number it needs is missing.
- File dates measure when something was saved, not whether it is still right. A fresh checkout resets them.
- The evidence behind each step is modest and listed with its limits in [EVIDENCE.md](EVIDENCE.md). The only trial of a minimum dose is about strength training. The queue arithmetic is an illustration, since a calendar is not a random queue. Nothing shows that a given cadence works across people, and the method itself is the Semanalia author's design.
- Physics is a metaphor here: the second law applies to isolated systems, and a friendship or a business is not one.
- It does not give medical, legal, tax or investment advice. If you describe exhaustion or a health problem, it says that is outside what it can judge.
- Anything that deletes, pays, rotates a key or switches a job off stays a draft for you to approve.

## Inspired by

- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output, and "evidence before assertions" as a rule (its verification-before-completion skill).
- Gary Klein's pre-mortem (Harvard Business Review, 2007) and Tom DeMarco's *Slack* (2001): an article and a book; nothing was copied from them.

No text or code was copied from these projects.

## Evidence

Every claim and number the skill uses, with the source, how it was read and how far it goes, is in [EVIDENCE.md](EVIDENCE.md). The short version: the studies support the parts (a trial of minimum doses in strength training, a review of muscle loss, spaced practice, friendship closeness and contact, belief perseverance, the surgical checklist). They do not test the skill as a whole.

## Sources

JA Westenberg, "Assume Entropy." (X, 23 November 2026); Mitchell and others (2012); Bickel, Cross and Bamman (2011); Spiering and others (2021); Haynes and others (2009); Cepeda and others (2006); Bahrick (1984); Roberts and Dunbar (2011); Anderson, Lepper and Ross (1980); Mitchell, Russo and Pennington (1989) and Klein (2007); FHWA, *Pavement Preservation Compendium II*; INE, CPI October 2026; Schrödinger, *What Is Life?* (1944); DeMarco, *Slack* (2001).

License: MIT · Author: Semanalia
