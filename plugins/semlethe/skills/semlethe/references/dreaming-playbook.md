# Dreaming playbook

A dream is a pass between sessions in which a model rereads the transcripts and the notes and produces a better store. The idea comes from "sleep-time compute", published by researchers at Letta and UC Berkeley (E10), and from the way people consolidate memory while they rest. The managed version is a research preview in Claude Managed Agents: it takes a store and 1 to 100 session transcripts, writes a new store, never changes the input, bills at normal token rates and typically runs minutes to hours (E9). You can run the same pattern yourself with any model and `scripts/dream_plan.py`.

## The ground-truth ladder (what may settle a disagreement)

1. A tool result or test run, or the live system (strongest, if safe to query).
2. A transcript line of what the user or a tool said.
3. A document the user owns.
4. The model's own recollection or reasoning: not enough on its own. Models asked to correct themselves without outside feedback often get no better and sometimes worse (E15).

A correction that cannot cite rung 1 to 3 is recorded as `verified: no`, not applied as truth.

## Before you start

- Snapshot or version the input. The dream writes to a new folder.
- Decide scope: the notes most likely to change (environment facts, plans), then the most-used, then the rest.
- Decide the batch: the first run covers a handful of sessions (the platform docs advise starting small and scaling once curation quality is good, E9).
- Set a cost cap. Reading everything again is not free, and the published authors say checking all memories may not be practical (E1).

## Operation 1: correct

Why: a note is written from one session's view and may be wrong from the start, or drift as the environment changes. A wrong note is trusted and carried into every later session (E1, E14).

Steps for each flagged note:
1. Read the note and its `evidence`/`source`.
2. Find the transcript lines on the same subject (grep key terms). Read around them.
3. Decide: confirmed (set `verified` to today, cite the line), wrong (rewrite from the transcript, keep the old claim in a "Was:" line with the reason), or unsettled (set `verified: no`, add a one-line "Open question").
4. If the wrong note caused a failure in a transcript, add that case to the rule's "Why it is true".

Worked case from the article (E4): a note put a landmark on the east side of a mountain. The agent walked off a ledge three times and then gave up. A dream rechecked the note against the transcript, found the error and rewrote it; the corrected run entered the cave and reached the next city at action 1,935 (single run).

## Operation 2: create

Patterns that no single session could see: the same mistake in four sessions, a convention seen in three databases, a link to a page that was never written. Write the rule with the sessions that support it. Close dangling links: repoint to the right page, or create the missing page, or remove the link. In one published second pass, 9 links to a missing page were repointed and 3 pages added (an index and two others, E6).

## Operation 3: represent

Build maps only when they help the questions you actually ask.
- **Index**: one line per note; always cheap.
- **Wiki**: pages per subject, linked. One agent per page; exact quotes for exact terms; a shared log for coordination; merge duplicates; check each claim against the source (E5).
- **Reflect on failures to improve the build instructions**: in one test the first wiki lost facts (41 of 57), a loop that asked the model to reflect on what failed and rewrite the build instructions produced per-contract pages and 57 of 57 (E7).
- **Stop rule**: compare store size with source size (`memaudit.py --corpus`). At 1.0 times or more, the map abstracts nothing. One wiki reached 1.77 times (E6).
- **Keep search**: the wiki alone scored 48% on a 25-question set, search alone 53%, both together 61% (E5).

## Operation 4: promote and demote

The injected layer is loaded into every session, so a wrong or bloated note there costs the most. Promote only notes that are verified and used often; demote anything long to a page and leave a link. Keep the layer inside its budget (200 lines or 25 KB is the Claude Code reference, E8). Nothing from an untrusted source is promoted without human review.

## The dream's output

- A new store folder.
- `DREAM-LOG.md`: every change with its reason, so the pass can be audited or undone.
- `DREAM-TODO.md`: open items that need a person or ground truth you did not have.
- A short summary for the user: counts of notes corrected, created, merged, deleted, promoted, demoted; what is still unverified.

## Acceptance checklist (the reviewer applies it)

- `memaudit.py` shows no `high` finding, no dangling link, index inside budget.
- `check_evidence.py` shows no `NOT-FOUND`.
- Every fact that was verified with a source before is still there, or its removal is logged with a reason.
- Every new claim cites a transcript line or is marked `verified: no`.
- No note from an untrusted source entered the injected layer.
- Store size did not pass source size.
- The old store is intact.

## Cadence

Tune it by how fast the memories go stale and how often they are read: a store about a live environment may need a dream after every few sessions; a store of settled rules, rarely. Watch the audit counts over time (`STALE`, `CONTRADICTION`, `DUPLICATE`): when they stop falling after a dream, the dream is no longer worth its tokens.

## Failure modes

| Symptom | Likely cause | Response |
|---|---|---|
| Dream adds many new notes, store grows | Creation without pruning | Require a deletion or merge for each creation; check the size ratio |
| Corrections agree with the model's guess but not the transcript | Ground truth not provided | Give transcripts; refuse uncited changes |
| A fact disappears | Merge summarised an exact term | Restore from the old store; quote exact terms |
| Contradictions return | Two writers, or a source that really changed | One writer per page; add a date and `review_after` |
| Index keeps growing | Promotion without demotion | Budget check in the acceptance list |
| Injected text in notes | Untrusted content was saved | Quarantine; trace the source; tighten what the agent may save from the web |
