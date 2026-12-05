## Headline

**I can't give a yes or no on 4.5x.** That is a valuation call, and this audit doesn't value companies. What the numbers do show:

- Exposure: **40 / 100 (moderate), coverage 7 of 7.** The drivers are tied: lock-in, interface dependence, platform proximity and protection each contribute 7.5 points.
- 4.5x revenue ($8.85M) is about **17.8x this year's operating profit** ($496,800).
- Operating profit reaches zero at about **$111 per clinic per month** with costs held flat. Your agent-built alternative is $110. So the price depends on the 1,100 clinics staying at $149.
- You have 16 days to the seller's deadline. The open questions below should come first.

I did not run the Python scripts: the shell command needed approval and was not run. The arithmetic below is by hand, using the skill's formulas.

## Scorecard

| Axis | Input (your data unless noted) | Score 0-4 | Weight | Points |
|---|---|---|---|---|
| Build cost | 30 engineer-weeks (freelancer) | 1 | 20 | 5.0 |
| Lock-in | 12 days x (1 - 25 %) = 9 days | 2 | 15 | 7.5 |
| Seat exposure | 0 % of revenue per seat (flat per clinic) | 0 | 15 | 0.0 |
| Interface | 70 % of value on screens (between the 60 and 80 cut-offs, scored 3) | 3 | 10 | 7.5 |
| Gatekeeper | 35 % of new clinics via search and marketplace | 2 | 10 | 5.0 |
| Platform proximity | 2 (my judgment: labs ship voice and notes, not the whole product) | 2 | 15 | 7.5 |
| Protection (reversed) | data 2 + network 0 + licence 2 = 4 of 9 (my judgment) | 2 | 15 | 7.5 |

**Total: 40.0 / 100, moderate.** One step on an axis moves the score by weight / 4: build 5.0, lock-in, platform and protection 3.75 each, interface and gatekeeper 2.5 each.

## Seat squeeze

Not applicable: revenue is a flat fee per clinic, not per seat. Seat-based AI pressure is the threat this business does not face. The risk is a price cut to the $110 alternative, which is -26 % (39 / 149).

## Lock-in

| | Today | With AI cut (25 %) |
|---|---|---|
| One-time cost to move (12 or 9 days x $350 + $600 parallel) | $4,800 | $3,750 |
| Payback vs $110 alternative | 123 months | 96 months |
| Umbrella per month (one-time / 12) | $400 | $312.50 |

The umbrella is a ceiling under the skill's formula, not a forecast. It says a clinic would tolerate roughly $510 a month before moving pays back within a year. The AI cut is one test on one clinic. Until it is tested on more clinics, the $400 figure stands.

## Margin and value

- **Gross margin 71.0 %** ($1,396,800 / $1,966,800). Damodaran's system and application software average is 71.72 % (January 2026), so this is in line with the sector.
- **Operating margin 25.3 %** ($496,800), with opex fixed at $900,000.

Value at other multiples (revenue x multiple, arithmetic only, not a price target):

| Multiple | Reference | Value | vs 4.5x |
|---|---|---|---|
| 3.6x | Median 6 Feb 2026; Meritech 29 May 2026 | $7,080,480 | -20.0 % |
| 4.1x | 10-year low, 30 Jan 2026 | $8,063,880 | -8.9 % |
| 4.5x | Your price | $8,850,600 | 0 |
| 4.7x | Median 13 Nov 2026 | $9,243,960 | +4.4 % |

The public medians are EV / next-12-month revenue for listed companies. Your 4.5x is on trailing revenue for a private business. They are not directly comparable.

**Stress (my assumptions):**
- A 25 % price cut plus 10 % clinic loss, with opex fixed: revenue $1.33M, cost of revenue $513,000, operating loss about **-$85,000** (-6.4 %). At 4.5x that revenue is $5.97M, -32.5 %.
- A cut to $110 with no clinic loss: operating loss about **-$18,000**.

## Claims

