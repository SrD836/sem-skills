**Exposure: 68.75 / 100 (high), coverage 7 of 7. Biggest drivers (tied at 15 points each): build cost, lock-in, and protection.**

I can't say whether to make the offer. That is your decision, and this is a heuristic, not investment advice. The numbers do show that the 4x ask rests on two claims nobody has tested: the 3-week rebuild and the cheap migration. The scripts did not run because the shell needed an approval I could not get, so all arithmetic below is by hand using the skill's formulas.

## Scorecard

| Axis | Input (your data) | Score 0–4 | Weight | Points |
|---|---|---|---|---|
| Build | 3 person-weeks, the seller's untested claim (bucket "up to 8") | 3 | 20 | 15.00 |
| Lock-in | 1 person-day x (1 − 0.80) = 0.2 days | 4 | 15 | 15.00 |
| Seats | Flat plan, no per-seat revenue | 0 | 15 | 0.00 |
| Interface | About 90 % of value in web screens | 4 | 10 | 10.00 |
| Gatekeeper | 20 % of new customers from search or marketplaces (bucket 10–29) | 1 | 10 | 2.50 |
| Platform | Two accounting platforms ship a basic reminder, not the whole tool | 3 | 15 | 11.25 |
| Protection | 0 data + 0 network + 0 licence = 0 of 9 | 4 | 15 | 15.00 |
| **Total** | | | 100 | **68.75** |

Sensitivity: if a real rebuild takes more than 8 person-weeks, build drops to score 2 (−5.00, total 63.75). If you can name one protection point, the total falls to 65.00.

## Seat squeeze

Skipped. The plan is flat, so no revenue is per seat.

## Lock-in

| | Today | With AI doing 80 % of the migration |
|---|---|---|
| One-time cost to the customer | 1 day x $300 + $100 = $400 | 0.2 x $300 + $100 = $160 |
| 12-month umbrella ($/month) | 400 / 12 = $33.33 | 160 / 12 = $13.33 |
| Price ceiling before a move pays within 12 months (alternative $10 + umbrella) | $43.33 | $23.33 |
| Headroom above your $19 price | $24.33 | $4.33 (down 82 %) |

Payback against the $10 template: 44 months today, 18 months with AI. If the customer's real alternative is free accounting-platform reminders, the umbrella is already below $19 once AI does the migration. That alternative is weaker than the free reminder suggests, because it lacks the full tool.

## Margin and value

| | Today | Bad year |
|---|---|---|
| Revenue | 342,000 | 246,240 (x 0.80 x 0.90) |
| Cost of revenue | 68,400 | 73,872 (61,560 volume + 12,312 AI at 5 %) |
| Gross margin | 80.0 % | 70.0 % |
| Opex (I assumed fixed) | 210,000 | 210,000 |
| Operating profit | 63,600 (18.6 %) | −37,632 (−15.3 %) |

The 4x ask is $1,368,000, which is 21.5 times today's operating profit. At 4x the bad-year revenue it is $984,960, 28 % below the ask. As public-company reference points, the evidence file gives median EV/revenue of 3.6x to 4.7x in 2026, which would put bad-year revenue at $886k to $1.16M. These are arithmetic, not a valuation.

## Claims

- **"Stack Overflow lost 99 % of its questions since 2014": holds on the figure, not on the cause.** The Stack Exchange API on 4 Dec 2026 gives 207,169 questions in March 2014 and 837 in November 2026, a 99.4–99.6 % drop. Whether March 2014 was the all-time peak was not checked. The sources here do not show why it fell, and the decline began years before chatbots.
- **"Chegg fired two thirds of its staff because of AI": does not hold.** The SEC filings show 22 % cut in May 2025 and 45 % in October 2025, about half of end-2024 headcount. No source supports two thirds. The AI cause was not checked beyond the filings.
- **The source.** Both lines are from Andrew Wilkinson's essay, which the course thread repeats. He is co-founder and executive chairman of Tiny, a holding company that owns software businesses, and sells a book. Tiny's Q1 2026 organic growth was −13 %. Neither fact makes a claim right or wrong.

## What stays scarce

None of the three seller-stated assets (data, network, licence) is scarce here. Three candidates to test:

1. **Payment collection through the tool.** Test: share of invoices paid via the tool's pay links over 12 months. Counts if it is high enough that customers would not rebuild that flow themselves.
2. **Referral base (80 % of new customers).** Test: 12-month retention of referred versus search-acquired cohorts. Counts if referred customers churn no more than the current base.
3. **Freelancer trust.** Test: ask a sample of referring customers why they recommend it. Counts only if the answers name something a copy cannot reproduce.

## Tripwires (counted from 4 Dec 2026)

| Signal | Threshold | Check date | Owner | Action if crossed |
|---|---|---|---|---|
| One-day rebuild of the core invoice-reminder path with agents | Over 8 person-weeks | 2026-12-11 | Your engineer | Re-score build (−5) |
| Sandbox migration of a real customer export | AI completes under 50 % | 2026-12-18 | Your team | Re-score lock-in, re-run umbrella |
| Paying accounts | Below 1,425 (−5 %) | 2027-03-31 | Seller's billing export | Re-run the bad-year case |
| Price-cut or downgrade-to-template requests | Over 10 % of renewals | 2027-03-31 | Seller's support log | Re-check price headroom |
| Accounting platform ships payment or client-portal reminders | Any announcement | 2027-01-31 | Your analyst | Re-score platform (+3.75) |

## Limits

- Built from what you gave me. I did not see billing data, contracts, the customer base's age mix, or the seller's code.
- Your 3-week rebuild figure is untested. The closest public case, a broad clone, reached about 45 % "ready for real work" with 1,100–1,800 hours still to beta. A narrow invoice core is easier, but this is not proof.
- Your date: you wrote 4 Dec 2026, and the environment shows 5 Dec. I used 4 Dec.
- Not investment, legal, tax or accounting advice. The score ranks what the business depends on; it does not predict failure.

**Open questions:** What do customers actually pay for in the screens? What share of accounts were added by search in the last 12 months? What did the rebuild developer actually build for the 3 weeks?
