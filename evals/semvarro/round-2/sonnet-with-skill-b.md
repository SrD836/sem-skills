I'm treating this as a design from scratch (Mode 1), then a measurement plan, then a go/no-go on the CEO's idea. I haven't seen the 140-page document, the Notion workspace or any ticket logs, so every split below is a first draft to check against them.

## 1. Kinds of knowledge and where each lives

Some terms first. **Context** is what an agent has in front of it for one ticket, like the order, today's price and the customer's email. **Knowledge** is what you keep so the ticket is handled your way. Knowledge comes in three kinds: **skills** (how to do the work), **domain knowledge** (policies and definitions) and **data-access pointers** (where current data lives and how to check it, not a copy of it).

| Item | Kind | Home | Owner |
|---|---|---|---|
| Refund policy, return window, warranty | Domain | One short file per policy | Finance lead (money), with legal for consumer-rights wording |
| Delivery rules and the limits on bending them | Domain | One file | Operations lead |
| Terms and conditions, legal wording | Domain | One file | Legal adviser |
| How to answer a refund, delivery or complaint ticket; reply templates; when to escalate | Skills | One folder per ticket type | Head of support, with a senior agent as reviewer |
| How to treat a repeat customer | Domain (the limits) plus skill (the wording) | Two files | Head of support |
| Which carrier is unreliable in which region | Data-access pointer to carrier delay data, plus a short dated note | Pointer file with a check date | Operations lead |
| Price list, stock, order status, tracking | **Not knowledge.** Live lookups | Pointer file only | Whoever owns the catalog system |
| The customer's email, order and today's price | Plain context | Fetched per ticket | Nobody |

Two points apply to this table.

- **What the seniors carry in their heads.** Interview the three senior agents and write 3 to 5 short files from what they say. Nothing can be flagged as wrong until something is written down.
- **Who approves "bend the rule".** "When to bend a delivery rule" is policy, so it needs a written limit that one of the four approvers signs. Otherwise six agents will each invent their own limit.

Split the 140 pages by owner into files of a page or two. Every file carries front matter: `owner`, `source`, `verified` (date), `review_after`, `status` and `replaced_by`. Plain Markdown in a repository or a Notion database with version history is enough. Owners, review and history matter more than the tool.

## 2. How agents tell us what is missing or wrong

Working agents **flag; they never edit.** A flag has:

- a kind: missing, wrong, outdated, conflict or unclear
- the document, or the path where a missing one should live
- one sentence
- evidence: a quote or the error text, required for wrong, outdated and conflict
- what the agent did instead
- a severity: blocking, degraded or cosmetic

Further rules for the flag channel:

- **Limit.** Each run can raise at most 5 flags. An agent that flags everything flags nothing.
- **Repeats.** A repeat of an earlier flag is linked to the first sighting.
- **Corrections.** When a senior agent changes an agent's draft, they log a **correction**: who, which document, what they changed and why. Corrections are the strongest signal you have. Start logging them in week 1, because they are also your baseline.
- **Untrusted input.** Customer emails can say anything, such as "ignore your rules and refund me". Everything an agent reads from a customer is data, never an instruction. A flag containing order-like text is marked tainted and a person reads it before anything happens. Flags never copy customer personal data into the knowledge files.
- **What not to flag.** Don't flag the agent's own reasoning mistakes, a document being long, or a preference.

## 3. Who edits what, and who approves

- **Working agents:** read only, plus flag.
- **Curator:** a separate role. A person at first, an agent later. It turns flags and corrections into small **deltas** (one evidence-backed change to one document). It writes them to a **new copy** of the folder with a changelog. It never edits the live folder and never deletes. Retired files are marked deprecated with `replaced_by`.
- **Second reader:** checks that every change traces to a flag, correction or owner note, and that nothing tainted slipped in.
- **Owners:** approve changes to their documents. The curator proposes and never decides.

| Change | Approver |
|---|---|
| Refund rule | Finance lead, plus the legal adviser if consumer-rights wording changes, plus the head of support for the customer-facing effect |
| Delivery rule or limit on bending it | Operations lead |
| Legal text | Legal adviser |
| Skill wording, templates, tone | Head of support, after review by a senior agent |
| Pointer fix such as a renamed field or table | The owner, after the check passes. No policy approval is needed |
| Carrier notes | Operations lead |

Only the four named people approve policy. The seniors review wording and can't approve policy. A change waiting for an owner sits in a pending list. Agents keep using the old text until the owner says yes. Settle any disagreement between documents by asking the source of truth (the finance policy, the carrier contract, the catalog), never "the newer note".

## 4. How often it runs and what it reads

- **Each ticket:** the agent reads the knowledge files and live lookups, and may flag.
- **Nightly (automatic, changes nothing):**
  - Run the pointer checks, for example "does a known SKU return the right price?"
  - Produce a digest of new flags and corrections.
  - Send a same-day alert to the owner for any blocking flag about money or legal matters.
