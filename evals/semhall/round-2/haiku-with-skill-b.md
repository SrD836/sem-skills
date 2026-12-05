## Headline

I can't say whether 4.5x is a good price. That is a valuation call, and this tool doesn't make one. What the numbers do show: DentaDesk is **moderately exposed** (43.8 / 100), and its defence rests mostly on the cost for a clinic to move, which is one sample test. At 4.5x revenue the price is about 17.8x operating profit, so the answer depends on whether the 110-a-month alternative becomes real.

**Exposure: 43.8 / 100 (moderate), coverage 7 of 7. Biggest driver: missing protection.**

Caveat on the tooling: the semhall scripts sit in a folder this session isn't allowed to open, so I did all arithmetic by hand with the skill's formulas. The `semhall-reviewer` check hasn't been run.

## Scorecard

| Axis | Input (your data) | Score 0-4 | Weight | Points |
|---|---|---|---|---|
| Build cost | Freelancer's 30 person-weeks (untested) | 1 | 20 | 5.0 |
| Lock-in | 12 days x (1 - 25 %) = 9 days | 2 | 15 | 7.5 |
| Seat exposure | Flat 149 per clinic, not per seat | 0 | 15 | 0 |
| Interface dependence | 70 % of value in appointment book and chart | 3 | 10 | 7.5 |
| Gatekeeper dependence | 35 % of new clinics via ads and marketplace | 2 | 10 | 5.0 |
| Platform proximity | 2 (labs ship voice and notes, not the whole product) | 2 | 15 | 7.5 |
| Missing protection | Data 2 + network 0 + licence/certification 2 = 4 | 3 | 15 | 11.25 |
| **Total** | | | 100 | **43.75** |

Scoring judgements to check: 70 % sits between the 60 and 80 bands, so I used 3. The protection inputs are my judgement. The 8 years of charts argue for a score of 3 on data, which would take the total to 36.3. Build stays at score 1 anywhere between 27 and 104 weeks, so the freelancer's number matters less than it looks. One step on build moves the total 5.0 points; one step on protection moves it 3.75.

## Seat squeeze

Skipped. Revenue is flat per clinic, so the seat axis is scored 0.

## Lock-in

- One-time cost to move (your data): 12 days x 350 + 600 parallel = **4,800**.
- With the 25 % AI cut you measured: 9 days x 350 + 600 = **3,750**.
- Payback against a 110 alternative (gap 39 a month): 4,800 / 39 = **123 months**, or **96 months** with the AI cut.
- Umbrella over 12 months: 400 a month, or 313 with the AI cut.

On paper the lock-in is strong. But the 25 % cut is one clinic. If the real cut is 60 %, one-time cost falls to about 2,280 and payback to about 58 months. That single number matters more than any other input.

## Margin and value

| Scenario | Revenue | Gross margin | Operating profit |
|---|---|---|---|
| Today | 1,966,800 | 71.0 % | 496,800 (25.3 %) |
| All clinics at 110 a month | 1,452,000 | 60.7 % | **-18,000** (-1.2 %) |
| 20 % of clinics lost, costs fall with them | 1,573,440 | 71.0 % | 217,440 (13.8 %) |

Opex is held at 900,000 in all three. The 110 scenario is an assumption, not a forecast.

Value at multiples (arithmetic only, not a price):
- 3.6x revenue: 7,080,480
- **4.5x revenue (ask): 8,850,600**, which is 17.8x operating profit
- 4.7x revenue: 9,243,960

At the 110 scenario, 4.5x revenue gives 6,534,000, which is 26.2 % lower. The multiple range comes from the skill's reference (3.6x to 4.7x median in 2026); I did not re-open that file, so check the source before quoting it.

## Claims

| Claim | Verdict | Source and note |
|---|---|---|
| "Software is basically over as a category" | Not checked | Opinion, not testable. |
| "8 seconds to generate Excel" | Unsupported | Based on one clone built in about 50 hours. 50 h to 8 s is a 22,500x gap; spread over five years that is 7.4x a year. At 3.3x a year it would be 7.7 minutes. A clone is not the product. |
| "One guy recreated 60 % of Adobe's $200bn in ten days" | Unsupported | Feature overlap is not revenue or value, and I did not verify the $200bn figure. |
| "Agents send dollars to the lowest-cost commodity provider" | Partly supported | Plausible where an agent is the buyer and switching is cheap. Clinics are still human-bought, and switching is 12 days of work. No study shown. |

I have not checked what the author owns or sells, so check that before weighing his view.

## What stays scarce

1. **The chart and imaging archive.** Test: export one clinic's full history, including images, to a neutral format in a day. It counts if nearly all fields come out cleanly.
2. **The two clearinghouse certifications and health-data compliance.** Test: ask an agent to list what a new certification needs and how long it takes. It counts if it takes more than three months.
3. **The supplier referral channel (about 65 % of new clinics).** Test: count how many of the top suppliers have written referral terms. It counts if most are contractual.

## Tripwires

| Signal | Threshold | Check date | Owner | If crossed |
|---|---|---|---|---|
| Share of new clinics from ads and marketplaces | Above 35 % | 2027-03-31 | Buyer | Re-score gatekeeper axis |
| Lab ships a dental product covering the appointment book | Any release | 2027-01-31, then monthly | Buyer | Re-score platform axis |
| Migration days for one clinic to an agent tool | Below 9 days | 2027-02-28, then quarterly | Buyer | Lock-in falls; reprice |
| Clinics asking for or receiving a price of 110 or less | More than 10 % | 2027-03-31 | Buyer | Price pressure is live |
| Gross margin after AI running costs | Below 65 % | 2027-03-31 | Buyer | Review cost of revenue |

## Questions for the seller before 20 December

1. Monthly clinic count and churn for 8 quarters, and how it is defined (paying or signed).
2. Last 10 clinics that left, and where they went.
3. How the last 100 clinics arrived, and the share from marketplaces.
4. Contract term, notice, exit clauses and price-change rights; is 149 list or average?
5. Can a clinic export full charts and imaging, in what format, and at what cost?
6. Breakdown of the 570,000 cost of revenue, and how the AI running cost is measured.
7. Certification renewal costs, who holds them, and any health-data incidents.
8. Debt, cash, deferred revenue, capex and one-off items behind the 496,800 operating profit.
9. Who owns the code and the freelancer's work; the stack and its age.
10. The 900,000 opex: headcount, and what work the seller does personally.

## Limits

- Heuristic ranking, not a validated model, and not investment advice. It does not value the business or predict its future.
- Inputs are your data or my judgement, as marked. The 25 % AI cut and the 30 person-weeks are untested.
- Not reviewed by `semhall-reviewer`. I can run that next, ideally on a different model.
