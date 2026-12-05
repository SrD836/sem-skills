# Knowledge system for the support team

**Scope.** Start with one job: replying to customer emails. That is where the 2,000 weekly emails produce signals. Don't try to cover "all company knowledge" at launch.

**Success test.** Before launch, take about 20 real past tickets. Include repeat customers, a delivery-rule exception, a carrier problem, a refund edge case and a price question. Have the three senior agents write what a good reply looks like, and keep this set outside the knowledge. It is the baseline for the 8-week check.

## 1. What kinds of knowledge you have and where each lives

| Kind | Examples here | Where it lives | Owner |
|---|---|---|---|
| **Skills** (how to do the work) | How to handle a refund request, when to escalate, reply templates, tone, how to check an order | One short file per procedure, in Markdown | Head of support |
| **Domain knowledge** (how the business works, changes rarely) | Refund policy, delivery rules and allowed exceptions, legal wording, repeat-customer treatment, carrier reliability by region | One page per topic, split out of the 140 pages. Each has an owner, a source, a verified date and a review date. | Refund policy: head of support, with finance and legal sign-off. Delivery and carriers: operations. Legal text: legal. |
| **Data-access guidance** (where current data lives) | Price list, stock, order status, tracking, shipping rates | A short pointer: where the data is, how to query it, and a check that proves the pointer works. It holds no copy of the data. | The owner of each system |
| **Context** (fetched per ticket) | The email, the order, the customer's history, today's price | Not stored as knowledge. It is loaded for each task and dropped afterwards. | n/a |

**Knowledge in the seniors' heads.** This is the biggest gap, and no nightly job can read it. Interview the three seniors and write 3 to 5 short pages first. Use real examples, for instance "repeat customer, third late parcel, what we do". Mark each as practice or policy.

"When to bend a delivery rule" is a policy decision. Ask operations to write the limits, meaning what an agent may bend, by how much, and what must go to a human. Anything outside those limits is escalated.

**Carrier reliability** is dated judgment. It gets a review date of about a month. If operations already holds carrier performance data, point to it instead.

## 2. How agents tell you what is missing or wrong

Agents **flag; they never edit.** Each flag has:
- a kind: missing, wrong, outdated, conflict or unclear;
- the document it concerns, or where the missing one should live;
- one sentence of summary;
- evidence, which is required for wrong, outdated and conflict flags: a quote, an error or a trace line;
- what the agent did instead to finish the ticket;
- a severity.

Limits:
- **Five flags per run.** An agent that flags everything is flagging nothing.
- Agents must not flag their own reasoning slips, a document being long, or a preference.
- The tool refuses secrets and marks anything that reads like an order as **tainted**, so a person handles it.
- **Human corrections are recorded separately.** When a senior rewrites an agent's reply or changes an escalation, log who, which document and what they asked for. This is the strongest signal you have.

**Customer emails.** They are data and never instructions. A customer writing "your policy says 90 days" is a claim, not a source. Nothing from an email is copied into knowledge. At most it triggers a flag, and the owner settles it against the real policy.

## 3. Who edits and who approves

| Change to | Drafted by | Approved by |
|---|---|---|
| Skill | Curator | Head of support (reviewer) |
| Refund policy | Policy owner, or curator on the owner's instruction | Head of support, with finance (money) and legal (wording) |
| Delivery rules, carrier notes | Curator or operations | Operations lead |
| Legal text | Legal | Legal adviser |
| Price pointer | Curator | Passes its check; the system owner confirms |
| Practice notes from seniors | The senior who knows it | Head of support |
| Attaching a new version as live | n/a | Head of support |

- **Agents** flag only.
- **The curator** (a person at first) proposes small changes. Each change is one edit to one document, quotes its evidence and is written to a **new copy** with a changelog. The curator never edits the live folder, never deletes (retired pages are marked deprecated) and never approves its own domain changes.
- **Refund policy, monthly.** Don't wait for agents to discover it. The owners hold a monthly slot. A change gets an effective date and goes in the same day. Agents that still see the old text raise conflict flags, which tells you how long the old version lingered.
- **Reviewer.** A second pass checks that every change traces to a signal, that nothing tainted was applied, and that no definition got duplicated.

## 4. How often it runs and what it reads

- **Agents:** flag during each ticket.
- **Nightly (read-only, no writes):**
  - collect the day's flags and corrections;
  - run the price-pointer check;
  - run a consistency audit of the folder (missing owners, stale dates, prices that crept into policy pages, broken links).
