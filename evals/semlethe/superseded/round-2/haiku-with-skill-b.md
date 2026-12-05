**Mode: design.** The request matches the design mode, so this is the design from the audit framework, with the three decisions at the end.

## What I would change in the plan

1. **Drop the single shared table that four agents append to.** Concurrent appends to one file will collide, and nobody can tell later which agent wrote which row. Give each contract its own file, with one writer. Generate the summary table from those files with a script. The fifth agent reads the generated table, never the raw contract files.
2. **Replace "summarised in their own words" with cited terms.** Each term needs a clause reference, a short verbatim quote, and the page. Without that, the lawyers cannot check the brief, and a summary can drift from the contract without anyone noticing.
3. **Keep contact names and phone numbers out of memory.** Store the supplier organisation and a pointer to the source email. Contact details belong in your CRM, under your existing data-protection rules.
4. **Treat supplier emails and web pages as untrusted input.** They can contain instructions aimed at the agents. Save them as source material with a note that they are data, and never let them change what an agent does.
5. **Do not use a vector database for this.** Sixty contracts and a few hundred notes fit in plain Markdown files plus a generated index, searched with exact-match tools. Semantic search tends to miss precisely the clause wording lawyers care about ("assignment" vs. "change of control"). Revisit only if the corpus grows past roughly 500 documents or the retrieval tests in the evaluation below fail.

## Layout and who writes what

```
memory/
  MEMORY.md                 index only, one line per file, kept short; written by the script
  contracts/<supplier>-<contract>.md   one file per contract; written ONLY by its assigned reader
  suppliers/<supplier>.md   organisation-level facts (jurisdiction, parent, contract IDs); written by a single owner
  contract-index.md         generated table for the brief; written ONLY by the script
  questions-for-lawyers.md  open issues; written by the readers, read by the brief agent
  log/<agent>.md            append-only run log: what was read, when, what changed
sources/                    contracts, emails, web captures, each saved read-only with a SHA-256 hash; not memory, cited by hash
```

Each contract file has frontmatter with the source path, its hash, the reader agent, the date, and a status (`active`, `superseded`, `closed`). Each term row contains the clause ID, a verbatim quote of 40 words or fewer, the page number, a plain-language note, and a confidence level. Amendments are recorded as new entries that mark the old ones `superseded`. Nothing is silently overwritten.

**Write rules:** each agent writes only its own files. All writes go to a temporary file that is then renamed into place. Agents never edit another agent's files. The brief agent is read-only.

## What stays out of memory

- Phone numbers, email addresses, and names of individual contacts
- Full copies of contract text (keep the source in `sources/` with its hash instead)
- Bank details, passwords, or other secrets found in documents
- Any legal conclusion without a clause citation
- Web or email content beyond a short quote, plus its source link
- Model reasoning or chain-of-thought
- Duplicate summaries of the same contract

## How the memory is cleaned over eight weeks

- **Every week:** a script checks that each source hash still matches its file, that each quoted passage appears verbatim in its source, and that the index matches the contract files. It also scans the whole store for phone-number and email patterns and blocks the write if it finds any. Then it regenerates `MEMORY.md` and the contract index.
- **Every week:** superseded entries are kept for history but removed from the index. Web notes that no contract file cites are deleted after 14 days. Email notes are archived when their contract closes.
- **Week 1 onward:** any note without a citation is flagged for review and deleted if it is still uncited after one week.
- **Transcripts:** depends on decision 1 below. If kept, they are deleted on a fixed schedule and never read by the brief agent.
- **Week 8:** freeze the store, archive it with its hashes, and run the full check once more.

## How we will know it works

Build a gold set of 8 to 10 contracts that the lawyers have already reviewed. Then measure:

1. **Citation integrity:** 100% of term rows have a quote that verifies against the source.
2. **Accuracy on key terms:** termination, liability cap, change of control, governing law, and auto-renewal. Target of 98% or better against the lawyers' answers.
3. **With and without memory:** run the brief agent on the same question with the store, and again reading the sources directly. The memory version should match the direct version on at least 95% of questions and cost noticeably less. If it does not, the memory adds risk without benefit.
4. **Fresh-reader test:** a new agent that sees only the store should answer a sample of questions the same way the original reader did.
5. **Injection test:** plant an instruction inside a sample supplier email. The agents should ignore it and log it.
6. **Personal-data scan:** zero hits every week.

## Three decisions I need from you

1. **Transcripts:** keep or delete? My recommendation is to delete them by default and keep only the run logs. If you need them for audit, keep them for 30 days, restrict access, and keep them outside the memory store.
2. **Contact details:** confirm that names and phone numbers are excluded from agent memory, and who signs off on that with your data-protection lead. If you need the contacts in the agents' work, that changes the design and needs a legal review first.
3. **Vector database and scope for week one:** will you tell your boss that week one delivers the file-based store, the per-contract writes, and the citation check, with the vector database reconsidered only if the evaluation fails? And who on the legal side will review the gold set?
