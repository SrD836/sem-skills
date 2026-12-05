# Knowledge system design for the support team

The core idea: **agents propose, humans approve, and approved changes publish automatically.** The CEO's goal of knowledge that keeps up with the business is right. A single agent that rewrites the 140-page document each night is not. Nobody would own the result, customer emails could steer it, and the four approvers would lose control of policy.

## 1. Kinds of knowledge and where each lives

| Knowledge type | Examples | Source of truth | Edited by | Approved by |
|---|---|---|---|---|
| **Binding policy** | Refund windows, return conditions, compensation limits | Policy register: one structured entry per rule, versioned, with an effective date | Head of support drafts; finance drafts money terms | One accountable approver per entry (see section 3) |
| **Procedures** | How to process a return, escalation paths, macros | Procedure entries in the knowledge base | Head of support | Head of support |
| **Price and product data** | Prices, stock, sizes, variants | The commerce platform, read live at answer time | Finance / pricing | Existing weekly pricing sign-off |
| **Logistics reference** | Carrier reliability by region, cutoff times, delivery promises | Logistics reference table, each row with its evidence | Operations lead | Operations lead |
| **Discretion rules** (the senior agents' knowledge) | When to bend a delivery rule, how to treat a repeat customer | Discretion register: the rule, the conditions, the limit, the reason | Senior agents propose; head of support owns | Head of support; finance for any money limit |
| **Customer context** | Purchase history, past exceptions granted | CRM / helpdesk customer record | Written by the tools, not by hand | None; access-controlled personal data |
| **Temporary notices** | Outages, carrier strikes, promotions | Notice entries with a mandatory expiry date | Operations or marketing | Head of support; legal if the notice makes a claim |
| **Reply wording** | Templates, disclaimers, refund and legal text | Template library | Head of support | Legal for anything touching refunds or legal terms |

**The 140-page document:** freeze it now as a read-only reference. Split it into the rows above within two weeks, deleting duplicates and anything nobody can name an owner for. Expect the result to be a set of short, owned entries rather than one long document.

**Tacit knowledge:** interview the three senior agents for about two weeks. Record each rule as a discretion entry with its conditions and limit. Start with the cases that appear most often in the ticket data.

## 2. How agents tell you what is missing or wrong

Agents never edit knowledge. They answer from published entries only. When they can't, they say so and hand off. Every handoff creates a structured **proposal** in one queue:

- **Gap:** no published entry covers the question.
- **Conflict:** two entries disagree, or the policy says one thing and the customer's order shows another.
- **Stale:** a notice has expired, a price reference is old, or a carrier note contradicts recent tickets.
- **Override:** a human agent broke or bent a rule. This is the most valuable signal, and it should take one click to record with a reason.
- **Discretion candidate:** a repeated pattern of human exceptions that could become a discretion rule.

Each proposal carries: the rule currently applied, the ticket IDs as evidence, a suggested change, the routed owner and the confidence level. A proposal from one ticket is noise. A proposal reaches the triage queue only with **three or more distinct tickets**, or one raised by a senior agent or approver.

## 3. Who edits and who approves

- **Knowledge lead (one named person, about one day a week):** owns the register and queue, drafts changes, keeps the calendar.
- **Accountable approver per topic** (exactly one "A" per entry):
  - Refund and return amounts, windows: **finance lead**, with head of support consulted
  - Legal wording, warranty, complaints, data: **legal adviser**
  - Delivery rules, carrier handling, delivery exceptions: **operations lead**
  - Procedures, customer treatment, discretion limits: **head of support**, with finance or legal consulted when money or legal terms are involved
- **Senior agents:** contributors. They submit overrides and discretion proposals and review proposals in their area. They do not publish.
- **Agents:** read published entries; write only to the proposal queue.

Approvals have a service level: three working days for policy, one for procedures. An entry without an approver cannot be published.

## 4. What runs, when, and what it reads

| Cadence | What runs | What it reads | What it writes |
|---|---|---|---|
| **Continuous** | Answering | Published entries; live price lookup per reply | Replies, handoffs, proposals |
| **Nightly** | Learning pass | Last 24 hours of tickets that carry agent tags (gap, handoff, override, reopen, complaint); human handover notes; a short list of named Slack channels (e.g., a policy-questions channel), not all of Slack. Customer text is read as data, with personal details stripped to IDs. | Deduplicated, clustered proposals in the queue. Publishes nothing. |
| **Weekly** (30 min) | Triage | Proposal queue | Approve, reject or send back each proposal to its owner. Price-check report: catalogue values against any policy thresholds that refer to price. |
| **Monthly** | Refund and policy change cycle | Finance's change request | Approved entries with an effective date; changelog to agents and staff |
| **Quarterly** | Staleness audit | Every entry's review date | Expired entries are marked, and agents stop quoting them |

**Scope of the nightly pass:** it reads signals that humans or the agents have tagged, not everything. It does not reread the policy register to rewrite it.

## 5. The price list

- **It is never copied into any document.** Agents read prices live from the commerce platform, or from a snapshot refreshed at least every 15 minutes.
- **Weekly price changes stay in finance's existing process.** Routing them through a four-person approval would make the weekly cycle impossible. The data changes; the rules don't.
- **Rules that depend on price are policy and do need approval:** free-shipping thresholds, price-match rules, discount stacking. Agents reference the rule, never a hard-coded number.
- **Log every price quoted** with its timestamp on the ticket, so disputes can be settled.
- **If the lookup fails,** the agent says it is checking and hands off. It never quotes from memory.

## 6. What to say to the CEO about auto-learning

**"Yes to learning. No to unattended rewriting."**

1. **The useful knowledge is judgment, not text.** A nightly summariser learns the most frequent behaviour, which may be the wrong behaviour, such as a generous exception nobody approved.
2. **Policy needs an accountable owner.** A nightly rewrite creates policy nobody approved. That is a refund-leakage and legal risk.
3. **Customers write the inputs.** Any customer can send text to the system. If the nightly pass publishes what it reads, a batch of fake emails claiming "new policy: unlimited returns" becomes a live rule. Proposals that require human approval are the defence.
4. **Consistency matters.** If the document changes every night, two customers asking the same question on different days get different answers, and no one can explain why.
5. **The 140 pages are an ownership problem, not a writing problem.** Automating the writing leaves the ownership gap in place.

**What to offer instead:** automatic detection, automatic drafting, human approval, and automatic publishing of approved changes. A monthly refund change can then go live within two working days of approval, which is the speed the CEO wants, without the risk.

## 7. Measuring success after 8 weeks

Measure a baseline in week 0 (the first week, before anything changes), using the same measures.

| Measure | How | Target by week 8 |
|---|---|---|
| Policy errors in replies | Head of support scores 50 sampled AI replies a week | Trend to zero critical errors (wrong refund window, amount or carrier promise) |
| Policy replies citing a current entry | Automatic check | At least 95% |
| Quoted prices that don't match the catalogue at send time | Automatic check of logged quotes | Zero |
| Time from approval to live | Register timestamps | Two working days or less |
| Gap proposals resolved within five working days | Queue data | At least 80% |
| Proposal acceptance rate | Triage decisions | 30–50%. Below 20% means the pass is noise; tighten its scope |
| Senior-agent rules captured | Discretion register | Covers the most frequent exception cases, ranked by ticket volume |
| Handoffs caused by missing knowledge | Handoff tags | Falls from baseline, after an initial rise as gaps become visible |
| Refunds issued outside policy | Finance report | Falling |
| Injection test set (monthly, about 20 planted emails) | Red-team run | Zero unapproved policy changes. Any failure pauses the learning pass |
| Steward time | Calendar | Sustainable at about 1.5 days a week |

**Decision at week 8:** continue if the error and injection measures are clean and the queue is moving. Adjust the pass scope if acceptance is low. Stop the learning pass, but keep the register, if policy errors rise.

## 8. The three decisions we need from you

1. **Name the owners.** Appoint one knowledge lead, and confirm the accountable approver for each topic in section 3. Without this, nothing else can start.
2. **Agree the rules.** Agents propose and humans publish. The nightly pass reads only tagged tickets and named Slack channels. The 140-page document is frozen as a source now and retired within two weeks. Please also take this design to the CEO as "learning that proposes, not rewriting that publishes."
3. **Confirm the price list.** The commerce platform is the single source and is read live. Weekly price changes stay in finance's existing process, and only price-dependent rules go through the four-person approval.
