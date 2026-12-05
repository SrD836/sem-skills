I've written the analysis, but the independent check of the numbers is still running. I'll flag anything it changes when it returns. The calculations below are my hand arithmetic, not script output.

**Mode:** 4 (buyer review), with the robot-cell option costed as Mode 2 and the three options compared as Mode 3.

**Job:** one pallet scanned in and scanned out within 90 minutes, as recorded by the vendor's system. This is the vendor's definition, not yours, and it is the first gap to close.

## Cost per pallet

At 600,000 pallets/year, unless noted:

| Option | Per pallet | Annual | Notes |
|---|---|---|---|
| Status quo | 3.60 | 2.16M | Assumed flat; labelled assumption |
| Vendor offer, year 1 | 2.90 | 1.74M | Rises 4%/yr: 3.02, 3.14, 3.26, 3.39 by year 5 |
| Self-buy, 10 cells | 1.35 | 0.81M | Includes 380k capital charge (7 yrs at 10%) |

Self-buy is 1.35 only if the cells run at full volume with the costs you listed. Those costs are the optimistic part, as discussed below.

**Volume sensitivity (per pallet actually moved):**

| Volume | Status quo | Vendor | Self-buy |
|---|---|---|---|
| 600k | 3.60 | 2.90 | 1.35 |
| 400k | 3.60 | 2.90 | 1.92 |
| 300k | 3.60 | **3.87** (pays for 400k floor) | 2.50 |
| 200k | 3.60 | **5.80** | 3.65 |

Self-buy beats status quo above about 203k pallets/year. The vendor's take-or-pay floor makes it worse than today if volume falls below about 400k pallets/year, which is the real volume-risk point.

**5-year present value at 10%:** status quo 8.19M, vendor 7.09M, self-buy 3.48M. The self-buy figure gives no credit for years 6–7 of the robots' life, so it understates that option. Its 1.85M capital is counted in full, with no salvage.

## What the vendor's price really buys

Self-buy costs 1.35 per pallet. The vendor charges 2.90. The 1.55 gap, about 0.93M/year, pays for the vendor to take the capital, the operating risk, and the ramp-up. For the vendor to be cheaper on cost alone, your real all-in cost of running the cells would have to reach 2.90 per pallet, roughly 0.93M/year more than the modelled costs. You have never run robots, so that gap is the central question.

## Is 2.90 comparable with 3.60?

Not yet. Today's 3.60 is all-in. Confirm whether 2.90 is also all-in, or whether you still pay your own labour for receiving and dispatch. If you do, the real vendor price is higher.

## Terms to change before signing

1. **Definition of "completed."** Clock start and stop should be timestamps from your own WMS, or jointly audited. Exclude delays caused by your trucks, appointments or customers. Otherwise the vendor controls what it is paid for.
2. **Failed pallets.** Say who handles them and what you pay. If you handle them at 3.60, the blended cost stays at or below today's cost, but only if you have kept the capacity to do so.
3. **Take-or-pay floor.** Lower it to about 300k, or phase it in during ramp-up. As written, the floor makes the deal worse than today at 300k pallets.
4. **Price escalator.** Cap it at 2–3% or tie it to a published index, not a fixed 4%.
5. **Data.** You own your operational data, and the vendor gets a licence to use it. Ask whether the vendor uses your data to serve competitors, since it sells to other warehouses.
6. **Exclusivity.** Narrow it to the automated process only, with a carve-out for other vendors on other docks and for your own future options.
7. **Damage.** The vendor's 5,000 per incident cap is likely well below the value of a loaded pallet. Require cargo liability at your declared value, or keep your own cover.
8. **Exit.** Reduce the 6-month fee, or drop it after year 2. Require data handover and vendor-funded machine removal at exit, and performance-based service credits.

## Recommendation

**Do not sign the offer as written.** It is cheaper than today at full volume, but it locks you into take-or-pay, data loss and exclusivity while you have no robot operating experience, and the 90-minute clock is set by the vendor.

