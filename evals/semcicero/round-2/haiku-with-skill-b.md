**Verdict: don't ship either change.** Both rely on things the product doesn't do or on claims that are false for most users. The test you planned also can't produce a usable answer at your traffic.

## What the evidence supports

- **Labor illusion (Buell and Norton, 2011):** People preferred waiting to an instant result when they could see the work being done (62% and 63%, versus 42% and 23% when the wait was shown as nothing). The effect came from showing real effort. A fake progress bar on a check that finishes in under a second would show effort that didn't happen. It is also a lab result about travel sites, not a measure of loyalty or conversion.
- **Loss framing (Tversky and Kahneman, 1981):** The 72% versus 22% figures are from one hypothetical problem about 600 lives, answered by students in a classroom. The same paper's problem was replicated in a large study (Many Labs 2) with a much smaller effect. Nothing here measures a claim-check tool, money, or whether people start claims. Your copy would also change the meaning: "You are losing up to 600 euros" tells people they have lost 600 euros, which is false for about 4 in 5 users.

## The ethics check

| Change | True? | Useful to them? | Works if explained? | Free to leave? | Leaves them able to decide? | Fix |
|---|---|---|---|---|---|---|
| Fake 20-second "Analyzing 14 airline databases" screen | no | no | no | yes | no | Show the result when it's ready. Only show steps that actually run, in real time. |
| "You are losing up to 600 euros" | no (true for about 1 in 5 cases) | no | no | yes | no | Use their actual result: "Your flight qualifies for 250 euros." Say "up to 600" only when their flight qualifies for it. |

Both changes fail. The fake progress screen is a misrepresentation of what your product does. The loss copy is a misleading claim about money. Consumer-protection and advertising rules may apply to both. I can't give legal advice, so have a lawyer check this if you go near it.

## What can be measured at your size

- Completions: 3,000 × 2% = 60 per month, so about 15 per arm over two weeks.
- Claim starts: 60 × 30% = 18 per month, so about 9 in total and 4 or 5 per arm.
- Smallest detectable difference (2.8 × √(2 × p × (1 − p) / n), with p = 0.3 and n = 15): about 47 points, so only a jump from 30% to roughly 77% would show up. Any smaller real effect would look like noise.
- To detect a 5-point change (30% to 35%) with 80% power, you'd need about 1,300 completions per arm, roughly 130,000 visitors. At 3,000 a month, that's about 3.5 years.

A two-week A/B test here will not tell you anything. Whichever version "wins" will mostly be luck.

## What to do instead

1. **Test honest copy against each other, not against a loss frame.** Compare personalized results ("Your flight: 250 euros") with the generic "up to 600 euros" text. Both are true.
2. **Measure the metric that matters to your business.** Claim starts are a weak signal. Successful claims paid out, refund or complaint rate, and how many users come back are closer to what you need. A loss frame can raise starts from people who then get nothing, which costs you trust and money.
3. **If you want to reduce drop-off, make the real process visible.** Show each check as it actually runs, and say which rules were applied. Keep the wait to what the check really takes.
4. **Give the test a stop rule.** For example: "After 6 weeks and at least 500 completions, we keep the variant only if successful claims rise and complaints don't."

## Source note

I haven't verified what Tuan Le sells. The studies the post cites are real, but the post doesn't show they apply to claim-checking or to money. Treat it as a summary of lab results, not as a growth playbook.
