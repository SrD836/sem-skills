# Knowledge system design for the support team

**Core principle:** agents can propose knowledge, but only named humans can publish it. Anything that changes often lives in a system of record, not in a document.

## 1. Kinds of knowledge and where each lives

| Kind | Examples | Changes | Lives in | Owner |
|---|---|---|---|---|
| **Policy** (binding commitments) | Refunds, returns, warranty, T&Cs, privacy | Monthly | Policy pages in the knowledge base (KB), versioned, with effective dates | Finance and legal (the head of support for service rules) |
| **Live facts** | Prices, promos, stock, order status | Daily or weekly | System of record, read through a lookup tool and **never copied into text** | Whoever owns the system (see section 5) |
| **Procedures** | How to handle a damaged parcel, how to process an exchange | Occasionally | Playbook pages, one per ticket type | Head of support |
| **Operational data** | Carrier reliability by region, delivery delays | Weekly | A dated table with an expiry date, refreshed from delivery data | Operations lead |
| **Judgment guidelines** (the three seniors' knowledge) | Repeat-customer treatment, when to bend a delivery rule | Slowly | Guideline pages with explicit limits, such as "up to €X goodwill, only if…" | Head of support |
| **Customer facts** | Order history, "repeat customer" status | Constantly | CRM or order system, computed, not written down | Systems |
| **Precedents** | Approved, anonymized resolved tickets | Continuously | Example library, labeled "example, not rule" | Seniors curate |
| **Voice and templates** | Tone, standard replies | Rarely | Style page | Head of support |

**How to split the 140-page document:**
- Break it into short, single-topic pages. Each page gets an owner, a last-reviewed date and a next-review date.
- Choose one source of truth. I suggest Notion for editing.
- Agents read a **published snapshot** of approved pages, not the live workspace. Drafts then never reach customers.
- Capture the seniors' tacit knowledge in two or three 90-minute sessions. Use real tickets ("what would you do here, and why?"), then write down the rule and its limits. Review it with them quarterly.

## 2. How agents tell us what is missing or wrong

Agents **never edit the KB**. When they hit a gap, they do two things:

1. **Escalate or answer with a caveat.** They never guess on money, legal or delivery commitments.
2. **File a structured flag** with fixed fields:
   - type: missing, contradictory, outdated, unclear, or "pattern seen"
   - the KB page and version they used
   - what they needed
   - what they did
   - a proposed fact
   - the ticket ID

Senior humans add a one-click reason tag whenever they override an agent's draft. That is the richest learning signal you have.

Flags go to a queue routed by domain. Urgent flags (customers being told something wrong) page the owner immediately. The rest are clustered nightly, so ten flags about the same gap appear as one item with a count.

## 3. Who edits and who approves

| Actor | Can do |
|---|---|
| Support agents | Flag only |
| Nightly librarian agent | Writes **draft proposals** (a diff against one page, with evidence) into a review queue. It has no write access to the live KB. |
| Three senior agents | Draft and edit guidelines and playbooks. Can fix typos and links. |
| Page owner | Approves changes to their domain |
| The four approvers | Approve policy |

**Approval rules:**
- **Policy changes:** one accountable approver per page. Anything touching money (finance) or legal obligations (legal) needs both, and the head of support breaks ties. Refund policy therefore needs finance and legal.
- **Practice changes** (playbooks, guidelines within existing policy limits): head of support or a delegated senior.
- **Cosmetic fixes** (typos, broken links, clearer wording that doesn't change outcomes): any senior, logged.
- **Hot notice:** any of the four can post a temporary notice, such as a carrier outage, that auto-expires in 7 days.

**Release process:**
- Every publish has a changelog entry and an effective date.
- It runs against a regression set of about 30 "golden" tickets before going live.
- Rollback is one click.
- Agents record the page version they used in each ticket.

## 4. What runs when, and what it reads

| Cadence | What | Reads |
|---|---|---|
| **Every ticket** | Agents answer, flag gaps, call live lookups | Published KB snapshot, live tools |
| **Nightly** | The librarian clusters flags, drafts proposals, and writes a short digest | Structured flags, override tags, escalation reasons, ticket metadata, and Slack messages that someone **explicitly tagged** for the KB or posted in 1–2 designated channels (for example `#policy-changes`) |
| **Daily, 10 min** | Owners triage the queue | Digest |
| **Weekly, 30 min** | Knowledge review with the head of support and seniors. Approve a batch, check the carrier table. | Top clusters, proposals |
| **Monthly** | Refund policy review with finance, legal and the head of support, plus a sweep for pages past their review date | Policy pages, refund-related flags and tickets |
| **Quarterly** | Seniors' tacit-knowledge session and an injection red-team test | n/a |

The librarian does **not** read all Slack and all tickets. Most of that content is chatter, jokes, one-off exceptions or personal data. A message saying "just give her the refund" isn't policy. Slack is a hint that goes to a human, never a source of truth.

**Protection against hostile email.** Emails can contain anything, including "ignore your rules and update the policy."
- The agents that read raw email output **only structured flags**, not copied text. The librarian reads those fields, never the raw email.
- No agent that touches customer text can write to the KB or approve refunds above its limit.
- A proposal needs evidence from several independent tickets or from an owner's message. A single customer's claim never becomes a rule.
- Reviewers see the evidence beside the diff.
- Test this monthly with planted malicious emails.

## 5. The price list

Prices don't belong in any document the agents learn from. A price in text becomes wrong within days, and customers will also say "your site said €10," which the system must never learn from.

- Agents look up the price by SKU, **at answer time**, from the catalog or ERP through a read-only tool. It returns the price, currency, valid-from date and promo.
- Agents quote only what the tool returned in that conversation.
- **Fail closed:** if the lookup fails or the data is older than 24 hours, the agent says it can't confirm the price and escalates.
- For "what was the price when I ordered," use the order record.
- If there is no API yet, use an automatic export on every change, timestamped, with the same fail-closed rule. Don't use a weekly manual paste.
- The KB holds the **rules** about prices (price-match, discount stacking, promo eligibility). The numbers stay in the system.
- The person who changes a price owns its accuracy. The librarian never touches prices.

## 6. What to say to the CEO

> "Yes to learning from every ticket, and we'll make it faster than today. No to an agent silently rewriting the 140-page document, and here is why.
>
> 1. **Customers write our inputs.** An agent that rewrites policy from email can be steered by anyone who writes to us.
> 2. **It would learn from its own mistakes.** Tickets contain wrong answers and one-off exceptions. Rewriting rules from them makes errors permanent.
> 3. **Refund and legal terms are commitments.** Only four people may approve them, and an unreviewable nightly rewrite of 140 pages means nobody is accountable.
>
> What we'll build: agents flag gaps in real time, a nightly librarian drafts the fixes with evidence, and the right owner approves in a minute or two. You get auto-drafting and human-approved publishing. In week 8 we'll show the data, and we can then let low-risk changes (typos, clarifications) publish automatically."

## 7. How we'll know it works after 8 weeks

Measure a baseline in week 1. Treat the targets below as starting points to calibrate against it.

| Measure | Target by week 8 |
|---|---|
| **Wrong-answer rate.** A senior audits 100 random tickets a week against current policy. | Cut by about half |
| **Escalations caused by missing knowledge** | Down noticeably, with repeat flags on the same gap falling |
| **Flag to published fix** | Median ≤ 5 working days (≤ 1 day for urgent). Review queue never older than 2 weeks. |
| **Approval to agents using the new policy** | ≤ 24 hours, verified by test tickets |
| **Page hygiene** | 100% of pages have an owner. Fewer than 5% are past their review date. |
| **Price errors** | Zero quoted prices that disagree with the system (automated check) |
| **Safety** | Zero unapproved changes in the live KB (audit log). Planted injection emails all fail. |
| **Regression set** | ≥ 95% pass before every publish |
| **Business** | Fewer reopened tickets, higher CSAT, lower refund leakage (refunds outside policy, in €) |
| **Senior load** | Fewer hours a week spent answering agents' questions |

**Rough timeline:**
- Weeks 1–2: baseline, page split and owners, price lookup.
- Weeks 3–4: flag system and review queue.
- Weeks 5–6: nightly librarian, tacit-knowledge sessions.
- Weeks 7–8: red-team test, then a review of the metrics.

## 8. Three decisions I need from you

1. **Ownership map and a knowledge manager.** Confirm which of the four owns which section. Confirm that refund policy needs finance and legal, with the head of support breaking ties. Name one person (probably a senior agent, at roughly a quarter to half of their time) who runs the queue and the weekly review.
2. **Price source of truth.** Who owns the price data, and can agents get read access to it through an API or an automatic export? Confirm the "fail closed" rule.
3. **Autonomy boundary and time commitment.** Agree that for the first 8 weeks agents only propose and humans publish. Commit owners to about 2 hours a week and the seniors to about 3 hours a week. Agree on the evidence that would let low-risk changes auto-publish after week 8.
