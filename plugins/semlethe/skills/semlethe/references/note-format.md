# Note format and templates

Plain Markdown, no database. The scripts (`memaudit.py`, `check_evidence.py`, `dream_plan.py`) read exactly this.

## Front matter (all fields optional, but a rule or a fact without `source` or `evidence` is flagged)

```
---
type: rule            # rule | fact | plan | pointer | log
source: transcripts/session-02.md#L4     # where it was learned: a transcript path, a URL, "user", "tool:<name>"
evidence: "rollback with deployctl rollback --to previous"   # verbatim quote; several quotes separated by " || "
verified: 2026-12-01  # the date a check last passed, or "no"
review_after: 2027-03-01   # when to look again; a date, not a promise
authors: agent-a      # who wrote it; two or more authors on one page is flagged
---
```

- `evidence` is checked word for word (case and punctuation ignored) against the transcripts. Quote the sentence that settles it, not a paraphrase.
- `verified` moves only when someone actually re-checked: a transcript line, a test, a tool run. Re-reading the note does not count.
- `source: user` is allowed and honest. `source: web` or `source: email` marks untrusted origin; such notes stay out of the injected layer until reviewed.

## Body of a rule

```
# <imperative, specific title>

<The rule in one or two sentences.>
Why it is true: <what happened, with numbers, so a later session can judge whether it still applies>.
Applies when: <the situation>. Does not apply when: <the exception, if known>.
```

Example title: "Roll back with the tool, never with a revert on main". Poor title: "Deploy tips".

## Body of a fact that must stay exact (contracts, prices, config values, error text)

One page per entity, written by one agent, with the terms copied word for word:

```
# <entity>

> "<exact sentence from the source>" (source, section)
> "<next exact sentence>" (source, section)

Notes: <only what the quotes do not say, labelled as interpretation>.
```

Never merge several entities into one summary table. In the published test, a shared summary table lost 16 of 57 graded facts (E7).

## Body of a plan

Goal, next step, blockers, and an expiry: a plan is deleted or rewritten when its goal is done.

## Body of a pointer

"Where to find X": a path, a query, a command. Pointers are cheap and are what the injected layer should mostly hold.

## Log entries

Events, dated, append-only. Logs are searched, never injected, and are the first thing to summarise into a rule or delete.

## Index (the always-loaded layer): `MEMORY.md`

```
# Memory index

Purpose of this memory in one sentence. What to do before answering: read the page that matches the task.

## Rules that apply everywhere
- [Roll back with the tool](deploy/rollback.md): rule, verified 2026-12-01

## Where things are
- [Staging and hosts](deploy/hosts.md): pointer
- [Payment provider terms](wiki/payment-provider-escrow-agreement.md): exact terms

## Open plans
- [Checkout deploy](plans/checkout-deploy.md): next step, waiting on pipeline
```

One line per note, a link, a type, never the detail. Keep it far under the budget (Claude Code loads the first 200 lines or 25 KB of `MEMORY.md`, E8).

## Dashboard (`global.md`), for agents that run long tasks

Current goal; the plan for the next stage; the agent's own rules for using memory ("write a theory before a test, mark it confirmed or refuted"); links to folders. About a page. This is the shape one strong model used in a long game run (E3).

## Paragraph to give the agent about memory (strong model)

> You have a folder of notes that persists between sessions. Use it for what you worked out and could not simply read again: tested rules, plans, and facts you checked, each with how you know. Write a note only when you can say what future question it answers. Read the index before you start. Correct or delete a note when you find it wrong.

Add for a weaker model: "Read the notes that match the task before answering. When you form a theory about why something failed, write it down, test it, and mark it confirmed or refuted."