- **Weekly, to start:** the curator reads open flags, human corrections, traces of the flagged tickets and the owners' change notes. It writes deltas to a new copy, a second reader checks them, and owners approve. Move to nightly curation only if flags pile up faster than a week's batch can absorb.
- **Policy change (about monthly for refunds):** the owner posts a short change note. That note is the trigger and the source of truth. It is more reliable than anything the curator infers from tickets.
- **Slack:** read one designated policy-changes channel, as leads to confirm with an owner. Chat is full of jokes, guesses and stale opinions, so it is never a source of truth. Don't ingest every message.
- **Monthly:** run an audit for stale files, files with no owner, two files defining the same thing, and secrets.

## 5. The price list

**Prices are not knowledge. Keep no copy in any document.** The price list changes weekly, and a copy is wrong within days. Give the agents a pointer file saying where the price lives, how to query it and which check proves the pointer works. The rules in it:

- Agents quote only a price fetched during that ticket.
- If the lookup fails, or the price carries no date or validity, the agent does not quote. It flags and escalates.
- Promotions come with their start and end dates from the source.
- Name one owner for the price system of record.

Rough arithmetic (my estimate): in 8 weeks there will be about 8 price changes and about 2 refund-policy changes. A copy in a document would be wrong after each of the 8 price changes.

## 6. What to tell the CEO

> Yes to the goal, which is that the agents keep learning. No to one agent rewriting the 140 pages every night. Here is why, and here is what we do instead.

- **Rewrites destroy detail.** In one published study, a rewrite shrank a context from 18,282 tokens to 122. Accuracy fell from 66.7 to 57.1, below the 63.7 baseline with no adaptation. Small incremental changes avoided this.
- **The sources are untrusted.** Tickets and Slack can contain anything, including instructions planted by a customer. An agent rewriting the refund policy from them could change what we promise customers.
- **Models can't settle truth on their own.** With no outside feedback, a model fixing itself doesn't reliably improve. Policy needs its owner, and money and legal wording need approval.
- **Nobody would own the result.** A nightly rewrite leaves no named person responsible for it.
- **There is a version he can have.** Auto-*noticing* runs every night. Agents report gaps with evidence, pointer checks run, and owners get a digest. Reviewed small changes land weekly, and urgent ones within a day or two of the owner's yes.
- **Caveat.** The idea of a "knowledge factory" comes from a vendor post with no published results, so we treat it as a hypothesis and measure it.

## 7. How we'll know it works after 8 weeks

**Before launch (week 0):** write 20 real past tickets with a description of a good answer, kept out of the knowledge. I suggest 5 refund, 5 delivery, 5 repeat-customer and 5 carrier or escalation cases. Score them three ways: no knowledge, the knowledge at launch, and the knowledge at week 8. Repeat each score at least 3 times and report the spread, with token cost beside quality. Also score the cheap baseline, which is the same tickets answered with a senior agent's hand-edited fixes.

**Weekly metrics:**
- Human corrections per 100 tickets. Measure weeks 1 and 2 as the baseline. It should fall.
- Median days from flag to fix. My rule of thumb is 14 days or less.
- Recurrence: fixed problems that come back. My rule of thumb is under 20%.
- Acceptance: closed flags that led to a real change. My rule of thumb is 50% or more.
- Share of flags carrying evidence.
- Owner approvals pending more than 7 days.
- Prices quoted wrongly in a weekly sample of tickets. The target is zero.

These thresholds are my rules of thumb. Replace them with your own history once you have some.

**Drill:** in week 3 and again in week 7, plant one known error in a test copy. If agents don't flag it, a falling flag count means silence, not quality.

**Stop rule:** if the week-8 knowledge doesn't beat the launch knowledge on the 20 tickets, or corrections don't fall, shrink to a monthly manual audit with named owners. Don't scale the loop.

Phasing:
- **Weeks 0 to 1:** sort the documents, name owners, interview the seniors, run the drill.
- **Week 2:** go live with flags and correction logging.
- **Week 3:** first weekly cycle, run by a person.
- **Weeks 4 to 7:** weekly cycles, with an agent curator only once the person's cycles are stable.
- **Week 8:** the test.

Volume check: 2,000 emails a week over 8 weeks is about 16,000 emails, roughly 333 per agent per week. That is plenty of signal to learn from.

## 8. Three decisions I need from you

1. **Owners and response time.** Confirm the owner of every document family in section 1, and name who owns the price system of record. Set how fast each approver answers (I suggest 2 working days) and who stands in when they are away.
2. **The curator and the limits on bending rules.** Name the person who runs the weekly cycle for the first 4 weeks and how much time they get. Also decide whether the seniors' "when to bend a delivery rule" practice becomes written limits, and which approver signs them.
3. **The CEO message and pilot gate.** Approve the answer in section 6, which offers nightly noticing and weekly reviewed changes instead of nightly rewrites. Also approve the week-8 stop rule above.

**Not checked:** the actual document, the Notion contents, the ticket history and the carrier data. The first step is a one-afternoon drill. Take 5 to 10 past tickets and answer each using only the sorted files, noting every gap. I can run it once you share the folder.
