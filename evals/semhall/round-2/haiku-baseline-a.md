I don't recognise "the semhall approach," so I've used a standard structure: exposure, scenarios, claim-checking, and tests. If you meant a specific method, send its steps and I'll map this onto it. All figures below are from your numbers, and I've stated every assumption.

## Bottom line

- **You are thinly profitable.** Operating profit is about $0.62M (8.6% margin). A 10% price cut alone, with costs unchanged, makes you loss-making. Any price cut above about 8.6% does the same.
- **Seat cuts are the main threat.** Your revenue is tied to headcount, and the cuts you describe are about 22% of seats. Unless operating costs fall, that pushes you to a loss of roughly $0.6M to $1.0M.
- **Lock-in is real but eroding.** Switching costs about $8,000 per customer today and roughly halves if AI does most of the migration. Your price is already 25% above the do-it-yourself alternative.
- **The four online claims don't bear on your business the way the thread implies.** Only the direction of the first two is credible, and the 35% margin forecast would require AI costs far above your stress case.

## Current position

| Item | Value |
|---|---|
| Revenue | $7.20M |
| Gross profit (78%) | $5.62M |
| Operating profit | $0.62M (8.6%) |
| Implied EV at 5× revenue | $36M |

At 5× revenue, the implied value is about 58× current operating profit. That multiple is only defensible if growth or margin expansion is expected.

**Deflection ceiling:** 9 of 20 tickets (45%) were handleable by agents. With a sample this small, the 95% interval is roughly 26% to 66%. That sets the rough upper bound on how much human ticket work agents can take over, and so on how many seats customers need.

## Seat cut

Assumption: half of customers cut from 25 to 14 seats (-44%), so total seats fall 22%.

| | Revenue | Gross margin | Operating profit | Value at 5× revenue |
|---|---|---|---|---|
| Today | $7.20M | 78% | +$0.62M (8.6%) | $36.0M |
| Seat cut, costs scale with seats | $5.62M | 78% | -$0.62M | $28.1M |
| Seat cut, hosting/support fixed | $5.62M | 72% | -$0.97M | $28.1M |

To break even after the seat cut, operating costs must fall about 12% (if costs scale) or 19% (if fixed).

**Three-agent pricing:** A 14-seat account pays $840 a month, so it loses $660 a month from the 11 seats cut.
- To hold the lost seat revenue, three agents must total about $660 a month, or roughly $220 each.
- To hold the full $1,500, they must total $1,500, or $500 each.
- Customers have a $1,200 DIY benchmark, so a three-agent bundle above $1,200 invites switching.

The workable band is about $660 to $1,200 a month for a 14-seat account, which means $220 to $400 per agent. That is the range to test.

## Lock-in

| | Manual migration | AI does 70% of migration |
|---|---|---|
| Internal labour | 15 days × $400 = $6,000 | 4.5 days × $400 = $1,800 |
| Parallel running and retraining | $2,000 | $2,000 |
| Total switching cost | $8,000 | $3,800 |
| Customer saving | $300 a month | $300 a month |
| Payback | about 27 months | about 13 months |

Your $1,500 price is 25% above the $1,200 alternative. The 70% result comes from a sandbox, so treat it as a hypothesis. The practical reading: a customer planning on more than about a year is protected today, and that protection roughly halves if migration tooling works in production. Your 10 years of exportable data is not a moat in itself. Value has to come from the workflow and integration layer, which is where 75% of current value sits.

## Bad year

Assumptions: 10% price cut, 8% volume loss, AI running costs at 10% of revenue, operating costs flat.

| | Value |
|---|---|
| Revenue | $5.96M (from $7.20M) |
| Cost of revenue | $2.05M (existing scaled to volume, plus $0.60M AI) |
| Gross margin | 65.6% (from 78%) |
| Operating profit | -$1.09M (-18%) |
| Value at 5× revenue | $29.8M (-17%) |

The revenue multiple hides the problem: the company moves from profit to loss, but the valuation only falls 17%. A buyer in that year would value you on gross profit, retention and path to profit, not revenue. To break even, operating costs would need to fall about 22%.

## The four claims

1. **Stack Overflow questions fell 99%.** I can't verify that exact figure. The direction is well documented: generic Q&A collapsed once AI answers arrived. It is relevant to you only through acquisition: 65% of new customers come from search and marketplaces, which could be exposed to the same answer-engine shift. It doesn't show that workflow software collapses. **Partly holds.**
2. **Chegg laid off two-thirds of staff.** I can't confirm the two-thirds figure, but Chegg did make deep cuts after AI disruption. Chegg sold answers that free AI now gives away. You sell a system of record and workflow, so substitution is partial. **Holds directionally; the magnitude and the analogy are weak.**
3. **Claude Code has over half of enterprise AI coding spend.** I can't verify this, and market-share estimates vary by source. Even if true, it concerns coding tools, not helpdesk demand, so it doesn't inform your question. **Does not bear on your case.**
4. **Software gross margins fall to e-commerce levels (~35%) within three years.** No mechanism is given. AI inference does add to cost of revenue, so the direction is real. But reaching 35% at your bad-year revenue would need AI running costs of about 41% of revenue, against your 10% stress case. **Not supported as a base case; at most a tail scenario.**

## What to test over the next quarter (Jan to Mar 2027)

1. **Deflection pilot:** Run an agent tier with 5 to 10 customers. Measure the share of tickets resolved without handoff, CSAT, and how many seats were actually removed. This replaces the 9-of-20 sample with real data.
2. **Price test:** Offer agent-based pricing to 10 to 20 renewing accounts, focusing on those considering a seat cut. Test the $220 to $400 per-agent band. Measure acceptance, revenue per account and seat retention.
3. **Migration test:** Run an AI-assisted migration on a real customer under a fixed fee. Measure the share AI actually covers and the real hours. This tests the $3,800 figure.
4. **Rival check:** Ask what "core" covers in the 14 person-weeks. Rebuilding a subset is different from production parity on security, SLAs, integrations and reporting. Estimate your own rebuild cost for one workflow, timed honestly.
5. **Channel test:** Measure new signups by source each month. Start building non-search channels: integration marketplaces, referrals, and product-led sign-up.

## What to watch monthly

- Seats per account, by cohort, and any account that has cut seats.
- Ticket volume per seat. Flat volume with falling seats means deflection is happening.
- Cost of revenue as a percentage of revenue, and AI cost per resolved ticket.
- Organic search clicks in your category, and marketplace conversion.
- Churn reasons that cite free platform agents.
- Data export requests. These are an early warning of churn.

**Decision triggers:** If seats fall more than 10% in a quarter, or operating profit goes negative for two months, start an operating-cost plan and re-price before the next renewal cycle.

## Assumptions and caveats

- Cost of revenue is treated as partly variable in the scenarios. The two cases show the range.
- The AI running cost is added on top of existing cost of revenue.
- Operating costs are held flat in the bad year.
- Debt, cash and growth are not included, so these figures are not a valuation of equity.
- The 70% migration figure and the 9-of-20 deflection figure are small-sample results.
