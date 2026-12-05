The fastest way out of the back-and-forth is to stop writing a recommendation and start testing your belief. Your own numbers already show where the case is weakest, so begin there.

## What your numbers already say

- **Incident cost, all 9:** 9 × 5 h × 3 engineers = 135 engineer-hours per 6 months, about 270 per year.
- **Incident cost, excluding the 4 payment-provider outages:** 5 × 5 × 3 = 75 engineer-hours per 6 months, about 150 per year. A rewrite probably doesn't fix those, unless it changes how checkout handles provider failure.
- **Rewrite cost:** 4 months × 6 engineers × 130 h = about 3,120 engineer-hours.
- **Payback on incident time alone:** about 21 years (about 12 even if every incident disappeared, which won't happen).
- **The 30% figure doesn't match the incident log.** 30% of 6 engineers' time is about 234 h/month. Your incident log is about 22 h/month, roughly 3% of capacity. Either the 30% includes things beyond incidents (toil, interruptions, workarounds, on-call drag), or it's wrong. This is the number your whole case rests on, and it's the one you haven't broken down.

So the rewrite can't be justified by incidents alone. It has to be justified by something else, and you need to say what. Your "nobody wants to touch the old code" is probably that something, but it's a velocity claim, and you haven't measured velocity.

## Step by step, from now to Thursday

**1. Restate the decision as a choice between named options.** "Rewrite vs. don't" hides the real options. Write three: (a) full rewrite, (b) incremental replacement of the worst parts, keeping the service running, (c) stabilize the legacy service with targeted fixes. For each, write the expected cost in engineer-months and what it changes.

**2. Turn your belief into claims, each with a falsifier.** Make a table with columns: *claim, current evidence, what would prove it false.* Your claims are roughly:
- The legacy service causes most of our incidents. (Falsifier: postmortems show most incidents originate elsewhere.)
- Incidents eat ~30% of our time. (Falsifier: time tracking or on-call logs show less than ~10%.)
- The rewrite takes ~4 months. (Falsifier: a spike on the riskiest part shows it's 2× that.)
- Incidents will go away after the rewrite. (Falsifier: the non-provider incidents trace to design issues the new stack would repeat.)
- The legacy code slows feature work. (Falsifier: cycle time for checkout changes is similar to other services.)
- The new stack helps hiring. (Falsifier: recent candidates didn't mention it, or it didn't change offer acceptance.)

Mark each claim as *verified, partly verified, or assumed.* Right now most are assumed, and that's the clarifying part.

**3. Pull the raw incident data (1–2 days).** For each of the 9 incidents: date, root cause, the component that actually failed, hours, and whether the new design would prevent it. You said "every outage comes from legacy, I think," which is exactly what this step tests.

**4. Measure the 30%.** Pull on-call and interrupt data, or ask each engineer for a one-week log of unplanned work. Separate incident response from ongoing toil and from workarounds. This tells you whether the problem is incidents, toil, or something you haven't named yet.

**5. Build the break-even.** Ask: to pay back in 2 years, the rewrite needs to return about 1,560 engineer-hours per year, which is roughly one full engineer's capacity every year. Then ask whether the legacy service costs that much, counting incidents, toil, slower features, and the hidden costs: dual-running during migration, the old system still needing fixes for 4 months, and the feature freeze. Write the number, not an adjective.

**6. Price the hard-to-price items separately.** Hiring appeal is real, but it's a different kind of benefit. Give it its own line with a stated weight or as an explicit "unpriced" item, and don't let it quietly carry the decision.

**7. Run a pre-mortem and a status-quo story.** Imagine it's 12 months after a rewrite that went badly. What happened? Then imagine it's 12 months after you chose not to rewrite and things got worse. What happened? Write both in a paragraph each. Whichever is easier to write is telling you something.

**8. Get disagreement before Thursday.** Ask two engineers, privately and in writing, to predict the rewrite's real cost and the incident reduction. Ask one of them to write the strongest case against. Their predictions are independent evidence, and they tend to surface what you've assumed.

**9. Write a short decision memo, about one page.** Include: the decision; the 2–3 claims it rests on, with their current status; the break-even number; what result would reverse the decision; and what you are *not* deciding. Skip the pros-and-cons list. A decision with a stated reversal condition is what makes it feel decisive without overclaiming.

## Timeline

- **Mon–Tue:** Steps 1–3 (options, claims table, incident data).
- **Wed morning:** Steps 4–5 (measure time, break-even). Send the two prediction requests in step 8 first thing, since they need time to come back.
- **Wed afternoon:** Steps 6–7, then draft the memo.
- **Thu:** Decide. If the data still doesn't settle it, decide on the smallest reversible bet that answers the open question, such as a two-week spike on the riskiest rewrite component, or targeted fixes plus a measured review in 60 days.

If you paste the 9 incidents (date, cause, hours, engineers), I can sort them into legacy vs. provider vs. other and show how the numbers change.
