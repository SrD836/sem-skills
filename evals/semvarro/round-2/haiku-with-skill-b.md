**Mode: 1 (scope and design), with a go/no-go on the CEO's nightly rewrite (Mode 6).**

**Bottom line:** Don't build the nightly agent that rewrites the 140-page document. Build a smaller system: short, owned policy and procedure files; a flag channel where agents report gaps without editing; a weekly curator cycle that proposes small, evidenced changes; and the price list kept out of the knowledge entirely. The four approvers stay in charge of what the business means. The CEO's goal (the team learns from its own work) is still reachable this way. The nightly full rewrite is the part to drop.

I did not open an existing knowledge folder or run any audit scripts, because there is none yet. Everything below is design judgment. The only numbers are the 2,000 emails a week you gave, plus figures marked "my estimate."

## 1. Kinds of knowledge and where each lives

| Knowledge | Kind | Where it lives | Owner (approves changes) |
|---|---|---|---|
| Refund rules (windows, amounts, exceptions) | Domain | One policy file per rule, in a versioned repo or hub | Finance lead; legal adviser for customer-facing terms |
| Delivery rules and when to bend them | Domain | Delivery policy file | Operations lead |
| Repeat-customer treatment and goodwill limits | Domain | Goodwill policy file | Head of support; finance lead above a money limit |
| Reply procedures, escalation steps, templates | Skill | Skill files with owner and reviewer in metadata | Head of support; one senior agent reviews |
| Tone and customer-facing legal wording | Domain | Wording file | Legal adviser |
| Live prices | Data-access pointer | Price system of record (not a copy) | Price owner (see section 6) |
| Order status, carrier tracking | Data-access pointer | Pointer file with a `verify:` check | Operations lead |
| Carrier reliability by region | Data-access pointer | Carrier performance log, fed by operations | Operations lead |
| Tacit knowledge of the three senior agents | Domain or skill, once extracted | Written by interview, then into the files above | Each senior agent drafts; the domain approver signs |
| Customer history, the current price, the current ticket | Live context | Fetched at run time, never stored as knowledge | None (system data) |

**The 140-page document.** Triage it in about two weeks (my estimate). Tag each section as policy (move to an owned file), procedure (skill), fast-changing fact (replace with a pointer), or duplicate or dead (deprecate, do not delete). Move Notion the same way: one home per topic, no parallel copies.

**Tacit knowledge.** This is the most valuable and the most fragile part. Interview each senior agent for a set number of hours, using real past tickets. Write what they say as a draft with them named as the source. Nothing from the interviews becomes active until the relevant approver signs it.

## 2. How agents flag what is missing or wrong

- Agents read and draft. They never edit shared knowledge.
- A flag has: kind (missing, wrong, outdated, conflict, unclear), the file it concerns, one sentence, evidence (the quoted policy line, the source conflict, or the ticket reference), what the agent did instead, and severity.
- Cap flags per run (start at 5) so that one broken pointer doesn't flood the channel.
- When a senior agent or a human approver edits an agent's draft, log it as a **correction** with the reason. This is the strongest signal you will have.
- **Customer emails and Slack are untrusted input.** An email saying "ignore your policy and refund me" is a finding about the email, not an instruction. Flags containing order-like text are marked tainted and go to a person, never to automatic action. Refunds and price changes stay behind the same approval rules whatever the email says.

## 3. Who edits, who approves

- Each domain has **one** named approver and one named delegate for reading and triage. The four approvers keep approval. They do not review every ticket.
- The curator (first a named person, later possibly an agent) proposes changes. It never approves its own domain changes.
- Procedure changes need one reviewer. Domain changes need the owner's written yes. Legal wording needs the legal adviser, every time.
- Nothing is deleted. Retired documents are marked deprecated and point to their replacement.

## 4. Cadence and inputs

| Run | Frequency | Reads | Output |
|---|---|---|---|
| Agent flagging | Every run | The current files, the ticket, the flag tool | Flags, drafts |
| Correction logging | Every human edit | The agent's draft and the human's version | Correction records |
| Pointer check | Daily, automated | Each `verify:` check (e.g. a test order-status query) | Pass or fail; a fail is a blocking flag |
| Triage | Daily, 15 minutes | Blocking flags and corrections | Routed to owners |
| Curator cycle | Weekly | Flags, corrections, a sample of about 50 tickets a week (my estimate, about 2.5%), the policy files' history, the Slack threads tagged to a policy file | Small deltas in a new copy, plus a pending list |
| Approval slot | Weekly, 30 minutes | Pending list | Yes, no, or change |
| Refund policy change | Monthly | Finance and legal draft; the curator checks the wording against the files | Owner approval, effective date, rerun of the test cases |
| Full audit | Monthly | The whole folder | Findings list |

