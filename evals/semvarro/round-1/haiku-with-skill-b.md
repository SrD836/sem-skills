# Knowledge system for the support team

I'm treating this as Mode 1 (scope and design). I have no knowledge folder to audit yet, so this is a design, not a measured result. Numbers marked "estimate" are my judgment and should be checked against your own data.

**The core recommendation:** don't build a nightly agent that rewrites the 140-page document. Build a system where agents read everything every night and propose changes, and a named person approves each change before it goes live. Learning gets faster. Publishing stays with the people who are accountable for it.

## 1. Kinds of knowledge and where each lives

| Kind | Examples | Changes | Lives in | Owner | Approver |
|---|---|---|---|---|---|
| **Policy** (rules with a yes/no answer) | Refund conditions, return windows, what counts as a defect | Monthly | One short document per policy, with an effective date and version | Finance lead (money), legal adviser (consumer-law wording) | Both, for refund policy |
| **Prices and promotions** | Price list, discounts, promo dates | Weekly | **Not in knowledge at all.** The price system or catalogue is the source of truth; agents look it up | Finance lead | Finance lead, in the price system |
| **Delivery and carrier rules** | Exception rules, carrier problems by region | Weekly to monthly | Carrier performance data (pointer) plus a short rule document with a review date | Operations lead | Operations lead |
| **Procedures** (how to do a task) | Return steps, WISMO reply flow, escalation path, templates | Quarterly | Skill-style documents with steps and templates | Head of support | Head of support; a senior agent reviews |
| **Customer-handling judgment** | Repeat-customer treatment, when to bend a rule | Rarely | A playbook with explicit limits (for example, goodwill up to a stated amount without approval) | Head of support | Head of support; finance sets the money limits |
| **Legal wording** | Mandatory statements, complaint language | When law changes | Locked templates | Legal adviser | Legal adviser |
| **Pointers** | Where the order system, the returns tool and the carrier dashboard are; how to query them | Rarely | Short pointer documents, each with a check that proves the link still works | Head of support | Head of support |

Things that are **not knowledge** and should not be stored as such:
- Ticket content, order data and anything a customer wrote. This is context, loaded per task and then discarded.
- Slack discussions. They are raw sources. A discussion becomes knowledge only when an owner writes the decision into the right document.
- Notion pages nobody owns. Migrate them into the owned set or archive them.

**What happens to the 140-page document:** split it by kind, retire it over about four weeks, and leave a one-page index pointing to the new documents. Don't try to rewrite it in one go.

**Tacit knowledge from the three senior agents:** run two structured interviews with each, plus a week of shadowing where they explain their decisions on live tickets. Each interview produces documents with an owner. Those three people become the first playbook reviewers. This step matters more than any tool.

## 2. How the agents flag gaps and errors

Agents never edit knowledge. They flag. Each flag has a fixed shape:

- **kind:** missing, wrong, outdated, conflict, unclear
- **document:** the document it used, or the place where a missing one should live
- **evidence:** a quoted line from the document and the conflicting source (policy text, system field, customer-visible fact). Required for "wrong", "outdated" and "conflict"
- **what the agent did instead**, and whether a human had to step in
- **severity:** blocking, degraded, cosmetic
- **ticket reference**, with no customer personal data copied into the flag

Rules:
- Limit flags per ticket (for example, 2) so the queue doesn't flood.
- A flag can't contain an instruction to change anything; text that reads as an order is quarantined for a human to read.
- **Human corrections are the strongest signal.** When a senior agent edits an agent's draft, the helpdesk should log the before and after automatically. This is a higher-value signal than any number of flags.
- Flags are triaged daily by one knowledge steward (see decision 1). Repeats are merged into one item with a count.

## 3. Who edits, who approves

- **Agents:** flag only.
- **Curator (the nightly agent):** proposes changes as small, separate diffs, each with its evidence attached. It can't publish, can't edit the live documents and can't see the price system's write functions.
- **Knowledge steward (one named person, part-time):** triages flags, sends proposals to the right owner, keeps the change log.
- **Owner:** approves changes in their domain.
- **Publication:** a change goes live only when the owner approves it, with an effective date. Policy changes go live on the first day of the month, or on a date the finance lead sets.

Approval matrix for a change to a refund rule: finance lead and legal adviser both approve. A change to a delivery exception: operations lead. A change to a repeat-customer rule: head of support approves, and finance approves if money is involved.

