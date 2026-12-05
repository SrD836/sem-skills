## Start with your own numbers

Your numbers don't support the conclusion, and that is probably why the pros-and-cons list never settled anything.

| Claim | What the numbers say |
|---|---|
| Incidents eat ~30% of your time | 9 incidents × 5 h × 3 engineers = **135 engineer-hours in 6 months**, about 22 h/month. Capacity is 6 × 130 = 780 h/month. That's **~3%**, not 30%. |
| Every outage is legacy | You noticed 4 of 9 were the payment provider. The legacy service accounts for **5 incidents, about 75 hours in 6 months**. |
| Rewrite cost | 4 months × 6 × 130 = **~3,100 engineer-hours**, plus feature work stopped. Estimates like this usually run over. |
| Payback | Even if the rewrite removed every incident, you'd recover ~270 h/year, so payback takes **over 11 years**. Counting only the 5 legacy incidents, it's about 20 years. |

So "30%" and "the rewrite is cheaper in the long run" can't both come from the incident data. Either the 30% includes something you haven't counted, or it's a feeling. I suspect the real cost is the time spent working around code nobody wants to touch, and that cost may be large. But it isn't in your incident numbers yet.

## Steps

**1. Now (15 minutes): sort every sentence you wrote into three piles.**
- **Measured:** 9 incidents, 5 h, 3 engineers, 4 provider outages, 130 h/month.
- **Estimated:** 4 months for the rewrite.
- **Believed:** "30%," "everyone agrees," "incidents basically go away," "more fun helps hiring."

Your case currently rests on the third pile. Don't write anything else until this is done.

**2. Find out what the 30% is. This is the crux.** Take 2 hours and pull the last 3 months of tickets, calendars and on-call logs. Categorize where time went: incidents, on-call, bug fixes in legacy, extra time on features because of legacy, and onboarding or fear overhead. If it comes to about 30%, you have a real case and you've found the actual reason. If it comes to about 5%, the case needs a different justification.

**3. Classify the 9 incidents by root cause**, not by which service they happened in. How many would a rewrite have prevented? Provider outages would not be prevented, though a circuit breaker or fallback might handle them. Also ask what the new service's own incident rate would be in year one. "Basically go away" ignores that new code has new bugs.

**4. Replace the binary question.** "Rewrite or not" hides the options you probably prefer. Write down at least these three:
- Full rewrite (4 months, whole team).
- Incremental replacement of the worst parts, or wrapping the legacy service, with 1–2 engineers.
- Fix the top 2–3 incident causes and add provider resilience, then re-measure in a quarter.

Estimate each one's cost, its benefit, and **how reversible it is**. If you are wrong, the rewrite is the hardest to back out of.

**5. Run a pre-mortem on the rewrite.** Imagine it's 8 months later and it went badly. Write 5 reasons why. Common ones are an estimate that doubled, a feature freeze that cost you customers, and the old service still running in parallel. Then write the **kill criteria**: "If we're not at X by month 2, we stop."

**6. Separate the team's feelings from their evidence.** "Nobody wants to touch the old code" is real information, but "everyone agrees" isn't evidence about cost. Ask each engineer privately for their own estimate of the rewrite duration and what share of their time legacy costs them. Ask one person to argue against the rewrite. Compare the answers before any discussion.

**7. Write the one-page output.** Use this structure, and no pros and cons:
1. Decision, in one sentence.
2. The 3 numbers it rests on, with their sources.
3. What I'm assuming but haven't measured.
4. What would change my mind, stated as specific results.
5. Why this option and not the other two.

If you can't fill in section 4, you don't yet have a decision. You have a preference.

**8. Timeline to Thursday.** Steps 1 and 3 today, step 2 tomorrow, steps 4 and 5 on day 3, step 6 on day 4, and step 7 before the meeting.

## Do this now

Write one sentence: *"I believe we should rewrite because ___, and I'd stop believing it if ___."* If the second blank is empty, step 2 is your next task.

If you paste the incident list and a rough breakdown of the team's time, I can build the cost comparison for the three options.
