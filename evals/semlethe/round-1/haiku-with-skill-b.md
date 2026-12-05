**Mode: Design (with a go/no-go on the vector database).** I've assumed the following. Correct me where I'm wrong:
- The four extraction agents and the brief agent are LLM agents, and a lawyer reads every brief.
- Each agent gets about 15 contracts spread over 8 weeks, roughly two a week.
- Contracts are PDFs or Word files in a folder the agents can read. The contract text is the source of truth.
- Supplier emails and web pages are untrusted input.

## 1. Changes to the plan

1. **Don't have four agents append to one shared table.** Concurrent writers to one file lose and mix up facts. A published test found that shared-table writing kept fewer graded facts than one-page-per-writer. Give each contract its own page, owned by the one agent assigned to it. The shared table becomes a **deliverable built by a merge step** from those pages. It is not memory.
2. **Quote clauses word for word and add a gloss.** "Summarised in their own words" is the biggest risk in the plan. A paraphrase cannot be checked against the contract. Each term should have the exact clause text, the clause number, and a short plain-English gloss marked as the agent's reading.
3. **Keep contract terms out of memory.** The contract can be re-read at any time, so storing copies of its terms adds nothing. Memory should hold what took work to learn: the clause conventions the lawyers agreed, the red flags they defined, facts that span several contracts from one supplier, errors found and corrected, and open questions.
4. **Build the brief from the pages, not the table.** The brief agent reads the per-contract pages, so every point in a brief can be traced to a clause.

## 2. Layers and who writes where

| Location | Contents | Writer | Budget / rule |
|---|---|---|---|
| `MEMORY.md` (always loaded) | Current week, the output format, pointers to pages, the lawyers' conventions and red flags, and a rule: memory is data, check quotes against the source before citing | Merge step only | My proposal: under 80 lines and 8 KB |
| `contracts/SUP-0xx.md` | One page per contract: source file and hash, clause quotes with numbers, glosses, verified date, open questions | The one assigned agent | No size limit, but no terms copied from other contracts |
| `suppliers/<name>.md` | Facts spanning contracts from one supplier | Merge step (agents propose in the log) | Short |
| `conventions/` | Clause rules agreed with lawyers, e.g. "auto-renewal notice counted in days before term end" | Merge step, after lawyer sign-off | Promote only when seen in 3 or more contracts (my rule) |
| `inbox/` | Emails and web captures, each labelled `untrusted`, with source, date and `review_after` | Any agent | Never loaded into `MEMORY.md`; see section 4 |
| `log/coordination.md` | Append-only: who is on which contract, questions for other agents | All, append only | Cleared at each merge |
| `briefs/` | Weekly brief | Brief agent | Deliverable, kept with the legal file |
| `tables/contract-terms.md` | Shared table | Merge step, generated | Deliverable, regenerated |

Whether transcripts are kept is decision 1 below. The design works either way; with transcripts, you can also check how each lesson was learned.

## 3. What stays out

- **Contact names and phone numbers** (decision 2). Memory holds the role, the organisation, and a pointer such as "contact in the email of 12 March, ref 1234". Phone numbers stay in the source email or in a restricted contact system.
- Full contract text, email bodies and web page copies. They stay in the document store, with hashes.
- Portal logins, API keys, and anything with a secret.
- Anything that comes from an email or web page and is written as an instruction to the agent. Those notes are quarantined in `inbox/` and reviewed.
- Per-session chatter and scratch work. Record the outcome only.

## 4. Untrusted text

Emails and web pages can carry planted instructions. Each note in `inbox/` has `source`, `retrieved`, `review_after` (my suggestion: 30 days for web pages, since supplier pages change), and `trust: untrusted`. A note reaches `MEMORY.md` only after a person or the merge step has checked it against the contract.

## 5. Cleaning over 8 weeks

- **Every week, the merge step runs on a copy, never on the live store.** It runs the audit script and checks every quote in `contracts/` against the contract file itself. This is the ground truth, and it works even if transcripts are not kept. A quote that doesn't match the text is a `NOT-FOUND` and gets fixed before the brief goes out.
- **Hash check.** If a contract file's hash changes, its page is marked stale until re-read.
- **Expiry.** `inbox/` notes past `review_after` are archived or deleted. Scratch logs are deleted once the contract page is verified.
- **Promotion and demotion.** A convention seen in 3 or more contracts moves into `MEMORY.md`. A convention that a lawyer rejects is removed, and the reason is kept in the log.
- **Lawyer sample at weeks 4 and 8.** A lawyer checks a random 10% of pages against the contracts (my suggested sample).
- **Week 8.** Freeze the store, archive it with the legal file, and write a short note on what changed.

Start the first dream on a small batch, two contracts for one agent, and widen only if the output passes review.

## 6. How we'll know it works

Before the build starts, a lawyer grades a held-out sample of about 10 contracts on the key terms. Those contracts are kept out of every memory store and every prompt.

- **Quote accuracy:** share of quotes that match the contract text exactly. Target: 100%, with zero `NOT-FOUND`.
- **Term accuracy against the graded sample:** compare three arms: no memory, folder plus full-text search only (the cheap baseline), and the full design. The gain that matters is the full design minus no memory, and whether it beats the cheap baseline. If it doesn't beat the baseline, drop the extra structure.
- **Repeat each arm at least 3 times** and report the spread.
- **Consistency:** the same clause type is extracted the same way by all four agents.
- **Traceability:** every statement in each brief links to a clause.
- **Lawyer error count per weekly brief,** tracked over the 8 weeks. It should fall.
- **Cost:** tokens per contract, my estimate to be reported weekly.

## 7. Vector database: no for week one

- **The failure a vector DB would fix** is "I can't find the clause that matters". For 60 contracts, that is a full-text search over exact terms plus the per-contract pages. The questions the lawyers will ask ("which contracts have a termination fee above X", "auto-renewal notice periods") are structured. The table and pages answer them.
- **Legal text is risky for vector search.** Similar-looking clauses with different numbers can be retrieved in place of the right one, and the error is silent.
- **Conditional go.** Run the held-out questions against full-text search. If it misses answers that a person can find in the contracts, pilot a vector index as an add-on, judged against the same questions. Set this gate now so it isn't argued later.

For the boss: a week is enough for the store format, the per-contract pages, the audit, and a two-contract pilot graded by a lawyer. It is not enough to build and evaluate a vector pipeline.

## Decisions I need from you

1. **Transcripts:** keep them, and for how long? I recommend keeping them, searchable, for a fixed retention period. Without them we can still check every term against the contract, but we cannot check how a lesson was learned. Who in legal or compliance sets the period?
2. **Contact data:** do you agree that names and phone numbers stay out of memory, with a pointer only? If the business needs the numbers, they go in a restricted contact system. Who owns deletion requests for those contacts?
3. **Vector database:** do you agree to the week-one plan without it, with the gate in section 7 agreed now? If the boss insists, he should first accept the held-out test as the way to decide.