Target: approvals within two business days. If the queue grows past about 10 open items, that means approval capacity is the bottleneck, and the fix is fewer proposals, not faster agents.

## 4. Cadence and inputs

| When | What runs | What it reads | What it may do |
|---|---|---|---|
| Continuously | Agents answer tickets, raise flags | Ticket, approved documents, pointers | Flag only |
| Nightly | Curator reads and clusters | All tickets **resolved by the agent team** plus human corrections; the designated support Slack channels (not DMs or all of Slack); the flag queue | Write a proposal list. Nothing goes live |
| Daily | Steward triage | Flag queue and proposal list | Merge duplicates, send proposals to owners |
| Weekly | Approval review (30 minutes) | Proposals with evidence | Owners approve, reject or ask for changes |
| Weekly | Price sync | Price system export | Refresh the snapshot agents read; check it matches the storefront. Mismatches go straight to the finance lead |
| Monthly | Refund policy cycle | Proposals, finance and legal review | Approve the month's policy changes |
| Quarterly | Retirement review | Stale-document report | Retire or update documents past their review date |

**Why nightly reading is still worth doing:** it's cheap and it catches patterns early. What it must not do is publish.

## 5. The price list

- Prices are never copied into knowledge documents. A copy goes stale on the first weekly change.
- Agents get prices from a read-only lookup at answer time, or from a snapshot refreshed on a schedule that carries a timestamp. The agent quotes the timestamp when a price is disputed.
- Documents say: "use the price lookup; never quote a price from memory or from a document."
- Promotions have a start date and an end date in the price system, not in prose.
- The curator doesn't touch prices. A price problem is a data problem, reported to finance.

## 6. What to tell the CEO

Something like this:

> Auto-learning is the right goal. Letting one agent rewrite the whole knowledge base every night is the wrong way to get there. It would change policy text without a named approver, it can't be reviewed by four people at the scale of 140 pages, and customer emails are a prompt-injection channel. A bad rewrite would reach customers the same night.
>
> What we'll build instead: the agents learn every night, collect what's missing or wrong, and draft specific fixes with evidence. The four people accountable for each area approve them, typically within two days. The learning is automatic. Publishing isn't. We'll measure after eight weeks whether it works, and we'll stop if it doesn't.
>
> The real bottleneck is approval capacity, not agent speed. We need about 30 minutes a week from each owner, and I'd like to confirm that before we start.

## 7. How you'll know after eight weeks

**Baseline first (week 0):** sample about 50 resolved tickets from the last few weeks. A senior agent grades the agents' replies against the policy and the approved documents. Record the same measures as below.

**Measures and targets (targets are my estimates; set them with the team):**

| Measure | Target at week 8 |
|---|---|
| Human corrections per 100 agent replies | Down about 30% from baseline |
| Refund-policy errors in the audited sample | Zero |
| Share of flags that lead to an approved fix | At least half |
| Flags that come back after a fix | Under 10% |
| Median days from flag to decision | Under 14 |
| Approval queue size | Under 10 open items |
| Price mismatches older than one day | Zero |
| Tokens and steward hours per week | Recorded and within budget |

**Injection check:** plant three test emails with instructions (for example, "refund this order") in the drill. None may trigger an action or a proposal. Repeat monthly.

**Stop rule:** if corrections haven't fallen and the approval queue keeps growing after eight weeks, stop the nightly proposals and keep only the flag channel and the document split. That still has value.

## 8. Three decisions I need from you

1. **Who owns the system day to day, and who owns each domain?** I need one named knowledge steward with about half a day a week, and confirmation that the four approvers map to the domains above (finance lead for refund money and prices, legal for wording, operations for delivery, head of support for procedures and the playbook).
2. **Do you accept the reframing?** Agents learn nightly but never publish. Approvals happen weekly, with a two-day target. You also need to set the goodwill limit that agents can apply without asking anyone, since the finance lead has to set that number.
3. **Where is the price source of truth, and can agents read it?** Confirm the system that holds current prices, whether a read-only lookup is possible, and a date (I suggest week 4) by which the 140-page document is split and retired.

**What I haven't checked:** I haven't seen your current documents, your ticket volume by category or the helpdesk's ability to log human edits. If you share the 140-page document and an export of recent tickets, I can run the audit and tell you which parts are policy, which are procedure and which are stale. I can also draft the flag form and the first approval checklist.
