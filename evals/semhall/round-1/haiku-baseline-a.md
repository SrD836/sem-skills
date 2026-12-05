I don't recognise "the semhall approach" as a named method, so I've used a plain structure: exposure, sensitivity, claim checks, and a test plan. If you meant a specific framework, tell me and I'll reshape the answer to it.

## Bottom line

You are exposed, mainly through seats and a thin operating margin. The company is not finished. One unlucky year would turn a small profit into a loss, though. Your numbers and the four claims point to different risks, and the seat line matters more than any of the four claims.

## Baseline

- Revenue $7.20M (400 × 25 seats × $60 × 12). Check: matches.
- Gross margin: (7.20 − 1.584) / 7.20 = **78%**.
- Operating profit: 5.616 − 5.00 = **$0.62M, an 8.6% margin**.
- Operating costs are 69% of revenue. At 78% gross margin, breakeven revenue is 5.0 / 0.78 ≈ **$6.41M**. You have only about **11% revenue headroom**.

## 1. How exposed you are

| Exposure | Why it matters |
|---|---|
| **Seats** | 100% of revenue is per seat, so any seat loss hits revenue directly. |
| **Operating leverage** | Fixed costs of $5.0M mean a small revenue drop swings you to a loss. |
| **Acquisition** | 65% of new customers come from search and a marketplace, the channels where a free agent is most likely to intercept demand. |
| **Switching costs** | Weak (see section 2). |
| **Data** | Customers own and can export their 10 years of tickets, so the data is not a lock-in on its own. |
| **Product** | 75% of value comes through web screens, which a rival can rebuild. The other 25% (integrations, workflows, data flows) is where the defence has to be. |

## 2. Seat cut and lock-in

**Seat cut**
- Your biggest customers go from 25 to 14 seats (−44%).
- If half of all customers cut by that much, seats fall 22%, so revenue falls **$1.58M** at constant price.
- Assuming cost of revenue scales with volume, gross profit is about $4.38M and **operating profit is about −$0.62M**.
- To replace $1.58M a year, you need about $132k a month, or about $330 per customer per month across 400 customers. If three agents were sold to every customer, that is roughly $110 per agent per month. In practice, agents will need to be sold to many more accounts, or priced higher.

**Lock-in**
- Switching cost: 15 person-days × $400 = $6,000, plus $2,000 for parallel running and retraining = **$8,000**. That is about 5.3 months of their $1,500 fee.
- Their saving: $300 a month, or 20% of your price.
- Payback without AI: 8,000 / 300 ≈ **27 months**.
- Payback with the AI doing 70% of the migration: 4.5 days × $400 = $1,800, plus $2,000 = $3,800, so 3,800 / 300 ≈ **13 months**.

Read: AI migration more than halves the payback. A 20% price gap is enough for a rational customer to leave within about a year. Two caveats: the $1,200 DIY figure probably excludes build cost, and the 70% comes from a sandbox, not a live migration. Both need testing.

## 3. Bad year

Assumptions: price −10%, volume −8%, AI running costs 10% of revenue. Existing cost of revenue scales with volume.

| $M | Today | Bad year | Seat cut only |
|---|---|---|---|
| Revenue | 7.20 | 5.96 | 5.62 |
| Cost of revenue | 1.58 | 2.05 | 1.24 |
| Gross profit | 5.62 | 3.91 | 4.38 |
| Gross margin | 78% | 66% | 78% |
| Operating costs | 5.00 | 5.00 | 5.00 |
| Operating profit | +0.62 | −1.09 | −0.62 |
| Operating margin | +8.6% | −18% | −11% |

A bad year would need about **$1.1M (22%) of cost removed** to break even. The seat cut plus the bad year's price cut together would be worse, at roughly −$1.7M.

**Valuation at revenue multiples**

| Multiple | Today ($7.2M) | Bad year ($5.96M) |
|---|---|---|
| 3× | $21.6M | $17.9M |
| 4× | $28.8M | $23.8M |
| 5× | $36.0M | $29.8M |

At 5×, the bad year costs about **$6.2M (17%)**. A revenue multiple is also the wrong anchor once the company is loss-making. Buyers will price on operating profit, retention, and seat trends. I have no comparables, so I can't say what a fair multiple is. But 5× for a business with shrinking seats and an 8.6% margin is hard to defend.

## 4. The four claims

1. **Stack Overflow questions fell 99%.** I can't verify the figure. The mechanism is public answers being replaced by free general models. Your tickets are private and tied to workflows, so the analogy is weak. It does matter for the commodity-answer part of your product.
2. **Chegg cut two-thirds of staff.** I can't verify the figure. Chegg sold answers, and free models substituted for them directly. A helpdesk is a system of record, so the substitution is less direct.
3. **Claude Code has over half of enterprise AI coding spend.** I can't verify this. It is a share of coding tools and says nothing about helpdesk demand. It is relevant only as a sign that model vendors may also compete with you.
4. **Software gross margins fall to 35%.** No source or definition given, so I can't test it directly. Your cost of revenue is 22% of revenue without AI. A 35% gross margin needs total cost of revenue at 65%, which means AI running costs around 43% of revenue, against your 10% assumption. Treat it as a stress case. It becomes relevant only if your inference cost per resolved ticket rises toward that level.

**Verdict:** none of the four supports the conclusion you're worried about on its own. Your real exposure is seats, acquisition, and switching costs, and those are visible in your own data.

## 5. What to test and watch (next quarter)

**Test**
1. **Agent quality.** Your 9/20 sample has a 95% interval of roughly 26–66%, which is too wide to act on. Run a blind-graded sample of about 200 tickets across 20+ customers. Define "acceptable" before grading.
2. **Seat intent.** Get written seat plans from your top 20 accounts by end of January.
3. **Agent pricing.** Offer an agent add-on to 15–20 accounts at a price that would replace at least half of the lost seat revenue. Set the success threshold before the test.
4. **Migration.** Run one real migration with the AI tool, time-tracked, and compare it with the 70% sandbox result.
5. **Rebuild check.** Rebuild one module yourself with agents to calibrate the rival's 14 person-weeks.
6. **Data exports.** Count export requests. Rising requests are an early churn signal.

**Watch monthly**
- Seats per account, and active users per seat (a leading indicator of cuts).
- Gross and net revenue retention.
- Share of new customers from search and the marketplace. Investigate a drop of 10 points or more.
- Inference cost per resolved ticket. Alarm above 10% of revenue.
- Win/loss and churn reasons, especially moves to free agents.

**Decide now, act later**
- Prepare a cost plan worth about $1.1M a year so you can act quickly if the bad year starts.
- Don't cut yet. Re-base the valuation on the three scenarios above, and check it against buyer comparables before relying on 5×.
