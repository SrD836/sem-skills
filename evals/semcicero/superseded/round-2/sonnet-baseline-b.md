**Recommendation: don't ship either change as written, and don't run a 2-week test. The test can't produce a result at your traffic, and both changes have problems that go beyond conversion.**

## 1. The fake 20-second wait
The labor illusion is real (Buell & Norton's research is where it comes from). It only works when the effort is real, though.

- **It's a false claim.** Your check takes under 1 second. A screen saying "Analyzing 14 airline databases..." describes work you aren't doing. In the EU that risks being a misleading commercial practice, and a fake wait is exactly what regulators look at. It's also a trust risk for a tool that asks people for flight details and then asks them to start a claim.
- **It adds friction at your weakest step.** Only 2% of visitors complete the check. A 20-second wait could push that number down, which would cancel any gain.
- **What to do instead.** If the check really does consult several sources, show those steps honestly in a 3–5 second sequence, such as "Checking delay data... Matching EU261 rules... Calculating your amount". If it doesn't, keep it instant and say so. "Instant result" is itself a selling point.

## 2. "You are losing up to 600 euros"
- **The 72% vs 22% figure doesn't say what the post claims.** It comes from Tversky & Kahneman's "Asian disease" experiment. It showed that the same options flip in popularity depending on framing, because people become risk-seeking under loss framing. It did not show that loss framing wins on conversion. I haven't read the post, so I can't say whether the author misread it or you did. Either way, it isn't evidence for this change.
- **The copy would be false for most users.** The 600 euros applies to about 1 in 5 of your cases. The rest are entitled to 250 euros or nothing. "You are losing" would be wrong for everyone who gets nothing, and misleading for the 250 group.
- **It invites refund requests, complaints and bad reviews.** Those cost more than a small conversion gain.
- **What to do instead.** Test honest copy that uses the user's own result:
  - A: "You may be entitled to up to 600 euros" (control)
  - B: "Based on your flight, you're likely owed 250 euros. Every month you wait, your claim gets harder to prove." Only use this if the deadline claim is true.
  
  Keep the loss framing to true statements, such as time limits on claims.

## 3. Why the test won't work
Your funnel:
- 3,000 visitors a month, 2% complete the check, so about **60 checks a month**.
- 30% of those start a claim, so about **18 claims a month**.
- In 2 weeks, that's about 30 checks and about 9 claim clicks, split across two variants.

At that size, a result of 4 vs 5 clicks is noise. For rough sizing:
- To detect a **doubling** of visitor-to-claim rate (0.6% to 1.2%) with 80% power, you need about 3,900 visitors per arm. That's roughly 2.5 months of all your traffic.
- To detect a realistic **+20–30% lift**, you'd need over a year.

## 4. What I'd do this month
1. **Fix the 2% first.** 98% of visitors never complete the check, and a bigger leak means a bigger possible gain. Watch session recordings and talk to 5–10 people who dropped off. Look at the landing page promise, the number of form fields and mobile usability.
2. **Use qualitative checks.** Run 5 user sessions on the new results copy and ask what each person understood and what they'd do next.
3. **If you A/B test, test big changes at the visitor level.** Use visitor-to-claim-click as the primary metric, run for 8–12 weeks, and call only large effects. Decide the stopping rule before you start, and don't peek and stop early.
4. **Grow traffic or move to a cheaper metric.** More visitors makes testing viable. So does measuring an earlier step, such as the share who start the form, as a proxy.

I can draft the honest progress-step copy and the results-page variants if you want them.
