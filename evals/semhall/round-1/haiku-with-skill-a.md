**Exposure: 70 / 100 (high), coverage 7 of 7. Biggest drivers: seat share, lock-in, platform bundling and protection, tied at 11.25 points each.**

I could not run the semhall scripts. Access to the skill folder was denied, so every number below is hand arithmetic with the formulas in the skill. Your own inputs are marked "(your data)". Figures I estimated are marked "(my estimate)". I did not read `evidence.md`, so I have no sourced public figures to cite.

## 2. Scorecard

| Axis | Input | Score (0–4) | Weight | Points |
|---|---|---|---|---|
| Build | Rival's claim: 14 person-weeks (not verified; you think it is optimistic) | 2 | 20 | 10.00 |
| Lock-in | 15 days x (1 − 70 %) = 4.5 days | 3 | 15 | 11.25 |
| Seats | 100 % of revenue per seat x 45 % of tickets agents could handle (9 of 20) = 45 % of revenue | 3 | 15 | 11.25 |
| Interface | 75 % of value through web screens | 3 | 10 | 7.50 |
| Gatekeeper | 65 % of new customers via search and marketplaces | 3 | 10 | 7.50 |
| Platform | Two platforms ship a free ticket agent, neither sells a helpdesk = 3 | 3 | 15 | 11.25 |
| Protection | Data 1 + network 0 + licence/physical 0 = 1 (my estimate) | 3 | 15 | 11.25 |
| **Total** | Sum of weight x score ÷ 4 | | **100** | **70.0** |

- **Sensitivity.** Seats or lock-in one step up: +3.75 each. Build: if the rival's rebuild is really 8 person-weeks or less, build scores 3 (+5), the total becomes 75 and the band becomes severe. The rival's 14 weeks is the weakest input, so it matters most.
- **Ticket sample.** The 9/20 figure is a proxy for agent task share. A sample of real tasks, scored by agents, would replace it.

## 3. Seat squeeze

- Per 25-seat customer: 25 x $60 = $1,500 a month (matches your revenue: 10,000 seats x $60 x 12 = $7.2M).
- If a large customer drops to 14 seats: 14 x $60 = $840. Change: 840 / 1,500 − 1 = −44 %.
- If half of all customers do the same: 50 % x −44 % = −22 % of revenue, about $1.58M a year.
- Three agents that hold the $1,500 per customer: $500 each. Priced to match the cut-seat $840: $280 each. Whether a customer pays $500 per agent depends on whether they see an agent as a seat or as a saving.

## 4. Lock-in

| | Today | With 70 % AI cut |
|---|---|---|
| One-time move cost | 15 x $400 + $2,000 = $8,000 | 4.5 x $400 + $2,000 = $3,800 |
| Payback vs $1,200 alternative (on $300 gap) | 26.7 months | 12.7 months |
| Umbrella over 12 months | $667 / month | $317 / month |
| Highest price that still pays off the move in 12 months ($1,200 + umbrella) | $1,867 | $1,517 |

The AI cut removes about $350 a month (52 %) of your pricing headroom. The $2,000 is held flat, so the true cut could be larger or smaller. One sandbox migration of a second customer would test this.

## 5. Margin and value (arithmetic, not a valuation)

Assumptions: the bad year as you gave it, opex of $5M fixed (my assumption), cost of revenue scales with volume, and the AI running cost is 10 % of the new revenue.

- **Revenue:** 7.2 x 0.90 x 0.92 = $5.96M (−17 %).
- **Cost of revenue:** 1.584 x 0.92 + 0.10 x 5.96 = $2.05M.
- **Gross margin:** (5.96 − 2.05) / 5.96 = 65.6 %, down from 78 %.
- **Operating result:** 3.91 − 5.00 = −$1.09M, an operating margin of −18.3 %. Today it is +$0.62M (8.6 %).
- **Value at 5x revenue:** $36.0M today, $29.8M in the bad year (−17.2 %).

A revenue multiple hides the move from profit to loss. A business at −18 % operating margin does not deserve the same multiple as one at +9 %, so treat the −17 % as the floor of the change, not its size.

## 6. Claims

| Claim | Verdict | Note |
|---|---|---|
| 1. Stack Overflow questions fell 99 % | Not checked | Even if true, it measures a free public Q&A site, not paid helpdesk seats. |
| 2. Chegg laid off two-thirds of staff | Not checked | I cannot confirm the figure. Chegg is a consumer homework business, not per-seat B2B. |
| 3. Claude Code has over half of enterprise AI coding spend | Not checked | It measures coding tools, not helpdesks. I am built by Anthropic, which makes Claude Code, so verify this one independently. |
| 4. Software gross margins fall to 35 % in 3 years | Not checked | Testable with your own data. Your gross margin would fall from 78 % to 35 % only if cost of revenue rose from $1.58M to about $4.7M on today's revenue. |

Two of these claims are about other markets. The fourth is the only one you can measure directly, and your bad-year case already gives 65.6 %.

## 7. What stays scarce (candidates from your facts)

1. **Your integrations and workflow configuration.** Test: count integrations and custom routing rules per customer, then time a migration of one of them. Counts if a rebuild needs more than 15 person-days.
2. **Ten years of resolved tickets as a labelled test set.** Customers own the tickets, so the asset is the evaluation, not the data. Test: score an agent on 200 historical tickets. Counts if it beats the 45 % acceptable line by a wide margin.
3. **Direct channel.** 65 % of new customers come through search and marketplaces. Test: share of new customers arriving direct over 90 days. Counts if it rises above 35 %.

## 8. Tripwires

| Signal | Threshold | Check date | Owner | If crossed |
|---|---|---|---|---|
| Renewals cutting seats by 20 % or more | 10 % of renewals | 2027-03-04 | Founder | Pilot per-agent pricing |
| AI share of a second full migration | Above 70 % and under 4 days | 2027-03-04 | Engineering | Lock-in headroom falls; reprice |
| Share of new customers from search and marketplaces | Above 70 % | 2027-03-04 | Growth | Gatekeeper exposure rising |
| Cost of revenue / revenue | Above 30 % for two months | 2027-01-31 (then monthly) | Finance | Check AI running cost against the 10 % assumption |
| Agent acceptance on a fresh 20-ticket sample | Above 60 % (from 45 %) | 2027-03-04 | Support lead | Seat share rising; move faster on agent pricing |
| Either platform adds routing, SLA or a helpdesk UI | Any one | 2027-03-04 | Founder | Re-score the platform axis |

## 9. Limits

- Heuristic ranking, not investment advice, and not a valuation or price target.
- Scripts not run; hand arithmetic only. Rounding may differ by a few tenths.
- Protection sub-scores and the 9/20 proxy are my estimates.
- Claims 1–4 are unchecked. I did not verify them.
- Open questions: What does the rival's rebuild actually cover? Is 9 of 20 representative across all five customers? What do your large customers say, in writing, about the 14-seat plan? Does opex really stay at $5M in a bad year?
