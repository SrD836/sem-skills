**Don't ship either change as designed, and you can't test them properly at your traffic.**

## 1. "You are losing up to 600 euros"
- **It's false for most users.** Only about 1 in 5 cases qualify for 600. The rest get 250 or nothing, and "you are losing" is untrue for people who get nothing. In the EU this kind of claim can count as a misleading commercial practice. It also hurts you directly. A user who clicks through, finds out it's 250 or zero, and feels tricked won't recommend you, and you're a tool people have to trust with their booking details.
- **The 72% vs 22% figure doesn't transfer.** It comes from the Tversky and Kahneman "Asian disease" study. That study showed framing shifts which gamble people pick. It isn't a measured copy-conversion lift. Treat it as a reason to test loss framing, not as evidence it wins.
- **A safe alternative:** show the user's actual amount, not the maximum. "You're owed €250 for this delay" is true and specific, and it works better than a range. Loss-style wording is fine when it's accurate, for example "Airlines often don't pay this unless you claim it." Skip it for users with no entitlement.

## 2. The 20-second "Analyzing 14 airline databases..." screen
- **The labor illusion needs real work.** Buell and Norton's finding is that showing work people believe is happening raises perceived value. If you don't query 14 databases, the screen is a fabricated claim. Users who check for compensation tend to be wary of claim companies, so being caught faking it is costly.
- **20 seconds is a lot of friction.** The wait happens after someone has started the check. Only 2% of visitors do that, so you can't afford to lose any of them.
- **A fair version:** a 3–5 second sequence that names what the tool really does, such as "Checking flight status… Applying EU261 rules… Calculating distance band…". Keep it only if each step is true. Cut the step names if they aren't.

## 3. Why the 2-week test won't work
- **Your numbers:** 3,000 visitors × 2% = about 60 completed checks a month. 30% of those click, so about 18 claim starts a month.
- **In 2 weeks** you'd have about 30 checks and about 9 clicks, split across two arms. That's roughly 15 checks and 4–5 clicks per arm.
- **What you'd need:** to detect a jump from 30% to 45% click-through with 80% power, you need about 160 checks per arm, or about 320 total. That's roughly 5 months of traffic. Smaller effects take far longer.
- **The result:** any difference you saw would be noise. A "winner" after 2 weeks would be a coin flip.

## What I'd do instead
1. **Ship the honest, personalized result.** Show the user's real amount and the real reason. It's the biggest copy improvement and carries no legal or trust risk.
2. **Add the short, truthful progress sequence** only if you want it. Judge it by watching for drop-off, not by a formal test.
3. **Measure before and after** over 6–8 weeks, with the caveat that it's directional only.
4. **Put effort into the top of the funnel.** Going from 2% to 4% of visitors completing the check doubles everything downstream. Test big changes there, such as the headline, the first form field and the promise, because only large effects can show up at your volume.
5. **Talk to the users who click and then drop out.** At 18 claim starts a month, five short conversations will teach you more than an A/B test.

If you want a proper test later, you need either about 10× the traffic or a change big enough to move the click rate by 15 points or more.
