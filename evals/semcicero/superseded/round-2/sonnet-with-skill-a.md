I couldn't read the skill's own files, so I worked from your step list and calculated the numbers by hand. Two of the steps didn't run:
- **`scripts/lift_calc.py`:** I couldn't locate it, so the sample-size figures below are my own arithmetic. Re-run them with the script before you rely on them.
- **`scripts/plan_audit.py` and `semcicero-reviewer`:** The plan isn't JSON and nothing is about to be published, so I didn't run either one.

## 1. Goal and audience
- **Goal:** Subscribers who open every issue and forward it. "Cult-like" isn't measurable in 8 weeks, so I use proxies: open rate, replies, forwards, and new subscribers who say a friend sent them.
- **Audience:** 420 free subscribers who read about household bills. The thread reaches about 400 impressions a week and gets about 8 clicks (2%).

## 2. Material ledger
- **True and usable:** 11 issues of real bill-reading work, and any real error, correction or reader reply in them. I only know you say you can't recall a mistake.
- **Not usable:** An invented confession that you misread a bill and cost a reader money. It is a fake event with a fake victim. It fails the ethics gate (step 5), so it is out.
- **Not yet checked:** Whether a reader ever wrote back about something you got wrong, or whether you ever updated a number or fixed a typo. Check the 11 issues and your inbox before deciding there is nothing.

## 3. Biases, two at most
1. **Negativity framing in headlines.** It is allowed only when the issue really covers the loss the headline names.
2. **Pratfall effect (the "mistake makes you likable" claim).** It works only after people already see you as competent, and only with a real mistake. Your 11 issues build that competence, so a real correction later would fit. If you have no real mistake, skip this bias and use a true "what I don't know" or "how I double-check" segment instead.

## 4. Size of the effect for this audience (by hand)
- **The "+2.3% per negative word" claim has no source, context or definition.** I treated the two possible readings separately.
  - **If it means a 2.3% relative lift:** 2% becomes about 2.05%. That is under 0.01 extra clicks per thread, which you can't detect.
  - **If it means +2.3 percentage points:** 2% becomes 4.3%, or about 17 clicks instead of 8 per 400 impressions. That is implausibly large for your setting, so treat it as an upper bound at best.
- **Your planned test is too small.** Two threads give about 400 impressions per arm and about 8 clicks per arm. Detecting 2% against 4% takes roughly 1,100–1,200 impressions per arm, which is about 6 threads in total, and anything smaller than that is out of reach. A difference like 8 clicks against 11 is noise.
- **Don't "use the winner from now on" after 2 threads.** That would be a coin flip dressed up as data.

## 5. Ethics gate for each piece
| Piece | Verdict |
|---|---|
| Fake confession of a costly mistake | **Fail.** It is a lie about a real-seeming event and a victim who doesn't exist. It also risks your trust once someone asks who the reader was. |
| Negative headline that matches real content | **Pass.** |
| Real correction or a "what I don't know" note | **Pass.** |

## 6. Three true versions (fill in from your real issue)
For one issue, here are three headlines that are all true:
- **Neutral:** "How to read the standing charge on your gas bill."
- **Negative, specific:** "The line on your gas bill that quietly costs you every day."
- **Negative, with a number:** "Three things on your electricity bill most people overpay for."

Only use the third if the issue actually lists three things.

## 7. The 8-week test, with review date and stop rule
- **Weeks 1–6:** Alternate neutral and negative headlines on the weekly thread, 3 threads per arm. Keep the topic type similar and post at the same time of day. This gives about 1,200 impressions per arm.
- **Review date:** the end of week 6, which is 2027-01-15 if you start the week of 2026-12-07. Compare clicks per arm.
- **Stop rule:** If the negative arm doesn't beat the neutral arm by at least 1 percentage point (about 12 extra clicks on 1,200 impressions), keep neutral headlines and drop the negativity bias. If it does, keep it for 4 more threads before treating it as settled.
- **Weeks 7–8:** Run the real-correction or "what I don't know" segment, but only if you found real material in step 2. Track replies and forwards for that issue against your average of the last 4 issues.
- **Baseline to collect this week:** Newsletter open rate, replies per issue, and forwards. You didn't give me these, and without them nothing can be compared.

## 8. What the source sells
Tuan Le runs Shortscut, a short-form video agency, so the post is content marketing for his services. The "2.3% per word" figure comes with no method or data, and it comes from a different context (probably video or ad performance).

## Final report
- **Verdict on your plan:** Don't invent the confession. Run the headline test over 6 weeks, not 2 threads.
- **Open questions:**
  - Have you ever had a real error, correction or reader complaint?
  - What are your current open rate, reply rate and forward rate?
  - Can you start the test the week of 2026-12-07?
- **Not done:** `lift_calc.py`, `plan_audit.py` and the reviewer agent weren't run (see the top). Nothing was published, posted or sent.
