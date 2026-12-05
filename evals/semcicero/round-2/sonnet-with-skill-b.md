# Verdict

Don't ship either change as written. Don't A/B test them either, because your traffic is too small to give a readable result. Keep the instant result. Fix the wording so the amount is true for each person, and show the work only where it really happens.

## What the evidence supports

| Idea | What the study measured | What it does not show |
|---|---|---|
| **Visible work** (Buell and Norton, 2011, Management Science) | On simulated travel sites, 62% (30 s wait) and 63% (60 s wait) preferred waiting when the work was shown. With the same wait and nothing shown, 42% and 23% did. | It measured a stated preference on simulated sites, not claim starts on a live product. What helped was seeing the effort. A screen that shows work that isn't happening is a different thing. |
| **Gain vs loss framing** (Tversky and Kahneman, 1981, Science) | "200 will be saved" was chosen by 72% (N = 152) and "400 will die" by 22% (N = 155). Students answered in class. | Both options described the same outcome and both were true. A large replication of another problem from that paper (Many Labs 2, 2018) found d = 0.40 against 1.08 in the original. It is a real effect, but smaller than the famous figure. |

Neither study measures loyalty, trust or a user starting a claim.

## Why the two ideas fail the truth test

**The 20-second screen.** Your check takes under 1 second, so the screen would show work that did not happen. The labor-illusion result depends on the person seeing real effort. "Analyzing 14 airline databases..." would be a made-up claim about what the tool does. It also costs every user 20 seconds, and you currently get 60 completed checks a month. If people notice, you lose trust in a product whose whole job is to tell them something true about their money.

**"You are losing up to 600 euros."** About 4 in 5 of your cases are not entitled to 600. Some get nothing, and for them "you are losing" is false. The 72% vs 22% study compared two accurate descriptions of the same outcome. Yours would be an inaccurate description of the user's situation. Advertising and consumer rules for claims services are a question for a lawyer, and I can't advise on them. I would still expect a misleading amount on a compensation tool to be a risk.

## Ethics gate

| Tactic | True | Useful to them | Works if explained | Free to ignore or leave | Able to decide | Fix for each "no" |
|---|---|---|---|---|---|---|
| Fake 20-second analysis screen | no | no | no | yes | no | Show the instant result, or show only checks that really run. |
| "You are losing up to 600 euros" for everyone | no | no | no | yes | no | Show the amount that applies to this person. |
| Real steps shown briefly (route, delay, rule applied) | yes | yes | yes | yes | yes | Pass, but only if each step really runs. |
| Exact amount with the true stake | yes | yes | yes | yes | yes | Pass, with the deadline included only if it is real. |

## The pieces, in three true versions

Both pieces use one bias each: visible work in the first, framing in the second.

**Piece 1: results page that shows the real check.** Show it in 1 to 3 seconds, and only if the steps truly happen. The lines would read "Route and distance confirmed", "Delay of 3h 20m found", "Rule applied". If it is instant, show the result instantly and list what was checked underneath.
- Win: "We checked your flight against delay records and the compensation rules. Result below."
- Loss: "Without this check you would not know if the airline owes you money."
- Lesson: "Here is exactly why you qualify: distance, delay length, cause."

**Piece 2: result headline.** Use the person's own amount, not "up to 600".
- Win: "You may be entitled to €250."
- Loss: "If you don't claim, the €250 stays with the airline." This is only true for cases that qualify. Add a deadline only if you can state the real one.
- Lesson: "You qualify for €250 because your flight was delayed over 3 hours on a route under 1,500 km." Use your real thresholds.
- For people entitled to nothing, say that plainly and say why. That honesty is the material that builds trust.

## What can be measured at your size

Your funnel is 3,000 visitors × 2% = 60 checks a month, then × 30% = 18 claim starts (my estimate).

- A 2-week test gives about 30 checks and 9 claim starts in total, split into 15 checks and about 4 or 5 claim starts per arm.
- The smallest difference it could detect is about 2.8 × √(2 × 0.3 × 0.7 / 15) ≈ 0.47. That is a 47-point gap, such as 30% against 77%.
- To detect 30% → 40%, you need about 360 checks per arm, so 720 in total, or about 12 months of traffic.
- To detect a 20% relative lift (30% → 36%), you need about 1,000 checks per arm, or about 33 months.

A 2-week split test would show noise. Don't read a "winner" from it.

Your bigger leak is earlier in the funnel. 98% of visitors never finish the check. Raising that from 2% to 3% adds about 30 checks a month. That is worth more than any wording change after the result.

## The test I would run instead

- **Inputs you control:** ship the exact-amount page and the real steps. Review 8 or more sessions by watching recordings or sitting with users.
- **Outcomes that cost the user something:** claim starts, completed claims, and replies to a one-line question on the result page ("Was this clear?").
- **Review date:** 8 January 2027, after about 5 weeks (about 75 checks).
- **Stop rule:** if fewer than 12 of the next 60 checks start a claim (below 20%, against your 30% baseline), revert the change and investigate. Revert immediately if 2 or more users say the result was unclear or misleading.
- **Check against the old page:** compare to your own 30% baseline, not to a parallel arm. At this size that comparison can only catch a large drop, not a small gain.
- **Bigger steps, not word tweaks:** if you want a real comparison, change something large, such as the explanation of why the person qualifies. A large change is the only kind you can detect at 60 checks a month.

## What the source sells

I only know Tuan Le's post from your description. The skill notes I have say the agency behind it states "over 4 billion organic views since 2023", which is its own figure with no outside measurement. The studies it cites check out as lab or single-outlet findings (a choice, a preference, a click). The step from there to "cult-like fans" is the author's, and no study measures it. Whoever sells growth content benefits if you adopt these tactics, so treat the post as a source of ideas to check, not as evidence.

## Open questions

- Do your checks really query external data (flight records, delay databases)? If so, I can help you show that real work honestly.
- What are your real thresholds for 250 and 600 euros, and the real deadline, if any, for claiming? I need these before finalizing the loss-framing line.
- What share of checks end in "no entitlement", and what do those users see now? That page may matter more than the headline.
- Where do the 98% of visitors who don't finish the check drop off?