| Essay line | Verdict | Source and year |
|---|---|---|
| "Software is basically over as a category" | Unsupported: a prediction | No evidence offered. Public multiples fell from 20.0x (Feb 2021) to 4.7x (Nov 2026), but the top 10 trade above their own history |
| "8 seconds to generate Excel" | Partly: one run, not the endpoint | About 50 hours, about $11,700 at API prices; the author says he did not verify every feature. From 50 hours to 8 seconds in 5 years is 22,500x, about 7.4x a year, drawn from one run. At 3.3x a year it ends at about 7.7 minutes |
| "One guy recreated 60 % of Adobe's $200B empire in ten days" | Partly | Adobe was $195.66B at end-2024 and $84.77B on 3 Dec 2026. The 60 % is WordCraft's figure; the PhotoCraft roadmap says about 45 % ready for real work |
| "Ruthlessly rational agents buy the lowest-cost commodity" | Not checked as a general law | Pricing is moving to outcomes (Intercom at $0.99 per resolution; hybrid pricing at 37 % of B2B firms). No measure of what buyers choose. Your 12-day switching cost is the relevant test |

**The author:** Andrew Wilkinson co-founded and chairs Tiny, which owns and runs software businesses, and he wrote a book. Tiny's Q1 2026 organic growth was -13 %. He gains from attention, and his holding company is exposed to his own thesis. Neither fact makes a claim right or wrong.

## What stays scarce

1. **Eight years of patient charts and imaging held per clinic.** Test: time a full export of one clinic's chart and imaging to a standard format. Over two days of work means the switching cost holds.
2. **Two clearinghouse certifications and health-data compliance.** Test: check whether the certifications transfer on a change of control. If they must be re-applied, they count as a barrier.
3. **Clinic-level switching cost.** Test: ask five clinics what they would pay to keep current workflows, and how long a move would take. The result that counts is a move taking more than about 9 person-days.

## Tripwires

Dates count from 4 Dec 2026. Thresholds marked "my estimate" are not from the data room.

| Signal | Threshold | Check date | Owner | If crossed |
|---|---|---|---|---|
| Clinic churn per month | Above 1.5 % (my estimate) | 2027-03-31 | Buyer | Re-run exposure with the churn figure |
| Competing price quoted to a clinic | At or below $110 per month | Monthly, first 2027-01-31 | Buyer | Re-run lock-in and break-even |
| New clinics from gatekeepers | Above 35 % of new clinics | 2027-06-30 | Buyer | Raise the gatekeeper score |
| Lab or platform ships the scheduling plus charting plus claims bundle | Any release | Monthly release-note review, first 2027-01-31 | Buyer | Raise platform proximity to 3 |
| Migration cost per clinic (one-time) | Below $2,500 (my estimate) | 2027-03-31 | Buyer | Lock-in falls; re-run |
| Gross margin | Below 65 % (my estimate) | Monthly, first 2027-01-31 | Buyer | Revisit cost of revenue and AI running costs |

## Limits

- Heuristic, not a validated model. Not investment advice. This sheet does not value the business or give a price.
- The inputs are the seller's and yours. Nothing was verified against billing, contracts or clearinghouse terms.
- The scripts did not run. Re-run them before relying on the scores.
- The reviewer agent has not checked this sheet.
- The 4.5x figure is on trailing revenue; the public medians are forward-looking. Your buyer return requirement, debt, and any owner salary inside opex are not in the data room.

**Open questions for the seller before 20 Dec, in priority order:**
1. Monthly clinic count and churn over eight quarters, with the reasons for the last 100 cancellations and where those clinics went.
2. Revenue by month, price history and discounting.
3. The opex breakdown: headcount, owner salary, contractors, capitalised development.
4. The cost-of-revenue breakdown and the clearinghouse contract terms, including change-of-control clauses.
5. Patient-data ownership, export rights, and the clinic data-processing agreements. Any breaches or regulator contact.
6. Clinic contract terms: length, notice, renewal dates, change-of-control consent.
7. The acquisition channels: cost per new clinic, marketplace fees, and the trend.
8. Who maintains the code, and how much depends on one engineer.
9. Why the seller is selling now, and whether any clinic has been quoted a lower price.

**Practical point:** with 16 days, the seller's deadline is tight for this diligence. Ask for the churn data and the opex breakdown first. If the price is still under discussion after that, price against the post-stress operating profit rather than current profit, or tie part of the price to 2027 clinic retention. Those are negotiation options, not a recommendation to buy.
