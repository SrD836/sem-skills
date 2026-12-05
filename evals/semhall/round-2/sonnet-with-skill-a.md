Exposure is high, at the edge of severe. Your revenue is 100% per-seat, and your platform and protection scores are the worst of the seven. Your bad year still leaves a 65.6% gross margin, not 35%. It does turn operating profit negative and cuts the value at your multiple by 17%.

Two things before the sheet. The scripts didn't get permission to run, so I did all the arithmetic by hand and the automated checker has not been run. Your numbers do reconcile: 400 × 25 × $60 × 12 = $7.2M.

## 1. Headline
**Exposure: 73.8 / 100 (high), coverage 7 of 7. Biggest driver: protection (15.0 points).** This is 1.2 points under the "severe" line, and several inputs could push it over.

## 2. Scorecard
| Axis | Input (your data) | Score 0-4 | Weight | Points |
|---|---|---|---|---|
| Build cost | 14 person-weeks (rival's claim, untested) | 2 | 20 | 10.0 |
| Lock-in | 15 days × (1 − 70%) = 4.5 days | 3 | 15 | 11.25 |
| Seats | 100% per seat × 45% (9 of 20 tickets) = 45% of revenue | 3 | 15 | 11.25 |
| Interface | 75% of value through screens | 3 | 10 | 7.5 |
| Gatekeeper | 65% of new customers from search and marketplace | 3 | 10 | 7.5 |
| Platform | 3: a free answering agent is shipped as a feature | 3 | 15 | 11.25 |
| Protection | data 0 (customers own and can export it), network 0, licence 0 | 4 | 15 | 15.0 |

Total: 73.75 / 100.

- **Sensitivity:** one step better on build cost lowers the score by 5.0 points. One step better on protection lowers it by 3.75.
- **Build cost can push you over the line:** if a rebuild really takes 8 weeks or less, the build score becomes 3 and the total is 78.75, which is severe.
- **The ticket sample is thin:** 20 tickets from 5 customers puts the true agent share at roughly 26–66% (my estimate). That moves the total between 70.0 and 77.5.

## 3. Seat squeeze
- **One customer, per month:** 25 × $60 = $1,500. At 14 seats it is $840, a change of −44%.
- **If half your customers cut seats:** 200 × $660 × 12 = $1.584M lost. Revenue falls to $5.616M, which is −22%.
- **Three agents to hold revenue flat:** $660 / 3 = $220 per agent per month, 3.7 times a seat.
- **Why $220 is a hard sell:** the customer's alternative costs $1,200, so $840 + 3 × $220 = $1,500 is $300 above it. Free platform agents sit next to you too.
- **A price they might accept (my estimate):** $840 + 3 × A ≤ $1,200 gives A ≤ $120. That still loses 20% per cutting customer, about 10% of total revenue.

## 4. Lock-in
| | Today | With AI cutting 70% of the days |
|---|---|---|
| One-time cost to move | 15 × $400 + $2,000 = $8,000 | 4.5 × $400 + $2,000 = $3,800 |
| Saving per month | $300 | $300 |
| Payback | 26.7 months | 12.7 months |
| Umbrella per month (12-month horizon) | $667 | $317 |
| Most you can charge before a move pays within 12 months | $1,867 | $1,517 |

- **Cushion:** you charge $1,500, so your cushion falls from $367 to $17. Lock-in no longer protects you.
- **Assumption (mine):** the 70% from your sandbox test applies to all 15 days. It covered one customer's data migration only, so the real figure is probably less favourable to you.
- **Offset:** a customer on 14 seats pays $840, below the $1,200 alternative, so seat cuts and switching pressure don't stack on the same customer.

## 5. Margin and value (arithmetic, not a price target)
- **Revenue:** $7.2M × 0.9 × 0.92 = $5.962M.
- **Cost of revenue:** $1.584M × 0.92 = $1.457M, plus AI running cost of 10% × $5.962M = $0.596M. Total $2.053M.
- **Gross margin:** 78.0% falls to 65.6%.
- **Operating result:** +$616k (8.6%) falls to −$1.092M (−18.3%), with operating costs fixed (your assumption).

| Multiple | Value | Change vs $36.0M (5×) |
|---|---|---|
| 5× | $29.8M | −17.2% |
| 4.7× | $28.0M | −22.2% |
| 3.6× | $21.5M | −40.4% |

- **Where the multiples come from:** 3.6× and 4.7× are the public median in 2026 (Clouded Judgement, 6 Feb and 13 Nov 2026). Your 5× is above that range, and private companies are not comparable.
- **Your seat-cut scenario is separate:** the bad-year numbers above don't include it.

## 6. Claims
| Claim | Verdict | Source |
|---|---|---|
| Stack Overflow questions −99% | **Supported** | 207,169 in March 2014 against 837 in November 2026, −99.6% (Stack Exchange API, 4 Dec 2026). It doesn't show why, and it is a free, ad-funded Q&A site, not a paid product. |
| Chegg cut two thirds of staff | **Partly** | 8-K of 21 Oct 2025: 388 people, 45%. With the 248 cut in May 2025, the total is 636 of 1,271, which is 50%. "Two thirds" has no source. |
| Claude Code has over half of enterprise AI coding spend | **Unsupported as worded** | Menlo, Dec 2025: Anthropic 54% of coding-model spend. Menlo, Nov 2026: Claude Code and Codex together 70% of $34B, not split. I'm an Anthropic model, so weigh my reading accordingly. |
| Software gross margins fall to 35% in three years | **Unsupported** | Damodaran, Jan 2026: software 71.7%, internet software 62.6%, specialty retail 35.3%. That is a forecast with no source. Your own bad year gives 65.6%. Reaching 35% would need AI costs near 41% of revenue (my estimate). |

I don't know who wrote the thread or what they sell, so that is not checked.

## 7. What stays scarce
1. **Config and history that don't export cleanly** (rules, macros, audit trail). *Test (a day):* export one customer using only your standard export. It counts if the customer loses a meaningful part of its working setup.
2. **The 11 tickets agents can't handle.** *Test:* classify why each one failed. It counts if 6 or more need permissions, account data or policy that only your product holds.
3. **A channel that isn't a gatekeeper.** *Test:* check your last 20 wins in the CRM. It counts if 8 or more came from referral, partner or direct.

Also, rebuild 80% of your core yourself in one day and time it. That is the one test that settles the rival's 14 weeks.

## 8. Tripwires
| Signal | Threshold | Check date | Owner | If crossed |
|---|---|---|---|---|
| Seats per customer, top 10 accounts | Below 20 average | 2027-03-04 | You | Pilot agent pricing with 5 customers |
| Fresh 20-ticket sample | 12 or more handled acceptably | 2027-01-15 | Support lead | Treat seats as score 4 |
| Sandbox migration re-run | 2.3 days or less | 2027-02-15 | Engineering | Retention offers and longer contracts |
| Net revenue retention | Below 100% (the SaaS Capital median is 103%) | 2027-03-04 | Finance | Renewal calls |
| Share of new customers from search and marketplace | Above 65% | 2027-03-04 | Growth | Build partner and direct channels |
| Platform release notes | Adds routing or ticket history | 2026-12-31, then monthly | Product | Build an integration first |

## 9. Limits
- **Not a validated model:** the weights are Semanalia's design, and the score ranks drivers. It predicts no date or failure.
- **Not investment advice:** the values above are arithmetic, not a price.
- **Not seen:** billing data, contracts, the rival's code, and the thread's author.
- **Open question:** can your customers export their own configuration, rules and audit trail, or only the tickets? That decides the protection score.
- **Review:** I can hand this sheet to the reviewer agent on a different model if you want a second read.
