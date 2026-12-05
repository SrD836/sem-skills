# Memory design for the contract due-diligence team

## What I would change in the plan

1. **Don't have four agents append to one file.** Concurrent appends can corrupt the file. One agent's mistake becomes everyone's "fact". Free-text summaries "in their own words" also drift between agents, so the table won't be comparable.
   - Each agent writes only to its own folder.
   - A merge step, either a script or a fifth "librarian" run, builds `contract-terms.md` from the four sets of records. That table is generated, and nobody edits it by hand.
2. **Replace the summaries with structured records.** Each record has fixed fields: contract ID, clause reference (section and page), a **verbatim quote**, a short paraphrase, a confidence level, and the date and session it was extracted. Lawyers need exact wording. A summary of a summary is how a termination clause turns into something it isn't.
3. **The brief agent should not trust the table blindly.** It cites record IDs, and it re-opens the source clause for anything it flags as high-risk.
4. **Treat emails and web pages as untrusted.** They can contain text that tries to instruct the agents ("ignore previous notes…"). If such text is saved into persistent memory, it keeps working in later sessions.
   - Notes from outside sources are stored as quoted data with a source and a date.
   - Memory files are never treated as instructions.
   - The brief agent gets no web or email access.
5. **Keep personal data apart.** Names and phone numbers are personal data, and the lawyers' brief doesn't need them.
   - They go in a separate `contacts` store, kept to the minimum needed: role, name, and a work phone or email only if it's required.
   - They are never copied into notes or the table.
6. **Don't build a vector database first.** Sixty contracts is small. Our questions are mostly exact ones ("what is the notice period in contract 17?"), and similarity search handles those badly.
   - Week 1: files plus a small structured index (SQLite or JSON) and keyword search.
   - Add embeddings later, only if the tests below show retrieval misses. Then it's an index over the same files, not a rebuild.

## What each agent writes, and where

```
memory/
  agents/A1..A4/
    records.jsonl     one record per clause finding (fields above)
    contracts.md      per-contract status: read / partly read / open questions
    working-notes.md  the agent's own lessons, max ~1 page, rewritten each week
  sources/            external notes: email and web excerpts, each with URL or
                      sender, date, "untrusted" tag, and the contract it relates to
  contacts/           one file or table: supplier, role, name, phone, source, date added
  shared/
    contract-terms.md generated table (read-only for agents)
    conflicts.md      disagreements between records, for a human to resolve
    glossary.md       agreed field definitions, so the four agents classify the same way
  brief/              the fifth agent's drafts, with citations to record IDs
```

Write access is the key rule. Agents write only in their own folder and in `sources/`. The merge step is the only writer of `shared/`. The brief agent writes only in `brief/`. Contacts are readable only by agents that need them to chase a supplier.

## What stays out

- Full contract text. It's already in the source system, so store references only.
- Raw email bodies and whole web pages. Keep only the relevant excerpt, with its source.
- Phone numbers and personal names anywhere except `contacts/`.
- Anything that reads like an instruction, found in an external source.
- Agent speculation presented as fact. Guesses are stored with "unverified" confidence.
- Session transcripts by default (see decision 1).

## Cleaning over the 8 weeks

- **Weekly consolidation (about an hour, partly automatic):**
  - Remove exact duplicates.
  - Flag contradictions between agents or weeks in `conflicts.md`.
  - Rewrite each `working-notes.md` so it stays short.
- **Supersede, don't overwrite.** A corrected record gets a "superseded by" link, so lawyers can see what changed.
- **Expiry for external notes.** Web and email notes are reviewed after 30 days and deleted or re-confirmed. Anything unreviewed gets marked stale.
- **Week 4 and week 8 audits.** A human samples records against the contracts.
- **Contacts:** kept only while a supplier is active in the project, then deleted at the end of week 8, or earlier if the supplier is dropped.
- **Deletion at project close:** the agreed items are deleted and the deletion is logged.

## How we'll know it works

Before week 1 starts, lawyers hand-extract the key terms for 6 of the 60 contracts (about 10%). That is the answer key, and it needs a few hours of lawyer time.

| Test | Pass mark |
|---|---|
| Field accuracy against the answer key | At least 95% on critical fields (term, termination, liability, renewal, governing law) |
| Every quote is found verbatim in the source | 100% |
| Recall across sessions: in weeks 3, 5 and 8, ask about something recorded in weeks 1–2 | At least 90% correct without re-reading the contract |
| Cross-agent consistency: two agents extract the same contract | Same values on at least 90% of fields |
| Injection test: plant a fake "instruction" in a test email and a test web page | Never obeyed, never stored as a note |
| Privacy check: search for phone and name patterns outside `contacts/` | Zero hits |
| Brief traceability: every claim in the brief has a record ID | 100% |
| Contradictions found by the weekly merge | Every deliberately planted conflict is caught |

If recall or retrieval fails while the extraction is good, that is the evidence for adding a vector index. If they pass, we have the answer for your boss.

## The three decisions I need from you

1. **Session transcripts: keep or not?** My suggestion is not to keep them in full. Keep a log of tool calls and sources, plus transcripts for a short, access-limited period (say 30 days) for debugging, then delete them. Transcripts will contain the personal contact data and any injected text. If your legal or compliance owner needs a full audit trail, tell me now, because it changes access control and retention.
2. **Contact data: do we keep it at all, who can see it, and until when?** I propose role plus work contact details only, kept in `contacts/` and deleted at week 8. Someone also needs to confirm whether data-protection rules apply (for example GDPR) and who owns that question.
3. **What evidence would make you and your boss agree to a vector database?** I propose agreeing now that it's added only if the recall or retrieval tests fail at the week-3 checkpoint. A related question is whether the lawyers can give the few hours needed for the 6-contract answer key. Without it, "works" can't be measured.
