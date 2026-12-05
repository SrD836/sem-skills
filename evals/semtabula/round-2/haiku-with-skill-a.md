**Mode 1, starting at Stage 3.** Your pasted text is already a messy first draft, so I'll treat it as v0 and not ask you to write a new one. I haven't created a folder or frozen the file yet. Say the word and I'll set up `thinking/rewrite-checkout/` and freeze it. Assuming "Thursday" means 10 December, the plan is:

| Step | Who | Minutes |
|---|---|---|
| Find the source of the 30% figure (section 5) | You | 30 |
| Ledger and calculations (sections 4 and 5, below) | Both | 15 |
| Mess: write the case against your position, freely | You | 25 |
| Three tidy passes, cutting hard | You | 3 × 15 |
| Plain statement, two sentences, 45 words max | You | 5 |
| Thinking receipt (section 7) | You | 10 |
| Cold read by someone who doesn't know the background | Them | Schedule for Wednesday |

Total is about 100 minutes of your time, split over two days. I won't write the conclusion, the memo or the plain statement. I'll ask, count, check and review.

**1. Your current position, testable.** The draft says rewrite. Its case rests on three claims: the old service costs 30% of time, every outage comes from it, and incidents will "basically go away." The numbers below test those claims.

**2. Your task in the mess (25 minutes, no looking things up).** Write the strongest case against rewriting, as if you were a skeptical senior engineer. Include what the rewrite would not fix. Mark every fact you don't know with `[CHECK]`.

**3. The v0 draft.** Keep your pasted text exactly as it is. Don't edit it. Any sentence you want to delete goes into a `junk.md` file.

**4. Claim ledger (from your text):**

| Id | Claim | Test needed | Status |
|---|---|---|---|
| C1 | Legacy service eats ~30% of time on incidents | Calc | **Fails on your own numbers** (section 5) |
| C2 | "Every outage comes from the legacy service" | Counterexample | **Fails:** 4 of your 9 incidents were the payment provider |
| C3 | "Everyone agrees" the rewrite is cheaper long-run; "nobody wants to touch" the old code | Source, counterexample | Open: who said this, and did anyone disagree? |
| C4 | After the rewrite, incidents "basically go away" | Reversal, source | Unsupported: the 4 payment incidents would still happen, and new code has its own failures |
| C5 | The rewrite takes about 4 months for the whole team | Source, calc | Open: an estimate, with no basis cited |
| C6 | The new stack is more fun and helps hiring | So-what | Separate it from the cost case; it's a different argument |

**5. Calculations, using only your numbers:**

- Incident engineer-hours: 9 × 5 h × 3 engineers = 135 h over 6 months = **22.5 h/month**.
- What 30% of the team's time would be: 6 × 130 h × 0.30 = **234 h/month**. That is about 10 times the incident hours you recorded. Either the 30% counts something other than incidents (on-call, toil, interruptions), or the figure is wrong. **This is the most important number in your case, and you have to check it before Thursday.**
- Legacy-only incidents: 9 − 4 = 5 → 5 × 5 × 3 = 75 h / 6 months = **12.5 h/month**.
- Rewrite cost: 6 × 130 h × 4 months = **3,120 engineer-hours**. This assumes all six people work on it full time; adjust if not.
- Payback, if 234 h/month were real and incidents dropped to zero: 3,120 / 234 ≈ **13 months**.
- Payback on measured legacy incidents alone: 3,120 / 12.5 = **250 months, about 21 years**.
- Best case on measured incidents (all 22.5 h/month gone): 3,120 / 22.5 ≈ **139 months, about 11.6 years**.

So on the incident numbers you recorded, the rewrite does not pay back on incidents. Only the 30% figure makes it pay back in a reasonable time. Other reasons could still justify a rewrite, such as delivery speed, hiring, knowledge risk or security. Those aren't in your draft yet, and each needs its own claim and test. These figures also leave out the feature work the team would not do during the 4 months. My default is to treat 4 months as optimistic until someone shows how it was estimated.

**6. Absolutes and unsourced claims, to answer in writing:**
- "Everyone on the team agrees": how many people, and did you ask them?
- "Nobody wants to touch the old code": who said that?
- "Every outage comes from the legacy service": your own list says 4 of 9 did not.
- "Basically go away": what is the evidence for the new service's incident rate?

**7. Record of your thinking.** Before the next step, write in `brief.md` your confidence from 0 to 100 that the rewrite is the right call by Thursday, and what would change it. Compare that with your final confidence at the end. A good-looking text doesn't show that thinking happened: a model can produce six clear pages with none. The change in your confidence is the evidence.

**8. Plain statement.** You can't write it honestly yet. The first question is what the 30% counts. If the answer is "incidents only," the case weakens sharply. If it's "all engineering toil," the case has to be argued on different terms. Go back to testing claims, not to polishing.

**9. Cold read.** Ask one colleague who doesn't know the background to read the final text by Wednesday and say in two sentences what they understood. Compare that with what you meant.

**10. Unchecked, and what this can't promise:**
- The source and definition of the 30% figure.
- The 4-month estimate and how it was made.
- Whether all 9 incidents really took about 5 hours each (a median or range would be better than the average).
- Whether the new service will have a lower incident rate at all.
- The cost of the feature work not delivered during the rewrite.

This method can make your claims testable and show which ones fail. It can't tell you whether the rewrite is the right decision, and it doesn't guarantee better thinking.

**Next action (30 minutes, today):** find where the 30% figure came from: the incident tracker, on-call logs or time tracking. Write the number's definition in one sentence. Then write your confidence in `brief.md` before the mess.
