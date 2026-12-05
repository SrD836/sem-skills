**Caveat first:** I don't recognise "semhall" as a framework, and I won't pretend I do. I've used a plain approach instead: exposure, then the arithmetic, then which claims hold, then tests. If semhall has specific steps, tell me and I'll re-cut it. The figures below are my arithmetic from your numbers and nothing else, and the timing assumptions are marked.

## 1. Baseline

| | $ | % of revenue |
|---|---|---|
| Revenue (400 × 25 × $60 × 12) | 7,200,000 | |
| Gross profit | 5,616,000 | 78.0% |
| Operating profit | 616,000 | 8.6% |

Your cushion is thin. With costs fixed, a revenue drop of about 11% (to roughly $6.41M) takes you to break-even. Several of your scenarios push past that.

## 2. How exposed you are

**Exposed, in rough order:**
1. **Seats.** Your revenue is 100% per-seat, and AI agents attack seat counts directly.
2. **Ticket work.** 9 of 20 sampled tickets (45%) are handleable by agents today. With only 20 tickets from 5 customers, the 95% range is about 26%–66%. Treat it as "somewhere between a quarter and two thirds," not 45%.
3. **Acquisition.** 65% of new customers come from Google and a marketplace. If AI answers cut search click-through, or the marketplace promotes the free platform agents, your top of funnel shrinks.
4. **Screens.** 75% of customer value comes through your web screens. Agents work through APIs and chat, so that value is the part most likely to be bypassed.

**Less exposed:**
- You're a system of record with workflows and integrations, not a content site.
- The two big platforms ship a free answering agent, not a full helpdesk. They compete for the ticket deflection and not for your whole product.
- Be careful with the 10 years of resolved tickets. Customers own them and can export them, so they are not a moat. They only help if you turn them into something customers can't take with them, such as tuned agents, analytics or integrations.

## 3. Seat cut

25 → 14 seats is a 44% cut per customer.

| Scenario | Revenue | vs today | Operating result |
|---|---|---|---|
| All customers cut | $4.03M | −44% | about −$1.0M to −$1.6M |
| Half cut (your guess) | $5.62M | −22% | **−$0.62M to −$0.97M** |

The half-cut range depends on whether cost of revenue scales down with revenue (−$0.62M) or stays fixed (−$0.97M). The all-cut row uses the same two cases.

At $5.62M of revenue you are below your $6.41M break-even, so the half-cut case alone puts you in the red.

**Pricing three agents per customer instead:**
- Each customer drops 11 seats, which is $660 a month. To stay whole you need about **$220 per agent per month**.
- Your customer's DIY alternative costs $1,200 a month, and you charge $1,500. 14 seats ($840) plus three agents at $220 comes back to $1,500, which is already above the DIY price.
- So $220 an agent only works if customers don't treat $1,200 as a ceiling. If they do, agents have to average about $120, and you recover only about half the lost revenue.
- Agent pricing also brings inference costs (your own 10% assumption), so its margin is lower than the seat margin it replaces.

## 4. Lock-in

| | Switching cost to customer |
|---|---|
| Today | 15 days × $400 + $2,000 = **$8,000** |
| If AI does 70% of the migration | 4.5 days × $400 + $2,000 = **$3,800** |

The customer saves $300 a month by switching ($1,500 − $1,200). Payback is about **27 months** today and about **13 months** with AI-assisted migration.

- The 70% is from one sandbox test of data migration only. The 15 days probably also include workflow rebuild, integrations and training, which agents may do worse. So $3,800 is probably too low, and the real figure sits between $3,800 and $8,000.
- A 13-month payback is still enough for some customers to move, especially at renewal.
- If a customer cuts to 14 seats, their bill falls to $840 and the DIY option ($1,200) stops being cheaper. Seat cuts reduce your revenue but also reduce the incentive to leave. That is a reason to let seats fall before you cut price.
- The rival's "14 person-weeks" is plausible for a demo-level core and much less plausible for the integrations, reliability, security and support you actually sell. It's unproven either way. What it tells you is that code is not your moat. Distribution, trust and workflow depth are.

