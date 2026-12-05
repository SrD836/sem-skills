**Don't ship either change as written, and the 2-week A/B test can't tell you anything. I haven't read the post, so I'm going on what you quoted.**

## 1. The 20-second "Analyzing 14 airline databases..." screen
- **It's fake work.** Your check takes under a second, so the screen shows work that isn't happening. On a site where people decide whether to trust you with their booking details, that's a deceptive pattern. If a user or journalist notices, you lose more than any lift would gain.
- **The research doesn't support it.** The labor illusion studies (Buell & Norton) used searches that did real work, and the benefit levelled off after a short wait. 20 seconds is long enough to lose people who would otherwise have finished.
- **A safer version:** show 3–5 seconds of steps you really perform, such as "Checking flight status," "Checking delay duration," and "Applying EU261 rules." Only name the databases you actually query. This is a cheap thing to try and fairly low risk.

## 2. "You are losing up to 600 euros"
- **It's false for most users.** Only about 1 in 5 of your cases qualify for 600 euros. Telling people who get 250 or nothing that they are "losing 600" is a misleading claim. In the EU it could fall under unfair-commercial-practices rules, and it will cause refunds, complaints, and bad reviews when the real figure arrives.
- **The 72% vs 22% figure doesn't mean what you think.** If it's the Tversky–Kahneman "Asian disease" study, it measures how framing shifts people's choice between a sure option and a gamble. It doesn't show that loss copy converts better.
- **Use loss framing with the real number.** Personalize it to the actual result:
  - €600: "Your airline owes you €600."
  - €250: "Your airline owes you €250."
  - Nothing: say so honestly, and maybe offer to re-check if the details were wrong.

  This keeps the loss framing and avoids the false claim. Accurate numbers also tend to convert better, because people can see you're not overpromising.

## 3. The test can't work at your volume
- 3,000 visitors × 2% = about **60 completed checks a month**, and 30% of those = about **18 claim starts a month**.
- In 2 weeks, that's about 30 checks and about 9 claim starts across both arms, roughly 5 against 5.
- To detect a lift from 30% to 45% with reasonable confidence, you need about 160 checks per arm, which is roughly 5 months of traffic. For 30% to 40% you need about 360 per arm, which is about a year.
- Any difference you saw in 2 weeks would be noise, and you'd be tempted to read it as a result.

## What I'd do instead
1. **Ship the honest personalized result copy** (the real amount, loss-style wording) without a test. The reasoning is strong enough that you don't need a test to justify it.
2. **Optionally add the short, real progress steps.** Compare before and after over 6–8 weeks, knowing it's a rough read.
3. **Put your effort where the volume is.** Only 2% of visitors complete the check, so the bigger lever is probably the landing page and the first step. That stage has 3,000 events a month, so a test there can actually reach a verdict.
4. **Talk to people.** Look at session recordings and email the roughly 40 users a month who finished the check but didn't click to claim. A few conversations will tell you more than a test at this size.

If you want, I can write the result-page copy variants for the 600, 250, and 0 cases, or work out the exact sample sizes for a landing-page test.
