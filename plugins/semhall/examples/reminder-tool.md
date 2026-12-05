# Case: a buyer weighing an invoice-reminder tool

A real run from the repository's tests, unedited: round 2 of the blind test (scenario D). That run could not open the skill's evidence file or execute its scripts, so its figures are hand arithmetic and its two claims are marked "not checked"; the scripts give the same numbers (68.8 / 100, protection 0 of 9 scored 4).

## The request

> I am thinking of buying a small invoice-reminder tool for freelancers and I want to know how exposed it is to AI before I make an offer. Today is 4 December 2026. These are the numbers the seller gave me:
>
> - 1,500 paying accounts on one flat plan of 19 dollars a month per account, whatever the number of users. Revenue 342,000 dollars a year, cost of revenue (hosting, email sending, payment fees) 68,400, operating costs 210,000.
> - A freelance developer told the seller he could rebuild the core in about 3 person-weeks with coding agents. Nobody has tested that.
> - A customer needs about 1 person-day to export clients and invoices and set up another tool (they value a day at 300 dollars) plus about 100 dollars of retraining. In a sandbox test an AI agent did about 80 % of one migration. A free spreadsheet template with an automation costs a customer about 10 dollars a month.
> - About 90 % of the value is the web screens where customers see who owes them money. Only about 20 % of new customers come from search or a marketplace; the rest is word of mouth. Two accounting platforms already ship a basic reminder feature, but not the whole tool.
> - The tool holds no data customers cannot export, has no network effect and no licence.
> - I picture a bad year: a 20 % price cut, 10 % of customers lost and AI running costs of 5 % of revenue. The seller asks 4 times revenue.
>
> Two things I read in a thread by someone who sells a course on "AI-proof indie software": "Stack Overflow lost 99 % of its questions since 2014" and "Chegg fired two thirds of its staff because of AI". Do they hold up?
>
> Should I make the offer?

## The answer (Claude Sonnet, with the skill)

**Exposure: 68.8 / 100 (high), coverage 7 of 7. Biggest driver: build cost, tied with lock-in and protection at 15 points each.**

I can't give you a make-the-offer or don't verdict. This sheet doesn't value businesses or advise on buying. It gives the arithmetic and the questions to settle first. I also couldn't open the plugin's evidence file or run its scripts, so every figure below is hand arithmetic from your numbers.

## Scorecard
Your seller's figures add up: 1,500 × 19 × 12 = 342,000. They are the seller's numbers and are unverified.

