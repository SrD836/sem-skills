# Verdict

I wouldn't ship either change as written, and I wouldn't run the 2-week test. At your size it can't tell you anything.

## What the evidence supports

| Idea | What the study measured | What it did not measure |
|---|---|---|
| Labor illusion (Buell and Norton, 2011) | In simulated travel sites, 62% (30 s wait) and 63% (60 s) preferred waiting with the work shown over an instant result. With the same wait and nothing shown, only 42% and 23% did. | It measured a stated preference in a simulation, not conversion or trust. The benefit came from seeing effort, and your effort is not there: the check takes under 1 second. |
| Loss framing (Tversky and Kahneman, 1981) | 600 expected deaths. "200 will be saved" was chosen by 72% (N = 152) and "400 will die" by 22% (N = 155). | It was students choosing between a sure option and a gamble, in class. The framing flipped which option they preferred. It did not show that loss wording makes people click more. A large replication of another problem from the same paper found d = 0.40 against 1.08 in the original. |

Neither study measures loyalty or claim starts. They measure a stated preference and a hypothetical choice.

## The two changes

**1. The 20-second "Analyzing 14 airline databases..." screen: no.**
- The result is ready in under a second. A progress bar that waits on nothing is fake work, and "14 databases" is a number you'd be inventing. The effect in the study came from seeing real effort.
- Visitors who wait 20 seconds for nothing will leave. That's a real cost on a funnel this small.
- The honest version is to show only checks that actually run, for 2–4 seconds at most. For example: flight found, delay or cancellation cause, distance band, applicable rules. If you really query several sources, name them and the count. If you don't, say nothing about databases.

**2. "You are losing up to 600 euros": no.**
- It's true for about 1 in 5 of your cases. The other 4 in 5 are entitled to 250 euros or nothing. For them "you are losing" is false, and for the "nothing" group it's wrong in every way.
- It will feel like a bait-and-switch when the claim screen shows 250 or 0. Expect more drop-off and complaints, and more refund or trust damage to a tool people judge on accuracy.
- It's money-related wording aimed at consumers. Advertising and consumer-law rules decide what you may say, and I can't give legal advice on that. Check with someone qualified before using any "you are losing" line.
- The true version is to show the person's own number. "Your flight qualifies for 250 euros" is true for them.

## Three true versions of the results page

These are for a user who actually qualifies for 250 euros. Swap in the real amount and reason for each person.

- **Win:** "Good news: this flight qualifies for up to 250 euros. Here's why: the delay was over 3 hours."
- **Loss or risk:** use this only if it is true for your product. "This compensation is not paid automatically. If you don't claim it, you don't get it." Add the filing deadline only if it is real for their country.
- **Lesson:** "What made this flight qualify: delay length, flight distance and the cause. Here's how to check your next one."

Use the win version as default. Use the loss version only where the statement is verifiably true. Show 600 euros only to the people in that 1 in 5.

## What can be measured at your size

| Step | Per month | In the 2-week test |
|---|---|---|
| Visitors | 3,000 | 1,500 (750 per version) |
| Complete the check (2%) | 60 | 30 (about 15 per version) |
| Click to start a claim (30%) | 18 | about 9 (about 4–5 per version) |

My estimates, by hand:
- With about 15 checks per version, the smallest difference you could detect in the claim-start rate is about 2.8 × √(2 × 0.3 × 0.7 / 15) ≈ 0.47. That means 30% would have to become about 77%. No page copy does that.
- To detect a modest lift, say 30% to 33%, you need about 3,700 completed checks per version, so about 7,300 in total. At 60 a month that is roughly 10 years.

A 2-week A/B test would show noise. Whichever page "won" would be luck, and you'd ship it on a false signal.

## What to do instead

- **Fix the top of the funnel first.** Only 2% of visitors complete the check. Moving that to 4% doubles your data and probably matters more than any copy on the results page. Test big structural changes there (shorter form, clearer promise), not word swaps.
- **Use qualitative signals.** Watch 10 session recordings of the results page. Ask 5 users what they thought the page told them and what they expected to receive. Check whether anyone arrived expecting 600 euros.
- **Ship the honest change with no test.** Show the real checks briefly and the person's own amount.

## Ethics gate

| Tactic | True | Useful to them | Works if explained | Free to ignore or leave | Leaves them able to decide | Fix |
|---|---|---|---|---|---|---|
| 20 s fake "Analyzing 14 databases" screen | no | no | no | yes | no | Show the instant result, or show only checks that really run |
| "You are losing up to 600 euros" for everyone | no | no | no | yes | no | Show the person's own amount (250, 600 or none) with the reason |
| Real checks shown for 2–4 s | yes | yes | yes | yes | yes | None, if each step is real |
| Personalised win/risk wording | yes | yes | yes | yes | yes | Use the loss line only when verifiably true, and check the legal rules |

## Test and review

- **What you control:** results pages that show the user's own figure, and zero invented steps or numbers.
- **What to watch:** claim starts per completed check, and any message that says "I thought I'd get 600".
- **Review:** 2026-12-18 for the first look, then after about 60 completed checks (roughly 4 weeks).
- **Stop rule:** if 3 or more users in the first month write that the result didn't match what the page led them to expect, revert to the previous wording. If claim starts fall below 12 of 60 checks (baseline is 18), go back to the old page and look for the cause. With numbers this small, don't read a rise or fall as proof either way.

## The source

The post is from an agency. Its claim of "over 4 billion organic views since 2023" is its own figure with no outside measurement. The studies it cites are real, but they measure clicks and choices in labs, not fans. The advice benefits the agency if you buy its approach. The slow-site point is valid only when the effort shown is real.

## Open questions

- Does your check actually query several airline sources, and how many? That decides what the progress screen can truthfully say.
- Where does the 250 euros figure come from, and does it change by distance, delay or country?
- Are there real filing deadlines per country that you could show without pressure?
- Which legal rules apply to the wording on your results page in the countries you serve?
