**Mode:** run the session, starting at Stage 3. Your pasted text is your messy first draft. Your workspace would be `thinking/checkout-rewrite/`. I haven't run the helper scripts, and every calculation below is by hand from your numbers.

**Before you read further:** write down one number, from 0 to 100, for how confident you are that "we should rewrite it." You'll compare it with a second number at the end. The calculations below may move you, and that movement is the thing to record.

## 1. Plan (today is Fri Dec 4, decision Thu Dec 10)

| Step | Minutes | When |
|---|---|---|
| Freeze your text as v0, then write more (it's about 140 words, which is a note, not a draft) | 20 | Today |
| Claim ledger (table below) | 15 | Today |
| Test the claims: pull the incident log and ask the team individually | 30 | Mon |
| Tidy passes (3 × 15) | 45 | Mon and Tue |
| Plain statement | 5 | Tue |
| Thinking receipt | 10 | Tue |
| Cold read | 10 | Wed |

That's 135 minutes across four days. If you have less, cut to one tidy pass.

## 2. You write; I don't

I won't write your conclusion or memo. I'll ask questions, pull out claims, do arithmetic, flag absolutes, and review at the end. A skeleton you fill in: "I think ___ because ___ (number). The strongest thing against it is ___. I would change my mind if ___."

## 3. Messy draft, kept

Save your paste unchanged as v0 and don't edit it. Then write 400–800 more words in 20 minutes. Don't delete anything, and mark lookups as `[CHECK]`. If you can't bear to keep a sentence, put it in a junk file. If you get stuck, try: "tell me what you'd say to the team on Thursday, then write down what you said."

## 4. Claim ledger

| ID | Claim | Test needed | Status |
|---|---|---|---|
| C1 | Incidents eat about 30% of our time | calc, source | **Fails** (see 5) |
| C2 | 9 incidents × 5 h × 3 engineers | source (incident log) | Open |
| C3 | Every outage comes from legacy | counterexample | **Contradicted by your own text** |
| C4 | Everyone agrees the rewrite is cheaper long run | source, counterexample | Open |
| C5 | Nobody wants to touch the old code | example, so-what | Open |
| C6 | Rewrite takes 4 months, whole team | reversal (what if 8 or 12?) | Open |
| C7 | After the rewrite, incidents basically go away | counterexample, reversal | **Contradicted in part** |
| C8 | New stack is more fun, helps hiring | so-what (how many hires?) | Open |

## 5. Calculations

- **Incident load:** 9 × 5 h × 3 engineers = **135 engineer-hours** in 6 months.
- **Capacity:** 6 engineers × 130 h × 6 months = **4,680 hours**.
- **Share:** 135 / 4,680 = **2.9%**, not 30%. Your 30% would be 0.30 × 4,680 = 1,404 hours. About 1,270 hours are unaccounted for. Either they exist outside the incident log (on-call, context switching, follow-up work), or the 30% is a feeling.
- **Rewrite cost:** 4 months × 6 × 130 = **3,120 engineer-hours**.
- **Payback on incident time alone, if the rewrite removed every incident:** 3,120 / 270 hours per year = **about 11.6 years**.
- **Only legacy-caused incidents:** 9 − 4 = 5 incidents, so 5 × 5 × 3 = 75 hours per 6 months, which is 150 per year. Payback is 3,120 / 150 = **about 21 years**.
- **If the 30% were true:** 1,404 hours per 6 months, so payback is 3,120 / 2,808 per year = **about 1.1 years**.

So the whole case hinges on C1. At 30% the rewrite pays for itself in about a year. At the 2.9% your incident count supports, it doesn't pay back on incidents alone. Your other reasons (nobody touching the code, hiring) aren't measured yet, and they'd have to carry the decision.

## 6. Absolutes and unsourced claims

- "**Every** outage comes from the legacy service": your own text contradicts it, since 4 of 9 were the payment provider.
- "Incidents should **basically go away**": 4 of 9 (44%) came from a provider the rewrite doesn't change.
- "**Everyone** agrees": ask each of the 6 engineers privately for their number and their reasoning. Do you have a counterexample or a source?
- "**Nobody** wants to touch the old code": does that have a cost in hours or lost features? If so, measure it.

That's 1 absolute contradicted outright, 1 contradicted in part, and 2 with no source.

## 7. Record of thinking

Write your before-number now (confidence and one sentence). Keep a list of surprises, such as "30% turned out to be 2.9%." For each gap, note how it closed. A clean-looking memo proves nothing about your thinking, because a model can produce six clear pages with none. The receipt is what shows whether your mind moved.

## 8. Plain statement

Write your conclusion in at most 2 sentences and 45 words, including the numbers it depends on. If you can't, go back to testing claims, not to polishing.

## 9. Cold read

On Wed Dec 9, give the plain statement to someone outside the team, or to a reviewer agent. Have them say in two sentences what they understood, then compare that with what you meant.

## 10. Unchecked, limits, next action

- **Unchecked:** the incident log, what "30%" was counting, rewrite overrun risk (I have no figure for it), and the cost of the old code on feature speed.
- **Limits:** this method can't guarantee a better decision. It can show you whether your reasons survive being tested.

**Next action, 20 minutes, now:** save the paste as v0, then write the messy continuation. I can set up the workspace folder and scripts if you want.