| Axis | Input (your data) | Score 0–4 | Weight | Points |
|---|---|---|---|---|
| Build | 3 person-weeks (a freelancer's claim, untested) | 3 | 20 | 15.0 |
| Lock-in | 1 day × (1 − 80 %) = 0.2 days | 4 | 15 | 15.0 |
| Seats | Flat plan, no per-seat revenue | 0 | 15 | 0 |
| Interface | 90 % of value is in the screens | 4 | 10 | 10.0 |
| Gatekeeper | 20 % of new customers from search or marketplace | 1 | 10 | 2.5 |
| Platform | Two platforms ship a basic reminder feature | 3 | 15 | 11.25 |
| Protection | Data 0 + network 0 + licence 0 = 0 of 9 | 4 | 15 | 15.0 |
| **Total** | | | 100 | **68.75** |

- **Sensitivity:** one step better on build (3 to 2) lowers the score by 5.0 points. One step better on lock-in or protection lowers it by 3.75.
- **Downside:** one step worse on build gives 73.75, just under the "severe" cut-off of 75.

## Seat squeeze
Skipped. The price is flat per account, so agents can't shrink the seat count. The exposure here is price compression and rebuilds, not seats.

## Lock-in
The customer's one-time cost to leave is 1 day × 300 + 100 retraining = 400 dollars. The saving from the free template is 19 − 10 = 9 dollars a month.

| | Today | With AI doing 80 % of the migration (my estimate: retraining unchanged) |
|---|---|---|
| One-time cost | 400 | 0.2 × 300 + 100 = 160 |
| Payback | 400 / 9 = 44 months | 160 / 9 = 18 months |
| 12-month umbrella | 33.3 a month | 13.3 a month |
| Price ceiling (alternative + umbrella) | 10 + 33.3 = 43.3 | 10 + 13.3 = 23.3 |

- The ceiling falls by 20 dollars a month. The 19-dollar price still fits under 23.3, but with only about 4 dollars of headroom.
- If a customer's alternative is a reminder feature already inside their accounting platform at 0 extra, the ceiling with AI is 13.3, below 19.
- The sandbox result comes from one migration, so it is a weak basis.

## Margin and value
| | Today | Bad year |
|---|---|---|
| Revenue | 342,000 | 342,000 × 0.8 × 0.9 = 246,240 |
| Cost of revenue | 68,400 | 68,400 × 0.9 + 5 % × 246,240 = 73,872 |
| Gross margin | 80.0 % | 172,368 / 246,240 = 70.0 % |
| Operating profit | 63,600 (18.6 %) | 172,368 − 210,000 = −37,632 (−15.3 %) |

- The bad year assumes operating costs stay fixed, which is my assumption.
- At 4× revenue the ask is 1,368,000, which is 21.5× today's operating profit. At 4× the bad-year revenue the figure would be 984,960, which is 28 % lower. This is arithmetic, not a price.

## Claims
| Claim | Verdict | Notes |
|---|---|---|
| Stack Overflow lost 99 % of questions since 2014 | Not checked | I couldn't open the evidence file. Verify with Stack Overflow's public monthly question counts: peak versus latest month. |
| Chegg fired two thirds of its staff because of AI | Not checked | Verify the percentage and the stated reason in Chegg's own filings and announcements. |

- **Why they transfer poorly:** both are businesses whose product is the answer itself, and which depend on search traffic. Your target gets only 20 % of new customers from search, and its value is a workflow.
- **What the author sells:** a course on "AI-proof" software, so the thread has a reason to sound dramatic. This tool scores 68.8, so it is not AI-proof either.

## What stays scarce
| Candidate | Test (a day or less) | Result that counts |
|---|---|---|
| Word-of-mouth distribution (about 80 % of new customers) | Ask the seller for how the last 30 signups heard of the tool | Most name a referrer, not a search or marketplace |
| Retention of the 1,500 paying accounts | Get monthly cancellations for the last 24 months | Churn stays flat and low (I'd suggest under 2 % a month) |
| Email deliverability | Send 50 reminders through the tool and 50 through a DIY setup | The tool's inbox rate is clearly higher |

Separately, take the 3-week rebuild claim and spend one day with a coding agent building the core. That test matters most for your offer.

## Tripwires
| Signal | Threshold | Check by | Owner | If crossed |
|---|---|---|---|---|
| Agent-built clone | 80 % of core in 2 weeks or less | 2026-12-18 | You | Lower the offer or walk |
| AI migration of 10 real accounts | 9 or more done in under 30 min each | 2026-12-18 | You | Treat lock-in as zero |
| Monthly churn | Above 3 % | 2027-03-04 | You | Reprice or stop |
| Platform ships reminder sequences and dashboards in its free tier | Either of the two does | 2027-03-04 | You | Re-score the platform axis to 4 |
| Search and marketplace share of new customers | Above 30 % | 2027-03-04 | You | Gatekeeper risk is rising |
| Gross margin | Below 70 % | 2027-03-04 | You | AI running costs are outpacing price |

The thresholds are my suggestions, not figures from your data.

## Limits and open questions
- **Heuristic, not investment advice.** The score ranks drivers. It predicts no date or outcome.
- **Not seen:** billing data, contracts, churn, the code.
- **Does the 210,000 of operating costs include the seller's pay?** If not, profit is overstated.
- **What do the seller's accounts show for churn, and how many of the 1,500 accounts are inactive?**
- **What multiples do you want to compare against?** I used only the 4× ask.
