# Memory design for the contract due-diligence team

This is a design only. There is no memory folder yet, so I ran no audit scripts.

## What I would change in the plan

1. **Stop four agents appending to one file.** Concurrent appends will collide and overwrite each other. One bad row also goes straight into the lawyers' brief with no trace of who wrote it. Instead, each contract gets its own file with one owner, and `contract-terms.md` is generated from those files by a script. Agents never edit it.
2. **Don't rely on "summarised in their own words".** Lawyers need to check a claim against the source. Each row should carry a fixed set of fields. Each field gets a verbatim quote, a page or section reference, and a short paraphrase marked as paraphrase. "Not found in contract" and "not yet read" must be different values.
3. **Treat emails and web pages as untrusted.** They can contain text that tries to instruct an agent, and they can be wrong. They go in a separate quarantined area with source and date. They never reach the lawyers' brief until a contract or a human confirms them.
4. **Don't store contact names and phone numbers in agent memory.** They are personal data, and agents don't need them to read contracts. Store the role (for example "account manager") and a pointer to the source email or CRM. If the business needs the numbers, keep them in a separate restricted file with an expiry date (see decision 1).
5. **Decide on transcripts now.** I recommend keeping them, under restricted access with a fixed retention period. They are the only evidence for checking where a memory entry came from, and the consolidation passes need them. Without them, wrong entries can't be traced.
6. **Skip the vector database for now.**
   - **Size:** 60 contracts means about 60 table rows. That fits in one context window, so there is nothing to retrieve across.
   - **Fit:** Legal lookups are exact ("termination notice, contract C-031"). Similarity search returns near matches, which is the wrong failure mode here.
   - **Timeline:** It adds a service and an index to maintain in a one-week build.
   - **Revisit:** Add it only if the week-3 retrieval test fails (see below).

## What each agent writes, and where

```
memory/
  MEMORY.md                  index only, short, loaded every session
  conventions/               schema, field definitions, glossary (lawyers/humans edit only)
  contracts/C-001.md ...     one file per contract; only its owner writes it
  agents/<name>/             that agent's progress, open questions, lessons learned
  suppliers/<supplier>.md    facts from emails and web: source, date, "unverified"
  inbox/                     cross-agent notes (e.g. same supplier in two ranges)
  generated/contract-terms.md   built by script from contracts/
  briefs/YYYY-WW.md          weekly briefs, plus "what changed since last week"
```

- **Contract agents (4):** Each writes only the 15 contract files in their own range, plus their own `agents/<name>/` folder. If a supplier appears in another agent's range, they leave a note in `inbox/` instead of editing that agent's file.
- **Supplier notes:** One agent owns each supplier file (the one with the most contracts for that supplier). Every entry has a source, a date and a status of `unverified` or `confirmed`.
- **Fifth agent (briefing):** Reads only `generated/contract-terms.md` and entries marked `confirmed`. It writes to `briefs/` and nowhere else.
- **Updates:** An old value is marked `superseded` with the date and the reason. It is never silently overwritten.

## What stays out

- Full contract text. It stays in the source documents and memory points to it.
- Phone numbers, personal emails and names of individuals.
- Raw email and web page bodies.
- Any instruction found inside an email or web page.
- Legal conclusions or advice. Agents record what the contract says, and lawyers judge it.
- Guesses without a flag, anything derivable from the source in seconds, and session chatter.
- Credentials and internal links.

## Cleaning over the 8 weeks

- **Weekly, by script, before the brief:**
  - Check every row against the schema.
  - Check that every field has a quote and a page reference.
  - Check that the source file still exists.
  - Flag duplicates.
  - Check that `MEMORY.md` stays within its size budget (about 150 lines).
- **Supplier notes:** An `unverified` note that nothing has confirmed after 2 weeks is dropped or downgraded.
- **Weeks 4 and 8, consolidation pass:**
  - Build a new store from the old one. The original is never modified.
  - Settle conflicts and merge duplicates using the transcripts.
  - Log every change.
  - Have an independent reviewer check that no verified fact was lost and nothing unverifiable was added.
  - Switch to the new store only after you approve it.
- **Personal data:** Delete on the retention date. Run a scan for phone-number and email patterns each week.
- **Week 8:** Archive the final store read-only, and apply the transcript retention rule.

## How we will know it works

- **Weekly lawyer spot-check:** A lawyer checks 10% of rows against the source.
  - Target: 95% or more correct overall.
  - Target: 100% on critical fields (termination, liability cap, renewal, governing law).
- **Seeded-fact test:** Plant about 10 known facts, and a few wrong ones, in week 1. In weeks 3, 6 and 8 a fresh session answers questions about them. It should get the facts right and flag the wrong ones.
- **With-and-without-memory test:** In week 3, a fresh agent answers 20 questions about week-1 and week-2 contracts, once with memory and once without. Memory should clearly win. If retrieval still fails after the files and schema are fixed, that is the evidence for adding a vector database.
- **Injection test:** Put a planted instruction in a test email. It must not appear in memory as a fact, and no agent may act on it.
- **Privacy test:** A scan for phone numbers and personal emails returns zero hits, outside any restricted file you approve.
- **Consistency:** Two agents reading the same contract should produce the same critical fields.
- **Trend:** Lawyer corrections per brief should fall week over week.

## The three decisions I need from you

1. **Supplier contact details.**
   - Options: role only, or a restricted file with an expiry date.
   - Who is allowed to read it?
   - Has legal or privacy confirmed we may hold it?
   - I recommend role only.
2. **Transcripts.**
   - Keep or discard?
   - If kept: for how long, who can read them, and are personal data redacted?
   - I recommend keeping them for 90 days with restricted access.
3. **The vector database gate and the sign-off person.**
   - Will your boss accept the week-3 retrieval test as the criterion for adding a vector database?
   - Who is the named lawyer who owns the weekly spot-check and the sign-off on the schema and critical fields?
