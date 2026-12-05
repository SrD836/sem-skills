**Recommendation: don't ship either change as written. A 2-week A/B test also can't answer your question at your traffic.**

I couldn't read the skill's files or run `scripts/lift_calc.py` because file access was denied. I did the arithmetic by hand, so rerun the script if you want it checked. I also didn't run `semcicero-reviewer`, because nothing is about to be published. There is no JSON plan, so `plan_audit.py` doesn't apply. I haven't read Tuan Le's post, only your summary of it.

## 1. Goal and audience
- **Goal:** more completed checks turning into claim starts.
- **Audience:** about 3,000 visitors a month. About 60 complete the check and about 18 start a claim.
- Those people are anxious, may be thinking about money they're owed, and are making a decision with legal and financial weight.

## 2. Material ledger (what is true)
| Claim you'd make | Status |
|---|---|
| Check takes under 1s | True. This is a real strength. |
| "Analyzing 14 airline databases…" for 20s | **False as a description of the work.** The result is already computed. |
| "You are losing up to 600 euros" | **Misleading.** 600 applies to about 1 in 5 cases, and many people get 250 or nothing. "Losing" says money has already been taken from them. |
| "Loss framing wins, 72% vs 22%" | **Misread.** From memory, this looks like the Tversky–Kahneman disease-problem study. It measured risk preference between options, not which headline converts. It is not evidence that a loss headline raises clicks. Please check the source. |
| Labor illusion | Real effect, but the research shows it when the work is real or at least disclosed truthfully. A fake delay is a different thing. |

## 3. Biases (maximum two)
- **Labor illusion** (visible effort).
- **Framing** (gain vs loss).

I'd use both, but only with true material.

## 4. Size of the effect for your audience
- **Volume:** 3,000 visitors → 60 checks → 18 claim starts a month. In 2 weeks you get about 30 checks and about 9 claim starts, split across two arms, so about 15 checks per arm.
- **What you can detect:** to detect 30% → 40% you need about 360 checks per arm. To detect 30% → 45% you need about 170 per arm. At 30 checks per arm per month, that's 6–12 months.
- **What 15 per arm tells you:** nothing. The gap between arms would be noise unless the change were enormous.
- **Cost of the delay:** 20 seconds is a pure cost for the people who would have waited 1 second. Your speed is part of your trust signal.
- **The loss headline:** a "600" message only applies to about 12 checks a month.

## 5. Ethics gate
| Piece | Verdict |
|---|---|
| Fake 20s "analyzing 14 databases" | **Fail.** It stages work that isn't happening and names a number (14) that isn't true. |
| "You are losing up to 600 euros" to everyone | **Fail.** Most users won't be owed 600, and "losing" overstates their position. In the EU it is also a plausible misleading-practice risk for a claims service. |
| Real checks shown, or a truthful loss frame for eligible users only | **Pass.** |

## 6. Three true versions
1. **Honest personalised result.** "Based on your flight, you may be entitled to €250." Show the user's actual tier (600, 250 or 0) and say why.
2. **True loss frame, eligible users only.** "The airline owes you €250 for this delay. Claiming takes about 3 minutes." Use "up to 600" only when the user is in the 600 tier.
3. **True labor display.** Keep the result fast, but show the real checks: "Checked flight distance, delay length, airline and cause of delay in 0.8s." If you want a short pause, 2–3s with the real steps named is defensible. Don't use 20s or a made-up database count.

## 7. Test with stop rule
- **Primary metric:** claim-start rate per completed check. Secondary: visitor → completed check.
- **Design:** random split, tier-stratified, since 1 in 5 get 600 and the rest don't. Compare version 1 against versions 2 and 3, not against the fake versions.
- **Duration:** run until 150 completed checks per arm. At 60 a month in total, that's about 5 months, so the **review date is 2027-05-04**. Two weeks is not enough.
- **Stop rule (harm):** stop and revert if claim-start rate in a variant is at least 10 points lower than control after 40 checks per arm. Also stop on any user complaint that the number shown was misleading.
- **Ship rule:** ship a variant only if it beats control by at least 10 points at 150 per arm. Anything smaller counts as no result.
- **Faster option:** put the effort into traffic or the visitor → check step first. 2% completion is the bigger lever, and a test there reaches significance sooner.

## 8. What the source sells
I haven't read the post, so I can't say. Check what Tuan Le sells, such as a course, community or consulting. Posts titled "masterclass on cult-like fans" tend to promote the author's own services and lean on striking numbers like the 72/22 one. Treat the post as a prompt for ideas, not as evidence.

## Open questions
- What is the exact source of the 72%/22% figure? Is it the disease-problem study?
- What is your real eligibility split across 600, 250 and 0?
- Can you raise traffic or the visitor → check rate before testing the result page?
- Does your legal or compliance contact need to review the result-page wording?