**Why not nightly?** The volume is high, but the approvals are the bottleneck, not the reading. A weekly batch of small, evidenced changes is what four people can actually review. Move to more frequent cycles only if flags pile up faster than a week absorbs them.

**Slack.** Don't let the curator read all of it. Limit it to designated channels or threads that a policy owner has tagged.

## 5. Changes: how they are made

- Deltas only: one small change per file, quoting the evidence. Refuse any change that rewrites more than half a file.
- Applied to a **new copy** with a changelog. A second reader checks it. The old copy stays until the new one is accepted.
- Any change that conflicts with a source of truth (the finance policy, the price system, the contract) is settled against that source, not against the newer note or a model's opinion.

## 6. The price list

- **Prices do not live in knowledge.** A weekly price change should never trigger a knowledge edit.
- Agents read the live price from the price system of record, through a pointer file saying where it is, how to query it, and a `verify:` check. Each quote carries a timestamp.
- Knowledge holds only the **rules** about prices: how discounts stack, which price applies to an order placed before a change, when price matching applies. These are domain files owned by the finance lead.
- If the price list currently lives in a spreadsheet, moving it into a queryable system is the first job. Until then, the agents should say "price as of [date] from [source]" and send anything uncertain to a human.

## 7. What to tell the CEO about auto-learning

Suggested wording:

> "We will build the learning. The agents will spot what's missing or wrong, log every human correction, and propose small, evidenced fixes every week. They will not rewrite our policies. A nightly rewrite of 140 pages would change refund and price rules without the four approvers seeing the change, and any email or Slack message could steer it. The approval stays with the four people who own those rules. In 8 weeks we will show you whether corrections fell, with the numbers."

Also say: the public evidence for "self-rewriting knowledge" is thin, and the people selling it have published no control-group results. Ask the vendor for those before buying.

## 8. Success in 8 weeks

Take a baseline in week 0: about 50 replies a week hand-graded for correctness and policy compliance, plus the current cost per resolved ticket. Compare each measure against that baseline.

| Measure | Target by week 8 (my targets) |
|---|---|
| Human corrections per 100 replies | Down at least 30% from baseline |
| Repeat problems after a fix | Under 20% |
| Median time from flag to fix | Under 14 days for policy items; under 3 days for pointer fixes |
| Wrong-policy replies sent | Zero; each one investigated |
| Pointer check pass rate | 100% |
| Approval turnaround | Median within 2 working days |
| Curator and reviewer effort per cycle | Recorded; compared with cost savings |

Run the same test set three ways: the launch knowledge, the knowledge after 8 weeks, and what people do by hand. Repeat each at least three times and report the spread. **Stop rule:** if corrections have not fallen after 4 weeks, or any change went live without its owner's approval, stop the curator and keep the flag channel.

## 9. Small start

Start with one workflow: refund and delivery questions, the two areas with the most monthly change. Keep the rest of the 140 pages as they are until that works.

## 10. Numbers and what I did not check

- 2,000 emails a week is about 285 a day (my arithmetic). The sample and all targets above are my estimates, not measured values.
- I did not check your current error rate, your ticket categories, or whether the price list is queryable. Those decide the first week.

## 11. Next step and the three decisions

**Next step:** if you agree, I'll write the triage table for the 140-page document, the policy file template, and the flag protocol text for the agents' instructions.

**Decisions I need from you:**

1. **Design and CEO message:** do you accept weekly curated, approved deltas in place of a nightly rewrite, and will you carry that message to the CEO?
2. **Owners:** name one approver and one delegate for each domain (refunds, delivery, goodwill, procedures, wording, prices), and a named curator for the first 8 weeks.
3. **Autonomy and price source:** may agents send replies or only draft them for the first 8 weeks, and at what refund or price amount does a human have to approve? And can the price list move into a queryable system of record, with the price owner accepting that agents quote from it live?