**Negotiate, and pilot first.** Propose one or two cells on a 6–12 month service-and-fee contract, with the changes above. That tests your real per-pallet cost before you commit 1.85M or accept a 5-year lock-in. If the pilot confirms costs near the modelled 1.35–1.50, buying cells is probably the better long-run choice.

**Confidence: medium.** The arithmetic is clear. The self-buy cost and the vendor's completion rate are both unknown.

## What I cannot be sure of

- **Self-buy costs.** You have never run robots, so the 2 supervisors, the 8% maintenance and 0.20 per pallet are probably optimistic. Ramp-up losses are not modelled at all.
- **Capacity.** I assumed 10 cells handle 600k pallets/year. Nothing you gave me shows that.
- **Completion rate.** The vendor's 90-minute completion rate, and so the vendor's payments, depend on data you have not seen.
- **Status quo inflation.** If your 3.60 rises with wages, the vendor's 4% escalator looks worse than it does here.
- **Vendor finances and interest.** The vendor sells to other warehouses and is quoting an article that argues it should run the service. That article's author backs companies built this way, so the advice is not neutral.
- **Removal, insurance and legal terms.** Who pays to remove the machines, and whether the vendor's insurance is adequate, are not stated.

## First thing to do this week

Ask the vendor, in writing, for three things: a definition of "completed" that uses timestamps from your own WMS, confirmation that 2.90 is all-in, and a 6–12 month pilot quote for one or two cells. Their answer will tell you whether this is a real negotiation.

The independent reviewer's check is still running, and I'll tell you if it changes any of these numbers or the recommendation.

The independent check confirmed my arithmetic. It found no errors in the numbers, but it changes the emphasis of the recommendation, so the verdict is now **accept only with changes, and only after the scope question is answered**.

**The numbers hold.** Annual robot cost (809k), vendor present value (7.09M), status quo present value (8.19M), the volume break-evens, and the exit fee all check out. The vendor saves about 1.1M in present value over five years against today's flat 3.60, at full volume.

**What the reviewer added:**

1. **Scope comparability is the biggest gap.** Neither 2.90 nor 1.35 is shown to include receiving, dispatch, forklifts, space, WMS and exceptions. Until the 3.60 is split into lines, the three options are not on the same basis. This matters more than any single price.
2. **The 3.60 baseline is flat, but the vendor's price rises 4% a year.** Against an inflating baseline the vendor's saving would look larger. Show both.
3. **The 90-minute clock is the vendor's own.** Pallets that miss it are unpaid but still ours to handle, and the vendor could favour easy pallets. It is unclear whether those pallets count toward the 400k floor.
4. **Exclusivity may block my suggested pilot.** A pilot with our own robots would breach the clause unless it is carved out.
5. **Exit exposure is larger than the fee.** If the 12-month notice period is billed at full volume, leaving in year 1 costs about 2.6M, not 0.87M. Whether "billing" means actual billing or the floor is still unclear.
6. **Year 5 and vendor failure are unplanned.** The machines and data leave at the end, and we would have to rebuild manual capacity. Vendor solvency is not checked.
7. **Most inputs are unlabelled.** The 7-year life, the 8% maintenance, the 2 supervisors for 10 cells, and the 0.20 per pallet are not marked as sourced, measured or assumed. The supervisor count and the 0.20 are the ones most likely to be wrong, since you have never run robots.

**Revised recommendation:** do not sign the offer as drafted. Negotiate it with the eight changes I listed earlier, plus audit rights over the completion clock and a cost-share for pallets the vendor rejects. Before you decide between the vendor and buying cells, you need two things: the 3.60 split into lines, and a self-build quote that includes integration, ramp-up and spares. Without them, neither option is proven cheaper.

**Confidence: low to medium.** The vendor's advantage is real at full volume, but it depends on scope, and that is still unknown.

**First thing to do:** split the 3.60 into its cost lines (labour, space, equipment, systems, exceptions) and mark each line as staying with you, moving to the vendor, or replaced by robots. That one table decides whether the 2.90 and the 1.35 can be compared at all.
