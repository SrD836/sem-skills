## Headline
Exposure: 70.0 / 100 (high), coverage 7 of 7. Biggest driver: four axes tie at 11.25 points each (lock-in, seat exposure, platform proximity, missing protection).

Your numbers add up: 400 × 25 × $60 × 12 = $7.2M. Operating profit today is $616,000 (8.6%). That is a thin base for any shock, so the margin section matters more than the score.

## Scorecard
| Axis | Input (your data unless marked) | Score 0-4 | Weight | Points |
|---|---|---|---|---|
| Build cost | 14 person-weeks (rival's claim, unproven) | 2 | 20 | 10.0 |
| Lock-in | 15 days × (1 − 70 %) = 4.5 days | 3 | 15 | 11.25 |
| Seat exposure | 100 % per seat × 45 % of tickets (9 of 20) = 45 % of revenue | 3 | 15 | 11.25 |
| Interface | 75 % of value through screens | 3 | 10 | 7.5 |
| Gatekeeper | 65 % from search and marketplace | 3 | 10 | 7.5 |
| Platform | free ticket-answering agent shipped by two platforms (my reading: 3) | 3 | 15 | 11.25 |
| Protection | data 1 + network 0 + licence 0 = 1 (my estimate) | 3 | 15 | 11.25 |

**Total = 70.0 / 100.**

- **Sensitivity:** one step better on platform or seats removes 3.75 points. One step on build removes 5, because it has the heaviest weight.
- **Uncertain inputs:** 9 of 20 tickets from five customers is a thin sample. A rough 95 % interval is 26 % to 66 %, so the seat score could be 2 to 4. Scoring platform as 2 instead of 3 also lowers the total.
- **Range:** 62.5 to 73.8, all in the high band.
- **Rival's 14 weeks:** if the real figure for work customers would accept were 8 weeks or fewer, build scores 3 and the total reaches 75.0, which is severe. This is your biggest unknown.

## Seat squeeze
- Per customer: 25 × $60 = $1,500 a month. At 14 seats it is $840, a change of −44 %.
- If all 400 customers cut: $7.2M becomes $4.03M a year.
- If half do: 200 × $660 × 12 = $1.58M lost, so revenue is $5.62M (−22 %).
- **Three agents instead of the cut seats:** ($1,500 − $840) / 3 = $220 per agent per month holds revenue flat.
- **Will customers pay it?** Published peers price by outcome. Intercom Fin charges $0.99 per resolution and Zendesk announced "Unlimited" on 10 Nov 2026 from $0.99 per outcome (vendor pages, 2026). At $0.99, $220 a month equals about 222 resolutions. Your customers will compare against that, and against free bundled agents.

## Lock-in
The customer pays $1,500 a month. The AI-built tool plus part-time admin costs $1,200, so they save $300 a month by leaving.

| | Today | With AI cutting 70 % of days |
|---|---|---|
| One-time cost | 15 × $400 + $2,000 = $8,000 | 4.5 × $400 + $2,000 = $3,800 |
| Payback | 26.7 months | 12.7 months |
| Umbrella (12 months) | $667 a month | $317 a month |
| Highest price before a move pays within 12 months | $1,867 | $1,517 |

- The umbrella falls by $350 a month (−52 %). Your $1,500 price now sits $17 under the ceiling.
- A 10 % price cut to $1,350 would stretch payback to 25 months, so price cuts and AI migration pull in opposite directions.
- One caveat: I applied the 70 % to all 15 days, but the sandbox showed 70 % of the data migration only. At a 50 % cut the ceiling is $1,617.

## Margin and value
Bad year: price −10 %, volume −8 %, AI running cost 10 % of revenue, opex fixed at $5.0M (your assumption).

- **Revenue:** $7.2M × 0.9 × 0.92 = $5,961,600.
- **Cost of revenue:** $1,584,000 × 0.92 + 10 % × $5,961,600 = $2,053,440.
- **Gross margin:** 78.0 % falls to 65.6 %.
- **Operating result:** +$616,000 (8.6 %) becomes −$1,091,840 (−18.3 %).
- **Combined with half your customers cutting seats (my estimate):** revenue $4.65M, gross margin about 58.7 %, operating loss about $2.3M.

| Multiple | Value on shocked revenue | Against $36.0M today (5x $7.2M) |
|---|---|---|
| 5.0x (yours) | $29.8M | −17.2 % |
| 4.7x | $28.0M | −22.2 % |
| 3.6x | $21.5M | −40.4 % |

The 3.6x to 4.7x range is the public software median in 2026 (Clouded Judgement). Your 5x is above it, and private companies trade differently. This is arithmetic, not a price target.

## Claims
| Claim | Verdict | Source and year |
|---|---|---|
| Stack Overflow questions down 99 % | Supported | 207,169 questions in Mar 2014 against 837 in Nov 2026 (−99.6 %), Stack Exchange API, 2026. It shows no cause. Public Q&A is the closest substitute for a chatbot, while your tickets are private and customer-specific. |
| Chegg laid off two thirds | Partly | 8-K of Oct 2025: 388 staff, 45 %. With the May 2025 cut of 248, the total is about 636 of 1,271 (50 %). No source for two thirds. |
| Claude Code over half of enterprise AI coding spend | Partly | Menlo Ventures, Dec 2025: Anthropic 54 % of the coding-model market. Menlo, Nov 2026: Claude Code and Codex together are 70 %, not split. |
| Software gross margins fall to 35 % in three years | Unsupported as a forecast | Damodaran, Jan 2026: application software 71.7 %, specialty retail 35.3 %. "E-commerce" is not in that table. Poyar's 2026 survey puts AI products at about 50 % target margin. For you, 35 % would need AI costs near 41 % of revenue, not your 10 %. |

You didn't say who wrote the thread, so I can't say what they own or sell.

## What stays scarce
1. **Structured ticket history.** Customers own the data but you hold it linked to workflows. Test (one day): export and import one customer's history into a sandbox rival. It counts if more than 30 % of links or fields are lost.
2. **Accountability.** Uptime, audit trail and data-protection responsibility. Test: ask 10 customers who they would hold responsible for an agent's wrong answer. It counts if 6 or more say you.
3. **Direct relationships.** 35 % of wins do not come from gatekeepers. Test: classify the last 100 wins by source. It counts if 35 % or more are referrals, outbound or direct.

Until one of these passes, protection stays at score 3.

## Tripwires
| Signal | Threshold | Check date | Owner | If crossed |
|---|---|---|---|---|
| Average seats per customer | 22 or below (25 today) | 2027-03-04 | Founder | Draft $220-per-agent pricing for the top 20 accounts |
| Net revenue retention | under 100 % (median 103 %, SaaS Capital 2026) | 2027-03-04 | Founder | Run seat-cut interviews with 10 customers |
| Platform agents ship inbox, routing or history | any one shipped | 2026-12-31, then monthly | Product lead | Platform score to 4 (+3.75 points); review pricing |
| Share of new customers from gatekeepers | over 75 % | 2027-03-04 | Marketing lead | Start a direct-channel test |
| Sandbox migration repeat | 3 days or fewer | 2027-01-31 | Engineering lead | Umbrella gone; shift to retention work |
| Gross margin after AI running costs | under 70 % | 2027-01-05, then monthly | Finance | Review AI usage and pricing |

## Limits
- This is a heuristic with weights I chose, not a validated model. It is not investment advice and gives no price target or date for any outcome.
- I did the arithmetic by hand because the calculation scripts were not approved to run. The final sheet was not run through the format checker.
- I did not see your billing, contracts or the rival's code.
- Open questions:
  - What exactly does the rival's 14 weeks cover? Ask a customer who has seen it.
  - Do you want a larger ticket sample, 60 tickets from 15 customers?
  - What share of revenue comes from your top 20 accounts?
  - Does the 70 % migration cut cover all 15 days?
- Your own estimates are probably read a little kindly. The reviewer agent can check this sheet on another model if you want that.
