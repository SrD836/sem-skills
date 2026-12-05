# Exposure check for your helpdesk SaaS

I don't recognise "semhall" as a method, so I haven't applied a named framework. If you send me its steps, I'll recast this to fit. Below I take your numbers as given, state my assumptions, and mark what I can't verify. The figures are arithmetic on your inputs, not forecasts.

## 1. Baseline and exposure

| Item | Value |
|---|---|
| Revenue | $7.2M (10,000 seats × $60 × 12) |
| Cost of revenue | $1.584M (22%), so gross margin is 78% |
| Operating costs | $5.0M |
| Operating profit | **$0.616M (8.6%)** |
| Value at 5× revenue | $36M |

**Overall exposure is high, mostly because of how you charge rather than what you build.** You have 100% per-seat revenue and only an 8.6% operating margin, so a modest seat cut erases the profit.

- **Tickets:** 9 of 20 is 45%, but the 95% range on that sample is roughly 23–68%. All 20 came from five customers, so treat it as a hint. It is enough to show that agents already do real work in your product.
- **Rival's 14 person-weeks:** this is plausible for a demo-level core. It doesn't cover data migration, integrations, reliability, security reviews or support, which is where your 10 years sit. It is a warning sign, not proof.
- **Acquisition:** 65% of new customers come from Google and the marketplace. That channel is the most exposed if AI answer engines or platform bundles change where buyers look.
- **Free agents from two big platforms:** they don't sell a helpdesk yet. They are the likeliest route into one.
- **Web screens:** 75% of your value comes through them. If agents work through chat and APIs, that value moves away from your interface.
- **Ticket history:** customers own and can export it, so it is not a moat. It helps only if your product makes it more useful than a raw export.

## 2. Seat cut

Going from 25 to 14 seats is a 44% cut per customer. If half your customers do it:

- Seats lost: 200 × 11 = 2,200, which is **22% of all seats** and **$1.584M of revenue**. Revenue falls to $5.616M.
- If cost of revenue scales with revenue, gross profit is $4.38M and operating profit is **about –$0.62M**.
- If cost of revenue stays fixed, operating profit is **about –$0.97M**.

**Pricing three agents per cut customer:**
- To fully replace the lost revenue, each agent would need to cost **$220 a month**, which is 3.7× a seat.
- That would put the customer's bill back at $1,500 (14 × $60 + 3 × $220). Their DIY alternative is $1,200, so $220 is probably too high.
- To match the alternative, the agents would have to cost about **$120 a month** each. That recovers about $0.86M, or 55% of the loss, before AI running costs.
- So agent pricing softens the cut but doesn't fix it. Its price ceiling is set by the DIY alternative and the free platform agents.

## 3. Lock-in

Annual saving from switching is ($1,500 – $1,200) × 12 = $3,600.

| Case | Switching cost | Payback |
|---|---|---|
| Today | 15 × $400 + $2,000 = $8,000 | about 27 months |
| AI does 70% of migration | 4.5 days × $400 + $2,000 = $3,800 | **about 13 months** |
| Same, after you cut price 10% (saving falls to $1,800) | $3,800 | about 25 months |

- AI migration roughly halves your lock-in. Your 70% figure comes from one sandbox customer, so test it before relying on it.
- A 10% price cut roughly doubles the payback again. Targeted discounts to the likeliest leavers are cheap insurance.
- A customer who cuts to 14 seats pays $840 a month. That is already below the $1,200 DIY cost, unless the alternative also shrinks. Seat cuts reduce the incentive to leave, but they cost you the revenue anyway.
- Expect the rebuild at $1,200 to understate real cost. It leaves out build time, risk, and the part-time admin's other uses.

## 4. Your bad year

Assumptions: price –10%, volume –8%, AI costs at 10% of revenue, old cost of revenue scaling with volume.

- Revenue is $7.2M × 0.9 × 0.92 = **$5.96M** (–17%).
- Cost of revenue is $1.457M plus $0.596M of AI cost, which is $2.05M.
- **Gross margin falls from 78% to about 66%** (63% if the old costs stay fixed).
- Operating profit is **about –$1.09M (–18%)**.

**Value:**

| Basis | Value |
|---|---|
| Same 5× revenue | $29.8M (–17%) |
| Same value per gross-profit dollar (6.4×) | **$25.1M (–30%)** |
| 4× or 3× revenue | $23.8M or $17.9M |

I would not assume 5× survives a shrinking, loss-making year. The 8% volume loss is also milder than your own 22% seat-cut expectation. If you stack both, revenue is $5.05M, operating profit is about –$1.7M, and value is about $21M at the same multiple per gross-profit dollar.

## 5. The four claims

1. **Stack Overflow questions down 99%.** The direction is right: traffic and questions collapsed. I can't confirm 99%, and I recall figures well below that. It is also a free, answer-only forum, which is a different case from a workflow system of record.
2. **Chegg cut two thirds of staff.** This is broadly right as I recall, but check it. Chegg sold answers and relied on Google traffic. The lesson that applies to you is channel dependence, not product similarity.
3. **Claude Code has over half of enterprise AI coding spend.** I think this conflates "Anthropic's share of coding spend" (a figure around 54% in one survey) with a single product. Either way it says nothing about your risk. Also note that I am an Anthropic model.
4. **Software gross margins fall to 35% within three years.** This is a forecast, not a fact. Your cost of revenue is 22%, so reaching 35% gross margin would need AI costs near 43% of revenue. Your bad case lands near 63–66%. It becomes plausible only if you price agents below their inference cost.

## 6. What to test and watch over the next quarter

**Test:**
- **Tickets:** blind-grade 200 random tickets from at least 40 customers. Get the real share agents can handle, with a tight range.
- **Migration:** run the AI migration end-to-end for three more customers. Log person-days, errors and any rework.
- **Agent pricing:** offer agents to 10 accounts at about $100, $150 and $220 a month. Track revenue per account, not seats.
- **Retention:** offer a targeted 10% discount to a handful of at-risk accounts and watch for churn.
- **AI cost:** measure inference cost per resolved ticket against the 10% assumption.

**Watch (monthly):**
- Seats per customer, including renewal dates and declared intentions for your 30 largest accounts.
- Gross margin, with AI cost on its own line.
- New-customer share by channel, and weekly Google clicks and marketplace signups.
- Which customers turn on the free platform agents, and their deflection rates.
- The rival's real customers and migrations. Ask three or four lost or at-risk accounts directly.

**Triggers to act on:**
- Net seat contraction above 5% in a quarter.
- Search or marketplace signups down more than 25%.
- A platform announcing a helpdesk.
- Agent resolution above 60% on the blind sample.

If a trigger fires, move to agent or outcome-based pricing and rebuild the cost base before the margin goes negative.
