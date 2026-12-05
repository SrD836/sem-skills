**Exposure: 70.0 / 100 (high), coverage 7 of 7. Four drivers tie for biggest: seats, lock-in, platform and protection (11.25 points each).**

Your business is not dead on these numbers, but it is exposed where it matters most. Today's operating margin is +8.6%, and the bad year you describe takes it to about −18%. The pressure comes from seat cuts, a cheaper lock-in, and a valuation multiple that is above the 2026 public medians in the reference file. I calculated everything by hand with the skill's formulas. The Python scripts did not run, because I did not build the `business.json` input file.

### 2. Scorecard

| Axis | Your input | Score (0 to 4) | Weight | Points |
|---|---|---|---|---|
| Build | Rival's 14 person-weeks (unverified claim); band "up to 26" | 2 | 20 | 10.00 |
| Lock-in | 15 days × (1 − 70 %) = 4.5 days | 3 | 15 | 11.25 |
| Seats | 100 % per-seat × 45 % of tickets agents can handle (9 of 20) = 45 % of revenue | 3 | 15 | 11.25 |
| Interface | 75 % of value through web screens | 3 | 10 | 7.50 |
| Gatekeeper | 65 % of new customers from search and marketplaces | 3 | 10 | 7.50 |
| Platform | Two free bundled agents, shipped as features | 3 | 15 | 11.25 |
| Protection (reversed) | Data 1, network 0, licence or physical 0 = 1 of 9 | 3 | 15 | 11.25 |
| **Total** | | | **100** | **70.00** |

- Band: high (50 to 74.9).
- Sensitivity: each one-step improvement on the four tied axes moves the score by 3.75 points. A one-step improvement on Build moves it by 5.0.
- Two judgement calls: the 45 % seat-time figure uses ticket share as a proxy for seat time, and the Platform score treats the two platforms as "shipped as a feature" rather than "adjacent." If you score Platform at 2, the total drops to 62.5.

### 3. Seat squeeze

- Today: 25 seats × $60 = $1,500 per customer per month.
- After a cut to 14 seats: 14 × $60 = $840, a change of −44 %.
- If half of customers do this: −44 % × 50 % = about −22 % of seat revenue.
- Revenue-neutral agent price: ($1,500 − $840) ÷ 3 agents = **$220 per agent per month**.
- Check this against the customer's own numbers. Their DIY alternative costs $1,200 a month. Seats plus three agents at $1,500 is 25 % above that. Agent pricing only holds if the customer sees the agents as a saving on their own labour, not as a seat by another name.

### 4. Lock-in

| | Today | With AI doing the migration (70 % cut) |
|---|---|---|
| One-time cost to move | 15 × $400 + $2,000 = **$8,000** | 4.5 × $400 + $2,000 = **$3,800** |
| Payback at a $300/month gap ($1,500 − $1,200) | 26.7 months | 12.7 months |
| Umbrella over 12 months | $667 / month | $317 / month |
| Ceiling price before a move pays within 12 months ($1,200 + umbrella) | $1,867 | **$1,517** |

The AI-migration case cuts the umbrella by $350 a month (−52 %). Your $1,500 price sits $17 under that ceiling. The 70 % comes from one sandbox migration, and I kept the $2,000 of parallel running and retraining unchanged. That is the cost the AI does not remove, so the cut may be smaller or larger in practice.

### 5. Margin and value (arithmetic, not a valuation)

Bad-year assumptions: price −10 %, volume −8 %, AI running cost 10 % of new revenue, added on top of existing cost of revenue, opex fixed at $5.0M.

