**I can't answer yes or no. This sheet doesn't value companies, and the data you gave can't settle it.** The arithmetic does say two things. At 4.5x you pay 17.8 years of today's operating profit. If every clinic ended up at the 110-dollar alternative, that profit would fall to about zero. That price-match scenario is what the clinics' real alternative implies, and it matters more than the essay's lines.

## Headline
Exposure: 36.3 / 100 (moderate), coverage 7 of 7. Biggest driver: a three-way tie between lock-in, interface and platform proximity, at 7.5 points each.

## Scorecard
| Axis | Input (your data) | Score 0-4 | Weight | Points |
|---|---|---|---|---|
| Build cost | 30 person-weeks (one freelancer's view) | 1 | 20 | 5.0 |
| Lock-in | 12 days x (1 - 25 %) = 9 days | 2 | 15 | 7.5 |
| Seat exposure | 0 % per-seat revenue (flat per clinic) | 0 | 15 | 0.0 |
| Interface | 70 % of value in appointment book and chart screens | 3 | 10 | 7.5 |
| Gatekeeper | 35 % of new clinics from Google ads and marketplace | 2 | 10 | 5.0 |
| Platform | Labs ship receptionists and note-taking: adjacent | 2 | 15 | 7.5 |
| Missing protection | Data 3 + network 0 + licence/certification 2 = 5 | 1 | 15 | 3.75 |

Total: 5 + 7.5 + 0 + 7.5 + 5 + 7.5 + 3.75 = 36.25. The score ranks what the model depends on. It is not a probability.

- **One-step sensitivity:** Lock-in or platform one step better lowers the score by 3.75 points. The interface axis is worth 2.5 points per step.
- **Weakest inputs:** The 30 weeks is one freelancer's estimate. The 25 % cut is from one clinic. If the build is 26 weeks or less (+5), a lab ships scheduling (+3.75), and the migration cut reaches 60 % (+3.75), the score is 48.75. That is still moderate, just under the 50 line for high.

## Seat squeeze
Skipped. Flat 149 per clinic means fewer front-desk staff doesn't cut revenue. The comparable pressure is the 110 alternative, which is a 26 % price gap (39 a month).

## Lock-in
| | Today | With AI cut (25 %) |
|---|---|---|
| One-time cost to move | 12 x 350 + 600 = 4,800 | 9 x 350 + 600 = 3,750 (parallel run unchanged, my assumption) |
| Payback at 110 | 4,800 / 39 = 123 months | 3,750 / 39 = 96 months |
| Umbrella per month (12-month horizon) | 400 | 312.5 |

- Even a free alternative takes 32 months to pay back today (4,800 / 149) and 25 months with the cut. An existing clinic has little money reason to move.
- **New clinics are the exposed group.** They pay no migration cost and compare 149 with 110 directly. Ask about this.
- Retraining, risk and the 8 years of imaging are not in these costs.

## Margin and value
Assumptions (mine): opex stays at 900,000 and no extra AI running cost.

| Scenario | Revenue | Gross margin | Operating profit |
|---|---|---|---|
| Today | 1,966,800 | 71.0 % | 496,800 |
| Price -10 %, clinics -10 % | 1,593,108 | 67.8 % | 180,108 |
| All clinics at 110 | 1,452,000 | 60.7 % | -18,000 |
| At 110 and 20 % of clinics leave | 1,161,600 | 60.7 % | -194,400 |

Value = revenue x multiple. This is arithmetic, not a price target. The 3.6x to 4.7x range is the public-company median in 2026, which is not a business this size. The 2.0x and 3.0x rows are my illustration.

| Multiple | On today's revenue | 4.5x on stressed revenue |
|---|---|---|
| 2.0x | 3,933,600 | |
| 3.0x | 5,900,400 | |
| 3.6x | 7,080,480 | |
| 4.1x | 8,063,880 | |
| **4.5x (ask)** | **8,850,600** | 7,168,986 (-19 %) / 6,534,000 (-26 %) / 5,227,200 (-41 %) |
| 4.7x | 9,243,960 | |

Your revenue figure checks out: 1,100 x 149 x 12 = 1,966,800.

## Claims
| Claim | Verdict | Source |
|---|---|---|
| "Software is basically over as a category" | Unsupported. It is a prediction. Public multiples fell from 20.0x (Feb 2021) to 4.7x (Nov 2026), yet the top 10 trade above their own history. That fits an uneven change. | Clouded Judgement; Meritech, 2026 |
| Excel clone in 50 hours, "8 seconds" soon | Partly supported. The 50-hour run happened (Berman, 9 Nov 2026, about 11,700 dollars at API prices, not every feature checked). The 8 seconds is a straight line from that one run: 180,000 s / 8 = 22,500x in 5 years, or 7.4x a year. At 3.3x a year the same start ends at 7.7 minutes. | Forward Future 2026; METR measures task length, not run time |
| One person rebuilt 60 % of Adobe in ten days | Partly supported. The ten days, 82,872 stars and 1,152 commits are real. The 60 % belongs to a different clone. The roadmap says about 45 % ready for real work, and a code review scored maintainability 1.6 of 5. | GitHub; PetaPixel, Oct 2026 |
| Agents send dollars to the lowest-cost provider | Unsupported. No source offered, none found. Pricing is moving (hybrid pricing 37 %, per-resolution 0.99), but no study measures agent purchasing. Your buyers are clinics, not agents. | Poyar 2026; vendor pages |

The author co-founded Tiny, a holding company that owns software businesses, and sells a book. Tiny's Q1 2026 organic growth was -13 %. Neither fact makes a claim right or wrong.

## What stays scarce
1. **8 years of charts and imaging.** Export a second clinic and count how much imports cleanly into a rival. Over 5 days of work or lost structure means protective. A clean export in under a day means it isn't.
2. **Two clearinghouse certifications and health-data duties.** Your 110 alternative already buys a claims service, so check whether that part is available off the shelf. Read each clearinghouse's onboarding terms and ask whether certification transfers to you.
3. **Supplier referrals (about 65 % of new clinics).** Call three supplier reps. Contracts or standing arrangements count. Relationships that depend on the seller personally don't transfer.

## Tripwires
| Signal | Threshold | Check date | Owner | If crossed |
|---|---|---|---|---|
| Clinic count | Under 1,050 (from 1,100) | 2027-06-30 | You | Re-run the margin table |
| New clinics from ads/marketplace | Above 50 % (from 35 %) | 2027-06-30 | You | Re-score gatekeeper to 3 |
| Lab ships appointment book plus chart write access | Any shipped release | 2027-01-04, then monthly | You | Platform to 3 (+3.75) |
| Migration test on one clinic | Under 6 days | 2027-03-04, then quarterly | You | Recompute the umbrella |
| Rival with scheduler and claims | At 110 or less, certified | 2027-03-04 | You | Draft a lower tier for approval |
| Gross margin | Under 65 % (from 71.0 %) | 2027-03-04 | You | Review hosting and AI costs |

## Limits
- This is a heuristic, not a validated model, and not investment advice.
- I calculated by hand. The scripts needed approval and did not run.
- I haven't seen billing, contracts, churn or the code.
- The 30 weeks, the 25 % and the 110 alternative each rest on one source.
- Cost of any rebuild by a rival and the seller's cash are not included.

**Questions for the seller before 20 December (16 days):**
1. Monthly clinic counts for 24 to 36 months, churn, and the last 10 clinics that left and where they went.
2. Billing exports showing 149 is actually collected. Any discounts, contract lengths, exit clauses, or clinics that negotiated toward 110?
3. How the last 100 clinics arrived. Are supplier referrals contractual, and do they depend on the seller?
4. What the 900,000 opex contains (founder pay, headcount) and who else knows the code.
5. Do the clearinghouse certifications and health-data duties transfer on a sale? Any incidents, audits or open claims? (Ask a lawyer.)
6. What clinics can export, and the 8-year retention promises.
7. Do clinics already run AI receptionists or note-taking on top of the product? Has anyone asked for an API?
8. Why the 20 December deadline, whether there are other bidders, and whether they'd extend, defer payment or tie part of the price to retention.

I can hand this sheet to the reviewer agent for a second check, on a different model.
