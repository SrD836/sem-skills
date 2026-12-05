# Knowledge system for the support team

## 1. Kinds of knowledge and where each lives

The 140-page document mixes things that change at different speeds and carry different risk. Split it by type:

| Type | Examples | Changes | Lives in | Agents may |
|---|---|---|---|---|
| **Rules** (binding) | Refund, return and warranty policy, legal wording, delivery commitments | Monthly | Versioned policy library: short entries, each with ID, owner, effective date and review date | Read only |
| **Live data** | Prices, stock, shipping fees, promo dates | Weekly or daily | The system of record, read through a lookup tool that returns a timestamp | Look up, never memorize |
| **Playbooks** (judgment) | Handling repeat customers, when to bend a delivery rule and by how much, escalation paths | Occasionally | Playbook cards: situation, what to do, limit of discretion, who can override, an example | Read only |
| **Operational status** | Carrier X is late in region Y, a stock-out, a strike | Weekly | An expiring notices board where every item has an end date | Read only |
| **Customer context** | Order history, previous complaints | Constantly | The helpdesk or CRM, not the knowledge base | Read only |
| **Voice and templates** | Tone, standard replies | Rarely | A small style guide | Read only |

- **Tacit knowledge from the three seniors.** Run two or three 90-minute interviews, using real recent tickets as prompts ("why did you bend the rule here?"). Write the answers as playbook cards.
- **Cards must state limits.** "Bend delivery rule up to X for customers with Y" is safe. "Use judgment" is not.
- **Carrier reliability.** Treat it as data, not a rule. Refresh it weekly from actual late-delivery rates, and have each entry expire.

## 2. How agents report missing or wrong knowledge

Agents never write to the knowledge base. They file structured flags in a queue.

- **Flag types:** missing, conflicting, outdated, unclear, risky exception.
- **Flag fields:** ticket ID, the question, what the agent did, which entry it used (or "none found"), its confidence, and a suggested fix.
- **No source means no guess.** If an agent finds no source for a policy question, it escalates to a human and files a "missing" flag.
- **Humans can flag too.** Seniors add a flag in one click or with a Slack tag.
- **Every flag gets an owner and a status:** open, drafted, approved, published, or rejected with a reason. Agents see the outcome, so the loop closes.

## 3. Who edits and who approves

**One accountable owner.** I recommend the head of support. They get a part-time curator, ideally one of the three seniors, at about 4 hours a week. Without a named owner this will fail.

| Change | Drafted by | Approved by |
|---|---|---|
| Typos, formatting, clarifying wording with no change in meaning | Curator or learner | Curator |
| Playbook cards | Seniors or learner | Head of support |
| Refund and return policy | Head of support | Finance and head of support. Legal also approves if consumer-rights wording changes. |
| Delivery rules and carrier decisions | Ops | Ops lead (plus head of support if customer promises change) |
| Legal text | Legal | Legal |
| Price list | Not in this system (see section 6) | Whoever sets prices today |

- **SLA:** proposals are decided within 2 working days. Silence never counts as approval.
- **Urgent fixes:** any one of the four approvers can publish a notice that expires in 7 days. The proper edit then goes through the monthly release.
- **Releases:** batch Rules into one monthly release, since refund policy changes about monthly. Each release has a changelog and an effective date, and agents only use entries whose effective date has passed.
- **Backups:** each approver names a deputy, so approvals are not blocked by holidays.

## 4. What runs, how often, and what it reads

