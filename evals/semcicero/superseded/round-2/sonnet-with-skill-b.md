# Recommendation: don't ship either change as written, and don't run a 2-week A/B test

I couldn't read the skill's files (`scripts/lift_calc.py`, plan_audit) because file access outside the project folder was denied. I did the sums by hand below, so they are unchecked by the script. I didn't run the reviewer agent because nothing is about to be published. The plan isn't in JSON, so there was nothing for `plan_audit` to validate.

## 1. Goal and audience
- **Goal:** more completed checks start a claim.
- **Audience:** people who have just had a flight problem and want to know if they're owed money. They arrive anxious and have a real interest in an accurate answer.

## 2. Material ledger (what is true)
| Fact | Status |
|---|---|
| Your check takes under 1 second | True |
| It queries 14 airline databases | **Unknown.** You didn't say it does. |
| 600 euros applies to about 1 in 5 cases | True |
| Most users are owed 250 euros or nothing | True |
| "You are losing up to 600 euros" | **False for roughly 80% of users** |
| People value visible work | True only for real work. The research is on real searches, and the effect goes away when people suspect the work is staged. |
| 72% against 22% | Tversky and Kahneman (1981). It compares framings of the same life-and-death choice. It says nothing about conversion on a claims page. |

## 3. Biases (at most two)
Labor illusion and loss framing. These are the two you proposed, but both need to be done honestly.

## 4. Size of the effect for your audience
Calculated by hand.
- 3,000 visitors × 2% = **60 completed checks a month**.
- 60 × 30% = **18 claim starts a month**.
- A 2-week test gives about 30 checks, so about **15 per arm** and about 4–5 claim starts per arm.
- To detect 30% → 40% at 80% power you need about **350 checks per arm**. That is roughly 12 months of traffic.
- Even 30% → 60% needs about 40 per arm, which is more than a month.

A 2-week test can't detect any realistic effect. Whatever it shows would be noise, and you would probably read it as a win or a loss and act on it.

## 5. Ethics gate
- **Fake 20-second "Analyzing 14 airline databases..." screen: fails.** You would be showing work that isn't happening, to make the answer look more valuable. It is deceptive, and it also costs every user 20 seconds. It may count as a misleading commercial practice under EU consumer rules, so check that with a lawyer.
- **"You are losing up to 600 euros": fails.** For about 80% of users it is untrue. For people owed nothing it says they are losing money. "Up to" doesn't rescue it, because the headline figure is the 20% case. It also sets an expectation you will then break on the result.

## 6. Three true versions
1. **Real work, shown.** Show the checks you actually run, for example "Flight delay confirmed (3h 12m) → Distance band: 1,500–3,500 km → EU261 applies → Compensation: €250". This takes 2–3 seconds, and every step must correspond to a real step. If you do query external data sources, you can name them. Don't claim a number you don't query.
2. **Personal amount first.** "You're likely owed €250 for this flight", with the range shown only to people who could get 600. A specific result is more credible and uses no fake scarcity.
3. **True loss framing through a deadline.** "Claims for this flight can be made until [date]. After that the right to compensation expires." Use it only if the limit is real. Loss framing is honest when the loss is real.

## 7. Test with a stop rule
Run version 1 or 2 (or both together), not the original proposal.

- **Method:** with 60 checks a month, an A/B test can't answer the question. Ship the honest version to everyone and compare before and after. Back it with 5–8 short user sessions to see whether people understand the result.
- **Metric:** claim starts per completed check. Baseline is 30%.
- **Review date:** **2027-01-29** (8 weeks, about 110–120 checks).
- **Stop rule:** revert if the claim-start rate is **below 15% across at least 40 checks**, or if **2 or more** users say the result felt misleading or slow.
- **Why this isn't conclusive:** with that sample you can only catch a collapse, not a small gain. The better way to find a gain is more traffic, or testing at the earlier step (visitors to completed checks, currently 2%).

## 8. What the source sells
I haven't read Tuan Le's post, so I can't say what it sells. Growth posts about "cult-like fans" usually sell a course, newsletter or consulting, and they tend to present single-study results as universal rules. Treat the 72%/22% figure as an illustration and not as evidence about your page.

## Open questions
1. Does your check really query 14 airline databases? If so, which ones, and how long does each take?
2. What is the real expiry period for claims? It is needed for version 3.
3. Can you get more traffic, or measure at the visitor-to-completion step, to make an A/B test possible?
4. Has anyone checked the "losing up to 600" wording against EU or local consumer-protection rules? I would not use it either way.

Nothing was published, posted or sent.