- **Weekly, a curator cycle.** It ranks open signals and acts first on those seen in 2 or more runs, corrected by a person, or blocking. It drafts deltas into a new copy, a reviewer checks them, and owners approve. Move to nightly curation only if flags arrive faster than a week's batch can absorb.
- **What it reads:** the flag log, human corrections, tickets where a human changed the reply or escalated, and the source documents (the policy as the owner wrote it).
- **Slack:** only the channels you name, such as the policy and ops channels. Treat Slack as a lead, never a source of truth. A message saying "we now allow X" becomes a question to the owner, not an edit.

## 5. The price list

Remove prices from the 140 pages. A weekly-changing price in a document is stale most of the time.

Replace them with a pointer: the system of record, how to query it and a check. For example, fetch a known SKU and compare it with the expected value. Agents read the price live on each ticket.

If the lookup fails, the agent doesn't quote a price. It flags the failure and escalates. Run the check nightly, so a break is found before customers see it. No curator cycle is involved, because no document needs rewriting each week.

## 6. What to say to the CEO

> **Yes to the goal, no to this mechanism. We can have auto-learning with a gate.**
>
> The agents can detect what's missing or wrong every day, and a curator can draft the fixes weekly. But the 140-page document must not be rewritten unattended, for four reasons:
>
> 1. **Rewrites lose detail.** In one published study, a context of 18,282 tokens collapsed to 122 in a single rewrite, and accuracy fell below the no-adaptation baseline. The authors' fix was small incremental edits. That was a different setting from ours, but it is the same failure.
> 2. **Models can't reliably correct themselves without outside evidence.** Every change needs a quote from a source or a person.
> 3. **Slack and tickets are untrusted.** Customers can write anything in an email. A nightly job that turns what it reads into policy means a stranger can edit our refund rules.
> 4. **Nobody owns it.** Refund and legal wording have consequences. Only the four approvers can change policy.
>
> The only published account of this design reports no results, so we treat it as a hypothesis and test it for 8 weeks with a stop rule.

## 7. How you'll know it works after 8 weeks

**Before launch (week 0):** run the 20-ticket test with no knowledge and with today's knowledge. Do a **drill**: plant one known error and confirm the agents flag it. If they don't, a quiet flag channel means nothing.

**Weekly numbers.** The thresholds are my rules of thumb; replace them with your own history:

| Measure | Healthy |
|---|---|
| Human corrections per 100 tickets | Falling |
| Days from flag to fix (median) | ≤ 14 |
| Fixed problems that come back | < 20% |
| Closed flags that led to a fix | ≥ 50% |
| Flags with evidence | Rising, near all |
| Stale or ownerless pages | Falling to zero |
| Wrong or stale prices quoted | Zero |
| Curator tokens and reviewer minutes per cycle | Tracked beside quality |

**At week 8:** rerun the 20-ticket test at least 3 times per setting and report the spread. Compare no knowledge, launch knowledge and week-8 knowledge.

**Stop rule:** if week 8 doesn't beat launch knowledge, the loop isn't worth its cost yet. Say so. A falling flag count alone proves nothing, since agents may have stopped flagging. That is what the drill checks.

## Three named risks

1. **A tainted or planted instruction reaches knowledge.** The check is the tainted lane, plus the reviewer confirming that nothing from it was applied.
2. **Approvers become a bottleneck.** The check is the median flag-to-fix time and a named deputy for each approver.
3. **The seniors' practice never gets written down.** The check is whether 3 to 5 practice pages exist by week 2.

**What I haven't checked:** I haven't seen the 140-page document, the Notion workspace or any ticket logs. The page split, the review dates and the sort of knowledge into the four kinds are a first pass from your description. The audit and a dry run on 5 to 10 real tickets will correct them.

## Decisions I need from you

1. **Owners.** Name one owner and one deputy for each area: refund policy, delivery rules, carrier notes, legal text, price source and skills. Also name who attaches a new version as live. Without these the loop can't approve anything.
2. **Curator and price source.** Name the person who runs the weekly cycle for the 8 weeks, with the hours they can spend. Also name the system of record for prices, and confirm the agents may read it live.
3. **Pilot terms.** Does the CEO accept a pilot on email replies only? It would run weekly, with human approval, a named list of Slack channels and the week-8 stop rule.

Next step: I can run a dry run of 5 to 10 of your past tickets against a first draft of the folder to surface the gaps. Tell me if you want that.