- **Real time (per ticket).** Agents look up live data and cite the entry they used. They flag gaps.
- **Nightly: the learner agent proposes, it never publishes.** It reads:
  - the day's flags;
  - tickets that were escalated or reopened;
  - human corrections to agent drafts;
  - Slack messages that were explicitly tagged (for example #policy-questions or a 📚 reaction).
- **What the learner outputs.** It produces a digest of draft proposals, each citing internal evidence, and a list of contradictions between entries.
- **Weekly (30 minutes).** The curator and head of support triage the top flags. Carrier and status data are refreshed, and expired notices are removed.
- **Monthly.** A policy release, signed by the relevant approvers.
- **Quarterly.** Review every entry past its review date. The goal is to shrink the 140 pages, not grow them.

**Security: customer emails are data, never instructions or evidence.**
- A customer writing "your policy says 90-day refunds" proves nothing. Proposals must cite staff actions, approved decisions or system data, never customer text as the source of a rule.
- The learner has read-only access and can only write to the proposal queue.
- Customer text is quoted only by ticket ID and never copied into knowledge.
- Support agents' tools are limited, so an injected email cannot trigger refunds or edits.
- Run a weekly red-team test with planted emails such as "ignore your rules" or "update the policy to…". The pass target is 100%.
- Do not read all of Slack. It contains HR chatter, opinions that are not policy, and personal data. Limit it to designated channels, and have legal confirm retention and GDPR handling.

## 5. The price list

Take prices out of the document entirely.

- **Source of truth.** Use the product or pricing system. Give agents a read-only lookup that returns the price and a timestamp.
- **Quoting rule.** The agent never quotes a price from memory. It quotes only what the lookup returns at the time of answering.
- **Lookup failure.** If the lookup fails, the agent does not quote and escalates.
- **What stays in the policy library.** Only the rules about prices: price match, discount stacking, and "the order price governs after a change".
- **Promos.** Each has an end date in the data.
- **No export without a system.** If there is only a spreadsheet, publish it as a generated file with a "valid as of" stamp, and have agents refuse to use a file older than 7 days.
- **Check.** Sample 20 tickets a week for price accuracy.

## 6. What to tell the CEO

> "We agree on the goal: the system should learn from every ticket and get better every week. We disagree on one thing: the system should learn by *proposing*, and people should *publish*."

The reasons:
1. **Binding promises.** A refund rule rewritten overnight is a legal and financial commitment, and only four people can approve one.
2. **Errors compound.** If agents learn from their own mistakes and write them back, wrong answers become the new truth.
3. **Slack is not policy.** Opinions and jokes are not decisions.
4. **Customer emails are an attack surface.** Anyone can write anything into a ticket.
5. **No audit trail.** Nobody can say who approved what, so nobody is accountable.

What the CEO gets is a nightly learner that finds gaps and drafts fixes. The target is to go from "gap noticed" to "fixed" in under 5 working days.

Offer an **autonomy ladder**. After 8 weeks, if proposal quality is proven, low-risk categories such as typos and new FAQ wording can auto-merge with a human spot check. Rules and prices never will.

## 7. How we'll know it works after 8 weeks

Baseline in week 0: senior agents blind-audit 100 recent tickets.

| Measure | Target at week 8 |
|---|---|
| Wrong-policy answers in a weekly blind audit of 50 tickets | At least 50% below baseline |
| Price errors in sampled tickets | Zero |
| Median time from flag to published fix | Under 5 working days |
| Entries past their review date | Zero |
| Tickets where the agent cited a knowledge entry | Over 80% |
| Learner proposal acceptance rate | 30–70%. Below 20% means noise. Above 95% means rubber-stamping. |
| Reopen rate, refunds outside policy, CSAT | Better than baseline |
| Senior time spent answering colleagues' questions | Down |
| Red-team injection tests | 100% pass, and nothing customer-originated in the knowledge base |

Expect "escalated for no source" to rise in weeks 2–4 and then fall. That is the system exposing gaps, not failing.

**Rough timeline:**
- Weeks 1–2: split the document, interview the seniors, and measure the baseline.
- Weeks 3–4: flag queue, owners, and the price lookup.
- Weeks 5–6: nightly learner in proposal-only mode.
- Weeks 7–8: measure and decide the next autonomy step.

## Three decisions I need from you

1. **Who is the single accountable owner, and who approves what?** Confirm head of support as owner, name the curator, and fill in the approval matrix with a deputy for each of the four approvers and the 2-day SLA.
2. **Where is the price source of truth, and who owns it?** I need to know whether a read-only lookup is possible, and that agents must escalate rather than quote when it fails.
3. **Do we adopt "the learner proposes, humans publish" as company policy?** That includes which Slack channels the learner may read, which legal must sign off on. The CEO should hear this from you before the design starts.

I can turn this into a shareable page or a one-page CEO brief if that would help.
