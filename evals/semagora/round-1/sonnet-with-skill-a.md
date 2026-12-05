**Mode: 1, then 2 and 3, finishing with the decision memo.** I couldn't open the skill's scripts or evidence file, and my sandbox blocked running code. All figures below are my own hand calculation, so please have someone re-add them before the board meeting. I did not run the reviewer pass.

## Terms
- **Completed clean:** one 2,000 m2 floor cleaned to the building manager's standard, with no redo or complaint.
- **Throughput-constrained:** a business where extra output finds a buyer. Yours isn't. Each floor needs one clean a night and budgets are fixed.
- **Tool model:** you lease or sell robots and the contractor keeps the customer. **Operate model:** you clean the floors and bill the building.

## Where the thesis stands
The article's most important test is whether extra output sells. Here it scores 0, because nobody buys more cleans. So running the service earns you cost savings and no new revenue. That doesn't make operating wrong. The savings are large, as the numbers below show. But "the big companies will run the service" can't settle this, and the numbers have to. The skill's notes also say the article's author is a venture investor whose fund backs a company built that way. That isn't a reason to dismiss it, but it is a reason to test the claim rather than repeat it.

## Numbers (my calculation)
**Robot cost per year.** The annuity factor is 3.791, so capital is 55,000 / 3.791 = 14,509 a year.

| Item (per robot-year) | Amount |
|---|---|
| Capital charge | 14,509 |
| Maintenance (8%) and insurance (2%) | 5,500 |
| Consumables (5 × 300) | 1,500 |
| Interventions (24 cleans × 20 min × 35/h) | 280 |
| Technician share at 8 robots per technician | 7,500 |
| **Total** | **29,289, or 97.6 per clean** |

- **Incumbent cost:** 168 per clean. The robot saves about 70 per clean (21,100 a year), and that is all the value there is to share.
- **Technician utilisation:** at 12 robots you need 2 technicians, so 106 per clean. At 5 robots with 1 technician it is 112.6 per clean.

**Operate.** I assumed a price of 195 per clean. You didn't give one, and it must sit below the 215 contractors charge.
- **12 robots built, 5 floors signed:** −16,500 a year. Seven idle robots cost about 109,000 a year in capital and insurance alone.
- **Break-even:** 6 floors with 12 robots built.
- **5 robots built for the 5 floors:** about +123,600 a year.
- **12 floors filled:** about +320,500 a year.
- **Price sensitivity:** at 185 the 12-robot, 5-floor case loses 31,500. At 205 it roughly breaks even.

**Lease at 18,000.**
- **Contractor's side:** the contractor bears maintenance and insurance, so its robot cost before the lease is 14,780 a year. The lease then saves it 17,600 a year, about 59 per clean. Your split of the 35,600 pool is roughly even.
- **If the contractor pays maintenance and insurance:** you keep 3,491 per robot-year (about a 19% return on 55,000, if every robot stays on rent for 5 years).
- **If you pay maintenance and insurance:** you lose 2,009 per robot-year. The break-even lease on that basis is 20,009.
- **Weak spot:** a contractor with 2 robots carries a whole technician, which erodes its saving. Adoption is unproven.

**Reading the two together.** A full robot earns about 29,200 a year operated (at price 195) against about 3,500 leased, roughly 8 times more. But operating carries all the volume risk and ~660,000 of capital, and my figures leave out sales, back-office, backup cover when a robot is down, and damage liability.

## Decision memo
```
DECISION: hybrid. Operate a small fleet built only against signed floors; keep leasing as the fallback.   Confidence: low-medium, because the price, volume and overheads are untested.
JOB: one nightly clean of one 2,000 m2 floor, accepted by the building manager, no redo.
NUMBERS: cost 97.6 per clean at 8 robots per technician (capital 48.4, running 49.3); incumbent 168; saving about 70; with 12 robots and 5 floors the cost is 106 per clean before idle robots.
         Break-even is 6 floors with 12 robots built, or 100% of whatever you build.
MODELS (per year; price 195 assumed):
  Lease 18,000: +3,491 per robot (net lease), no volume risk, contractor keeps the customer
  Operate, 5 built/5 floors: +123,600; 12 built/5 floors: -16,500; 12 floors: +320,500
  Capital at risk: operate 55,000 per robot built; lease the same, but it is spread across contractors
INPUT LABELS: sourced/user-supplied: all costs, 5 LOIs, 8% interventions, 18,000 lease.
              assumption: price 195, m+i on all robots built, no overhead, 100% uptime, lease paid on time, maintenance and insurance split.
WHAT WOULD CHANGE THIS: fewer than 6 signed floors; price under 185; intervention rate well above 8%; a contractor lease price you can only get below 20,000 gross.
NOT CHECKED: the article's claims, overhead, uptime, the quality of the LOIs, contractor appetite, liability and key-holding terms.
NEXT STEP: this week, hold the purchase of robots 6 to 12, and ask the 5 LOI buildings for priced 3-year contracts. In parallel, ask 2 contractors for a lease term sheet at 20,000 to 25,000 a year.
```

## What to do first
1. **Don't build 12 robots on 5 letters of intent.** Build 5, maybe 6. The 7 extra robots turn a profit of about +123,600 into a loss of about −16,500.
2. **Turn the letters into priced contracts.** Test the price at 185, 195 and 205 and aim for a 3-year term. Letters of intent bind nobody, and the 20 unsigned pipeline floors are not volume you can plan on.
3. **Measure the 8% intervention rate and technician load** on the first 5 floors for 4 weeks. If they hold, add floors in small steps, and write the expansion thresholds down before you read the data.
4. **Reprice the lease.** At 18,000 it only works if the contractor pays maintenance and insurance. Find out whether contractors would pay a higher gross lease before treating it as your fallback.

I'm giving you a reading of the numbers, not investment advice. The lease terms, liability and insurance should go to a lawyer before you sign anything.
