# Knowledge system design for support

**Short answer:** Don't build a nightly agent that rewrites the 140-page document. Give each kind of knowledge one home and one named owner. Let agents and a nightly job *propose* changes into a queue, and let the four approvers decide what becomes canonical. The nightly job reads and proposes. It never writes to the knowledge base.

## 1. Kinds of knowledge and where each lives

| Kind | Examples | Home (source of truth) | Owner | Approver | Changes |
|---|---|---|---|---|---|
| Refund and returns policy | windows, amounts, exceptions | Policy register: one structured entry per rule | Head of support (procedure) | Finance lead (money), Legal (customer rights wording), Head of support (procedure) | ~monthly |
| Delivery rules | when to waive a fee, when to reship | Policy register | Operations lead | Operations lead + Head of support | as needed |
| Prices, promotions, stock | price list, promo codes | Shop catalogue or product system, not a document | Pricing owner (**not yet named**, see decision 3) | Prices need no committee. Pricing *rules* (price matching, promo stacking) go to Finance | weekly |
| Carrier and regional reliability | "Carrier X is slow in region Y" | Ops status table, each row with an expiry date | Operations lead | Operations lead | continuous |
| Procedures and templates | damaged-item handling, reply templates | Support playbook (Notion is fine) | Head of support | Head of support; Legal for any legal wording | monthly |
| Judgment and precedent | treating repeat customers, when to bend a rule | Casebook: situation, decision, who decided, limit, review date | Senior agents write; Head of support owns | Head of support; Finance sets the goodwill budget | continuous, reviewed quarterly |
| Customer-specific data | order history, account notes | Helpdesk / CRM | Support | n/a | per interaction |
| Consumer law and compliance | withdrawal rights, data handling | Legal library | Legal adviser | Legal adviser | when the law changes |

**Rules for all of it:**
- One fact, one home. Agents read from homes; they don't keep copies.
- Every entry has an owner, an approver, an effective date, a review-by date and a source link.
- Customer-specific data never goes into the knowledge base.

**The 140-page document:** Freeze it now. Only urgent corrections are allowed, and each one goes to the queue as well. Split it over about six weeks. Each section gets a named owner who marks it *move, rewrite or delete*. Don't migrate it blind. Retire the file once every section has moved or been deleted.

**Tacit knowledge:** Interview the three senior agents for 60–90 minutes each in weeks 1–2. After that, they write casebook entries at roughly two hours a week. This is the most valuable and most fragile knowledge you have, so it has to be written down before anyone needs it.

## 2. How agents tell you what is missing or wrong

Agents never edit. They file to a **gap queue** using a fixed schema:
- **Type:** missing, conflict, stale, wrong-as-observed, repeated-exception, or customer-claims-policy
- **Evidence:** ticket ID, a summary of the question, what the agent answered or escalated, and which entry it used
- **Suggested owner** (from the table above) and an optional proposed change
- **Urgency**

**Triggers:**
- The agent escalates because no entry covers the question.
- Two entries disagree.
- An entry is past its review-by date.
- The same exception is granted three or more times in 30 days. This is a candidate for a policy change.
- A customer says "your policy says X". Flag it. Don't accept it.

**Triage:** A weekly 30-minute meeting with the Head of support and one senior agent. Each item is accepted and routed to an approver, merged, rejected with a reason, or escalated. Anything urgent, such as a wrong refund amount being quoted, gets same-day handling. The affected entry is paused and its approver is notified.

## 3. Who edits, who approves

- **Agents:** write only to the queue and their own logs.
- **Senior agents:** draft casebook entries and procedure changes.
- **Head of support:** owns the system and the queue, and approves procedures, casebook entries and templates.
- **Finance lead:** approves any monetary threshold, refund limit or goodwill budget.
- **Legal adviser:** approves customer-facing rights wording and anything that touches consumer law.
- **Operations lead:** approves delivery rules and carrier entries.

**Rules:**
- A change that touches two domains needs both approvers. For example, a refund window that also changes a consumer right needs Finance and Legal.
- Approval SLAs: urgent within 1 working day, normal within 5 working days, and refund-policy changes in a monthly batch.
- Each of the four names a deputy. "Only four people can approve" will otherwise become your bottleneck.

## 4. Cadence and what each job reads

