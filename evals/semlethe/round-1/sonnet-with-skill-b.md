**Mode:** Design (Mode 1), plus a go/no-go on the vector database (Mode 5).

**Terms.** *Memory* is text the agents write and read between sessions. *Transcripts* are the searchable log of what happened. *Notes* are what an agent chooses to write down. A *dream pass* is a tidy-up between sessions: a model rereads the transcripts and notes and corrects the notes. *Ground truth* is a source outside the agent's opinion, such as a contract line or a transcript line.

## What I would change in the plan

1. **Replace the shared table with one page per contract.** Each agent writes only its own 15 pages. In a published test, four agents sharing one table kept 41 of 57 graded facts. One page per item with word-for-word terms kept 57 of 57. A merge script, not an agent, builds `contract-terms.md` from the pages. The fifth agent reads that table and the pages, and writes nothing into them.
2. **Quote exact terms; don't paraphrase them.** Prices, notice periods, termination and liability clauses, and renewal dates go in verbatim, with a section reference. Own-words summaries may sit beside them but never replace them. Lawyers will rely on this brief.
3. **Keep the transcripts.** Without them, nothing can be checked and the cleanup can't fix anything. Keep them with a retention limit (decision 1).
4. **Quarantine emails and web pages.** Contracts, emails and web pages are all data, not orders. Anything from an email or web page goes into `inbox/` with its source labelled. It is never loaded at session start and never reaches the lawyers' brief until a reviewer has checked it.
5. **Treat contact details as personal data.** They go in a separate `contacts/` area, not in contract pages or the brief. Keep the minimum, give each entry an expiry date, and have a delete path (decision 2).
6. **No vector database in week one.** See the section on it below.

## Layers and who writes what

| Layer | Content | Writer | Budget |
|---|---|---|---|
| Transcripts | Full session logs | System | Retention per decision 1 |
| `contracts/C-xx.md` (60 pages) | Verbatim key terms with section refs, open questions, last-checked date | Owner agent only | One page each |
| `suppliers/<name>.md` | Facts confirmed from emails or web, each with its source | Agent that owns the supplier's contracts | One page per supplier |
| `inbox/` | Raw email and web extracts, labelled untrusted | Any agent, own file per agent | Cleared in each cleanup |
| `contacts/` | Name, role, business channel only | Owner agent | Expiry per entry |
| `log/agent-N.md` | Append-only coordination notes ("C-12 conflicts with C-31") | One file per agent | Short |
| Generated `contract-terms.md` and `index.md` | Table and pointers | Merge script | Smaller than its sources |
| Always-loaded `MEMORY.md`, one per agent | Goal, current week, pointers, memory-use rules, open questions | The agent; reviewed | **60 lines / 6 KB** (my choice) |

For comparison, Claude Code loads at most 200 lines or 25 KB. Contract terms never go in the always-loaded layer, only pointers to them.

**Note format** (front matter on every page):
```
type: fact | rule | plan | pointer
source: contracts/C-12.pdf §14.2   (or: email, untrusted)
evidence: "exact quote"
verified: 2026-12-04
review_after: 2027-01-15
authors: agent-2
```

**Salience paragraph to paste into each agent.** "Memory is for what a later session would have to work out again and can't cheaply re-read: conflicts between contracts, clauses that need a lawyer's attention, confirmed supplier facts. Before saving, name the question the note answers. Quote exact terms. State how you know each fact."

## What stays out

- Anything readable again for free: contract text itself, file lists, status, the clock.
- Paraphrased clause terms standing in for the clause.
- Unverified claims from emails or web pages in any trusted layer.
- Phone numbers and other contact detail beyond what decision 2 allows.
- Credentials or secrets, ever.
- Per-event logs ("read C-07 today"). The transcripts already hold them.

## Cleaning over 8 weeks

- **Schedule.** Run a small cleanup pass after weeks 1, 3, 5 and 7, and a final one in week 8. Also run one whenever an always-loaded file passes 80% of its budget.
- **First pass.** Start with what changes fastest: email-derived facts and contacts. Run it on a small batch and widen once the output is good.
- **Method.** The pass writes to a new store, with a change log. Every correction cites a transcript line or contract line. A conflict is settled by the source text, not by recency or plausibility. If nothing settles it, the note is marked unverified.
- **Review.** An independent reviewer checks that no verified fact was lost, nothing unverifiable was added, and the always-loaded layer didn't grow. You attach the new store and keep the old one until the next pass is reviewed.
- **Expiry.** Contacts expire at the end of week 8 or when the engagement ends, whichever comes first. Email facts get a 30-day re-check.
- **Cost cap.** Set it before the first pass (my suggestion: a small fraction of one week's agent spend).

## The vector database

**Conditional no-go for week one.** Reasons:

- The territory is small: 60 documents.
- Most lawyer questions are probably "what does contract X say?", which a per-contract page plus grep answers.
- Cross-contract questions ("which suppliers auto-renew?") are better served by fixed fields in the generated table than by embeddings.

A vector index helps if the failure is "can't find the right note". I'd start with an index and grep, measure, and add it only if it fails the gate below. It also adds a second copy of personal data to secure and delete.

## How we'll know it works

1. **Question set.** Before building, the lawyers write 40 graded questions with answers taken from the contracts, and keep them out of the agents' reach. Include a share that needs several contracts.
2. **Four arms.** Stateless (re-read contracts), transcript search only, notes plus grep, and later notes plus vector. The gain is the notes score minus the stateless score.
3. **Metrics.**
   - Verbatim accuracy of quoted terms, checked mechanically against the contract text.
   - Facts lost between page and brief.
   - Share of notes whose quote isn't in a transcript or contract.
   - Tokens per task.
   - Memory size.
4. **Repeats.** Run each arm at least 3 times and report the spread.
5. **Timing.** Run the first measurement at the end of week 3, so you have an answer before most of the budget is spent.
6. **Drop rule.** If stateless re-reading matches the notes on accuracy at similar cost, drop the notes layer. Published work shows memory systems can lose to simply keeping the history in context.

**What I did not check.**
- I haven't seen the contracts' size, which model the agents use, or what data-protection rules apply to supplier contacts. The last is a question for your compliance contact, not me.
- The published memory results are single runs on in-house tasks. They are design guidance, not proof for your case.

## Three decisions I need from you

1. **Transcripts.** Do we keep them, and for how long? I recommend yes, until the end of week 8 plus a fixed audit period, with access limited, because they contain contact data.
2. **Contacts.** What exactly may be stored: name, role and business email only, or phone numbers too? Who may read them, and what is the deletion date? Please check this with compliance.
3. **Vector database.** Will your boss accept this gate? If notes plus grep miss the lawyers' question set at the week-3 check, we pilot a vector index with a spending cap. Otherwise we don't build it. Please also name who writes and holds the question set, and who reviews cleanup output.

Once you've decided, I can draft the page templates, the merge script and the agent instructions.
