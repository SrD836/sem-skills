# Buyer side: reading an outcome-priced offer

The article is written for founders and investors. A buyer on the other side (a logistics firm, a clinic, a farm cooperative, a retailer) faces the same arithmetic from the other chair. A vendor who sells the service at a price per completed job is offering to carry the capital and the volume risk, and in exchange keeps part of the saving. Whether that is a good trade depends on what the contract says.

## First, three costs on one table

Put the buyer's own numbers next to each other, per completed job:

1. **Do it as today.** The incumbent cost (wages, equipment, space, errors, overtime).
2. **Buy or lease the machine** and run it yourself: run `job_cost.py` with your volume, your wages and your cost of capital. Include the person who supervises and what a failed job costs you.
3. **Pay the fee.** The vendor's price per completed job, plus what you still have to do (handling exceptions, space, access, insurance).

If option 3 is below option 1 and above option 2, you are paying the vendor for carrying capital and operating skill. That can be a fair price. Say what it is worth in a year, then ask whether you could buy the same skill another way.

## What "completed" has to mean

Write the definition into the contract before the price. The vendor and the buyer must be able to count completed jobs from data that both can see.

- What is counted: delivered, accepted by the receiver, within a time window, without damage?
- What is not counted: jobs the buyer cancels, jobs the buyer's own staff finished, jobs redone.
- Who measures: the vendor's system, the buyer's, or a shared log both can audit.
- What happens to a failed job: redone free, refunded, penalized. Who pays for damaged goods.

## Terms to read line by line

| Term | Ask |
|---|---|
| Minimum volume | Do you pay for jobs you did not order? A take-or-pay floor turns a per-job fee into a fixed fee. |
| Price changes | Fixed for how long? Indexed to what? Can the vendor reprice once you depend on it? |
| Service levels | Hours, response times, penalties. Who proves a breach? |
| Interventions | Who steps in when the machine cannot finish a job, and at whose cost? |
| Liability and insurance | Who pays for damage to goods, people or buildings? Is it insured, and for how much? |
| Data | Who owns the data from your operation? Can the vendor use it to improve its machines or to serve your competitors? |
| Step-in and exit | If the vendor fails or leaves, can you keep the machines running? What notice, what cost? |
| End of term | Do the machines transfer to you, return to the vendor or stay in your building? At what price? |
| Lock-in | What would it cost to switch after three years? |
| Exclusivity | Are you barred from other vendors or from doing the job yourself? |

None of this is legal advice. The terms differ by country and sector; have a lawyer read the contract before signing it.

## Questions about the vendor

- What does the vendor sell besides the service? A maker that runs service jobs also sells its robots to others; its incentives are not the same as an operator's.
- How many sites does it run today, and how long has the oldest one been running? The article's own warning is that adding sites faster than autonomy improves leads to failure; ask for the per-site numbers the vendor tracks (cost per completed job, utilization, intervention rate, customer retention).
- What happens to your jobs if the vendor runs out of capital? Running a fleet is a business of its own; GM stopped funding its robotaxi unit after spending more than 10 billion dollars (E12).
- Who are the vendor's investors, and what do they sell? Articles that argue for a model are often written by people who back it (the article this skill comes from says so, E13).

## Output for the user

1. The three-column table (as today, own machine, fee).
2. The definition of "completed job" you would want, in two lines.
3. Three specific changes to ask for, ranked by money at stake.
4. What you could not check, and who could check it.
5. Accept, negotiate or decline, and the number that would flip your answer.