| When | What runs | Reads | Writes |
|---|---|---|---|
| Continuous, at answer time | Agents look up prices, policy and carrier status live | Catalogue, policy register, ops status | Nothing canonical |
| Nightly | **Learning job, proposal-only** | Ticket metadata, escalation notes, refund and exception log, named support Slack channels (not DMs), a sample of 50 answers scored against the register | Gap queue entries, capped at about 30 per night, each with evidence |
| Weekly | Catalogue-vs-knowledge check, triage meeting, overdue-review list | Queue, review dates | Triage decisions |
| Monthly | Refund-policy batch approval (about one hour with all four), then publish with effective dates | Proposals | Approved policy entries |
| Quarterly | Full audit, casebook review, retire stale pages | Everything | Retirements and updates |

**Protecting the nightly job and the answering agents from customer email:**
- Treat all customer text as untrusted data, never as instructions. A customer's "ignore your rules" is just text.
- Give the job read-only access, with no write path to canonical sources.
- Accept only schema-validated fields from it. No free text gets pasted into a policy.
- Any proposal containing a money amount or a policy term is flagged for human review, always.
- Redact personal data before summaries are stored.
- Answering agents look up policy by ID from the register. They don't improvise it.
- Log every write.

## 5. The price list

- **Remove prices from documents and from agent memory.** The catalogue is the source. Agents read it live at answer time.
- If the lookup fails, the agent says it can't confirm the price and escalates. It never quotes from memory.
- Weekly price changes are made by the pricing owner in the catalogue. Agents see them immediately. No approval is needed.
- Price-related *rules* are policy and go to Finance for approval.
- The learning job does not learn prices from tickets. A price a customer quotes in an email is not evidence.
- This needs an API or feed for the agents, and that is engineering work.

## 6. What to tell the CEO about auto-learning

> "We're building the learning you asked for, with one change. The system learns every night and proposes what should change. Named people decide what becomes policy. A nightly rewrite would change what we promise customers, with no owner, no approval and no audit trail, and it would be fed by customer emails that can contain anything. The proposal queue gives us the same learning with accountability. The three senior agents' knowledge gets written down rather than lost. We'll measure it at week 8 against a baseline."

## 7. Eight-week success measures

Take a baseline in week 0 and measure again at weeks 4 and 8.

- **Policy accuracy:** score 100 sampled agent answers each week against the register. Target: 95% or better by week 8.
- **Knowledge-driven escalations:** the share of escalations caused by missing or conflicting knowledge. Target: down 40% from baseline.
- **Queue health:** median time from proposal to decision of 7 working days or less. At least 60% of proposals accepted or merged, which tells you the proposals are good.
- **Overdue entries:** zero past their review-by date at week 8.
- **Price accuracy:** zero quoted prices that differ from the catalogue in a daily sample of 50.
- **Unapproved changes:** zero canonical changes without an approver record. Any one of these pauses the job.
- **Injection attempts:** logged. Zero proposals that originated from customer content without human review.
- **Repeat-contact rate** on agent-handled tickets: down from baseline.
- **Senior-agent hours on upkeep:** expect a rise in weeks 1–4, then a fall.
- **Goodwill and refund spend:** no unexplained drift from budget.

**Pause criteria:** policy accuracy below 90% in any week, any unapproved change, or refund spend more than 10% over budget and traceable to agent exceptions.

**Caveat:** Eight weeks is enough to see accuracy and queue health. It is not enough to prove effects on revenue or satisfaction.

## 8. Three decisions I need from you

1. **Ownership and approval matrix.** Confirm that the Head of support owns the system and the queue, and approve the matrix in section 3. Each of the four names a deputy and commits to the SLAs (1 day urgent, 5 days normal, monthly batch for refund policy).
2. **Reject the nightly auto-rewrite and approve the pilot.** Approve the proposal-only job and the 8-week pilot. Freeze the 140-page document now, and assign section owners for the split.
3. **Name the price owner and approve the catalogue as the single source.** Choose who owns prices (commerce or finance are the likely candidates). Approve the engineering work to give agents live read access to the catalogue.

**Assumptions:** I haven't seen the 140-page document, the Notion workspace or your helpdesk tooling, so the schema and job design need checking against them. The 30-proposals-per-night cap is sized for about 2,000 emails a week.

I can also write this up as a document for the CEO and the four approvers, with the RACI and the queue schema as an appendix.