| | Today | Bad year |
|---|---|---|
| Revenue | $7.20M | $5.96M (−17.2 %) |
| Cost of revenue | $1.58M | $2.05M |
| Gross margin | 78.0 % | 65.6 % (−12.4 pts) |
| Operating result | +$0.62M (+8.6 %) | −$1.09M (−18.3 %) |
| Value at your 5× | $36.0M | $29.8M (−17.2 %) |
| Value if the multiple also falls to 3.6× | — | $21.5M (−40.4 % vs today's $36.0M) |

Your 5× sits above every 2026 median in the reference file (3.6× to 4.7×). The multiple is the bigger lever than the revenue.

### 6. Claims

| Claim | Verdict | What the sources show |
|---|---|---|
| 1. Stack Overflow questions fell 99 % | **Holds** | 207,169 a month (March 2014) to 837 (November 2026): a 99.4 % fall. The peak was not checked. This is developer Q&A, not helpdesk demand. |
| 2. Chegg laid off two thirds of staff | **Holds only in part** | 22 % (May 2025), then 45 % (October 2025). Together about half of the end-2024 headcount. The share price fell about 99.5 % from its high, which holds. |
| 3. Claude Code has over half of enterprise AI coding spend | **Unsupported as stated** | Menlo (December 2025) gives Anthropic 54 % of the coding-model market, not Claude Code's share of enterprise spend. Claude Code and Codex together are 70 % of a $34B market, not split. |
| 4. Software gross margins drop to 35 % in three years | **Unsupported** (a forecast) | Today's software margin is 71.7 %. Retail is 33 % to 35 %. AI products target about 50 %. No source forecasts this. |

The author is a co-founder and executive chairman of Tiny, a holding company that owns software businesses, and sells a book. Tiny's Q1 2026 organic growth was −13 %. This does not make the claims wrong; each is checked on its own.

One correction to your framing: the file records Zendesk, a full helpdesk, announcing an "Unlimited" plan on 10 November 2026 with no per-seat charge, from $0.99 per outcome. Intercom prices its agent the same way. Your real competitors are helpdesks moving to outcome pricing, not only the two platforms.

### 7. What stays scarce (tests for the next quarter)

1. **The 10 years of resolved tickets, if you can use them.** Test: export a sample, fine-tune on it, and compare on held-out tickets against a generic model. If the gain is small, the data is not a moat. Count the contracts that give you the right to use it.
2. **Deep workflow integration.** Test: count how many of the top 20 customers rely on your integrations for a daily process. Count how many could replace them in a week.
3. **Compliance or SLA obligations.** Test: list the contracts that require an audit trail, data residency or an SLA. Those are harder to move than a chat answer.

Also run two cheap checks: time one rebuild of your core yourself, to test the rival's 14 weeks; and run a second sandbox migration, to test the 70 %.

### 8. Tripwires (counted from 4 December 2026)

| Signal | Threshold | Check date | Owner | If crossed |
|---|---|---|---|---|
| Seat count at your top 20 customers | Any cut below 20 seats at renewal | 2027-01-31 | You | Draft an agent-price pilot for approval |
| Second migration sandbox, AI share | Above 80 % | 2027-02-28 | You | Recompute lock-in; the umbrella falls below about $250 a month |
| Share of new customers from search and marketplaces | Above 70 % (now 65 %) | 2027-01-31, then monthly | You | Review channel spend |
| Gross margin after AI costs | Below 70 % (now 78 %) | 2027-03-31 | You | Review AI cost per resolved ticket |
| Net revenue retention | Below 100 % (benchmark median 103 %, SaaS Capital, April 2026) | 2027-03-31 | You | Start the seat-to-outcome pricing review |
| Platform or helpdesk competitor pricing | Any new free or per-outcome plan in your segment | 2027-02-28 | You | Rerun the seat squeeze with their price |

### 9. Limits

- This is a heuristic ranking, not a prediction or investment advice. It does not say when, or whether, the business will fail.
- It works only from what you gave. It cannot see your billing, contracts, pipeline or cash.
- Open questions: What share of your revenue is on annual contracts? What does a bad year do to your cash runway? Have the two platforms named a date for a helpdesk seat?
- I cited the reference-file figures from `evidence.md`, which I read directly. Public figures should be rechecked after 90 days.
- Not legal, tax or accounting advice.