## 5. The bad year

Assumptions: 10% price cut, 8% volume loss, AI costs at 10% of revenue. This is separate from the seat-cut scenario above.

- Revenue: 7.2M × 0.90 × 0.92 = **$5.96M** (−17%)
- AI cost: $0.60M
- Cost of revenue is $2.05M if your existing costs fall with volume, or $2.18M if they stay fixed.

| | Gross margin | Operating result |
|---|---|---|
| Costs scale with volume | **65.6%** (from 78%) | about **−$1.09M** |
| Existing costs fixed | **63.4%** | about **−$1.22M** |

**Value at your multiple:**
- 5 × $7.2M = **$36.0M** today.
- 5 × $5.96M = **$29.8M** (−17%) if you keep the 5× multiple.
- That multiple is too generous for a loss-making business with falling margins. Holding your current multiple of gross profit instead (6.4×) gives 6.4 × $3.91M ≈ **$25.0M** (−30%), and it could be lower still if buyers also mark down growth.
- If you combine the bad year with the half-cut seat scenario, the loss is larger than either alone. Run that case before you set any plan.

## 6. The four claims

1. **Stack Overflow questions fell 99%.** Directionally true: traffic and questions have fallen sharply. I can't verify the exact 99%. It's a free Q&A site whose output became a commodity, so it's a weak analogue for a paid system of record.
2. **Chegg laid off two thirds of staff.** Chegg did make very large layoffs in 2025, but I can't confirm the exact "two thirds." The relevant lesson is that Chegg's traffic came from Google, and AI answers cut it. That maps onto your 65% search-and-marketplace dependence, so this is the one worth worrying about.
3. **Claude Code has over half of enterprise AI coding spend.** I can't verify it, and I'm made by the company that makes Claude, so weigh my view accordingly. It says nothing about your exposure either way. It only suggests coding agents are good enough that rivals can build faster.
4. **Software gross margins fall to 35% within three years.** Not supported by your numbers. Your own bad year lands at 63%–66%. To reach 35% you'd need AI costs around half of revenue. That is possible if you move to heavy agent usage at low prices, but it's a pricing and architecture choice, not an inevitability. Treat it as a warning about how you price agents.

## 7. What to test next quarter (January–March 2027)

1. **Re-grade tickets.** Sample at least 300 tickets from 30+ customers, stratified by customer size and ticket type. Have two people grade blind on "acceptable with no human edit." That turns "somewhere in 26%–66%" into a number you can plan around.
2. **Pricing test.** Offer 10–15 of your largest customers a 14-seat plus three-agent bundle at different price points, such as $1,200, $1,350 and $1,500 a month. You'll learn the real acceptance price instead of guessing.
3. **Migration test.** With one willing customer, run a full migration to a competing or DIY setup (or simulate it) and time every task. That replaces the sandbox's 70% with a real figure.
4. **Rival check.** Get a trial or demo. List your 20 most important features and integrations, then score the rival against them. Ask their reference customers what they had to rebuild.
5. **Seat intent.** For your biggest customers, record renewal dates and ask for a number in writing. "Say" and "do" often differ, so also track actual seat changes at each renewal.
6. **Channel.** Add source attribution to every signup. Track monthly: Google share, marketplace share, click-through and conversion.

**Watch monthly, with trip-wires you set now:**
- Seats per customer (trip-wire: average below 21).
- Net revenue retention.
- Gross margin and AI cost as a share of revenue (trip-wire: AI cost above 7%).
- Win rate and signup volume from search and marketplace.
- Share of your customers' tickets resolved by the free platform agents.
- Cash and runway. You didn't give me this, and with a possible $0.6M–$1.2M annual loss it matters most.

**One decision to make now:** whether to move to agent-plus-seat pricing before customers force it. The seat-cut and bad-year numbers both show that waiting is the more expensive choice.
