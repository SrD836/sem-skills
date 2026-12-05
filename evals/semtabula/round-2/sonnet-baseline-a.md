# Start with the arithmetic, because it breaks your draft

Your own numbers don't agree with each other.

- **Incident cost:** 9 incidents × 5 h × 3 engineers = 135 engineer-hours over 6 months, or about **22 h/month**.
- **Team capacity:** 6 × 130 = **780 h/month**.
- So incidents, as you've measured them, cost about **3% of your time, not 30%**.
- **Rewrite cost:** 4 months × 780 = **~3,100 engineer-hours**, and rewrites usually overrun.
- **Payback:** even if the rewrite eliminated every incident, you'd save ~22 h/month. That's about 11 years to break even. If only the 5 non-payment-provider incidents go away, it's about 20 years.

For the rewrite to pay back in a reasonable time, the real cost of the legacy service has to be roughly 10x what your incident log shows. That could be true: fixes after incidents, on-call load, slow feature work, and the cost of "nobody wants to touch it" don't show up in incident hours. But right now **the 30% is a feeling, not a measurement, and the whole decision rests on it.** That's why your pros and cons list settles nothing. Every item is weighted by a number you haven't checked.

## Steps

**1. Sort every claim into four buckets (20 minutes).** Put each sentence of your paragraph under one of these:
- *Measured:* 9 incidents, 5 h, 3 engineers, 4 of 9 from the payment provider.
- *Estimated:* 4 months, 130 h/month.
- *Belief:* "incidents basically go away", "30%", "cheaper in the long run".
- *Preference:* "more fun", "nobody wants to touch it".

Notice that the conclusion comes from the beliefs and preferences, while the measured items mostly argue against it.

**2. Find where the 30% comes from (1–2 hours).** This is the most valuable step. Look at the last 3 months of tickets, PRs and calendars. Ask what share of engineering time went to the legacy service in total: incidents, follow-up fixes, workarounds, slow changes, onboarding, review overhead. Then ask each engineer for their own estimate, written down separately, before any discussion. If the real figure is 25%, the rewrite is probably justified. If it's 8%, it probably isn't. Either way you'll know.

**3. Re-cut the 9 incidents by root cause (1 hour).** You've already found that 4 were the payment provider. For each of the other 5, ask whether a rewrite would plausibly have prevented it, or whether it would have failed anyway because of the provider, bad deploys, or config. Also ask whether the new service would handle a provider outage any better. If it wouldn't, "incidents go away" shrinks to roughly 5 of 9 at best.

**4. Compare against at least two cheaper options (1 hour).** A rewrite is being judged against "do nothing", which is a weak opponent. Sketch:
- Fix the top 2–3 recurring failure modes, plus provider-outage handling such as retries, a fallback, or a circuit breaker.
- Replace the service piece by piece, starting with the worst module.

Cost each in hours, using the same method as the rewrite.

**5. Write the decision as one conditional sentence (10 minutes).** For example: *"We rewrite if the true legacy cost is above X h/month and the rewrite can be done in under Y months, otherwise we do option B."* Then fill in X and Y from steps 2–4. This is what turns a list into a decision, because it names the single fact the choice depends on.

**6. Write the memo in this order, one page, no pros/cons list:**
1. The decision and the conditional it rests on.
2. The evidence for each part, labeled measured, estimated or belief.
3. What you're least sure of.
4. What result would change your mind, stated before you see the data.
5. A pre-mortem: "It's 8 months later and the rewrite failed. Why?" Write three plausible reasons. That often exposes things like feature work stalling for 4 months, running two systems in parallel, or the provider outages continuing.

**7. Keep the soft arguments separate (5 minutes).** "More fun" and "helps hiring" may be legitimate, but put them in a separate short section with their own rough value. Don't let them quietly tip the main argument.

**8. Get one attack before Thursday (30 minutes).** Give the memo to the engineer most likely to disagree, or to someone outside the team. Ask only "which sentence do you least believe?" Revise, then decide.

## A rough schedule

- **Today and tomorrow:** steps 1–3, mostly gathering data.
- **Early next week:** steps 4–6.
- **Wednesday:** step 8, then finalize.

## What would tell you it worked

You should be able to say, in your own words, "I'm doing X because Y is true, and if Y turns out to be false I'd do Z." If you can't say that, the document is still just looking decisive.

If you paste the root-cause list for the 9 incidents and the rough time breakdown from step 2, I can work through steps 3–5 with you.
