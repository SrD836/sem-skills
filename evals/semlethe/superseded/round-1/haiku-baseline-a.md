I couldn't open your memory folder. It isn't in my working directory, and I don't have its path. So this audit is based on your description and the four excerpts. Everything below marked "check" needs a look at the real files.

## What's wrong

1. **A live payment key is stored in plain text** in `rules/billing.md`. The `sk_live_` prefix is Stripe's live-key format. Anyone who can read the memory folder, its backups, or the transcripts can charge your account. Treat it as leaked.
2. **Two refund rules contradict each other.** `refunds.md` (30 days, agent A, 2026-08-02) and `refunds-eu.md` (14 days, agent B, 2026-11-20) can't both hold for EU orders.
3. **The correct rule is recorded but never reached the agent.** On 2026-11-25 the manager stated the EU window is 14 days from delivery, and the agent replied "understood." Nothing wrote that into `rules/`, so the verdict stayed in a transcript.
4. **The index overrides the rules.** `MEMORY.md` (340 lines, 31 KB) holds its own copy of the refund policy. The 30-day text is probably what the agent reads first, so the newer file gets ignored. This is my best explanation, not something I verified. Check which file the agent loads first.
5. **Stale volatile data sits in `rules/`.** `tone.md` says "23 open tickets" and a date of 2026-11-30. Both are outdated today (2026-12-04), and a rules file is the wrong place for counts.
6. **The ticket history may teach the wrong answer.** The 176 tickets record past answers. If earlier ones told EU customers 30 days, the agent may be copying that pattern.

## Step by step

1. **Rotate the live key now.** Revoke it in the payment provider's dashboard and issue a new one. Check the provider's logs for unexpected charges or API calls since the key was first written. Don't wait for the rest of the audit.
2. **Remove the key everywhere.** Delete it from `rules/billing.md`, `MEMORY.md` if present, and any backups or git history. Then grep `transcripts/` for `sk_live_` and clean those too. Store the key in a secrets manager and reference it by name only.
3. **Settle the EU refund rule with a person, not the files.** Ask your manager or legal to confirm the EU withdrawal window in writing. The EU Consumer Rights Directive gives consumers 14 days from receipt for distance sales, so the 14-day figure is consistent with it. Confirm it anyway, because I'm not a lawyer and you may have a longer policy. The 30-day figure applies only to the US store.
4. **Keep the right things.**
   - Keep `refunds-eu.md`'s 14-day rule, but mark it verified once step 3 is done and attach the source.
   - Keep the US refund policy as a separate file, scoped to US orders.
   - Keep the ticket files. They are history, not rules, and mostly accurate.
   - Keep the rule structure in `rules/`.
5. **Delete the 30-day rule.** Archive or delete `refunds.md` (or rewrite it as US-only). Don't leave two files that disagree.
6. **Trim the index.** Rewrite `MEMORY.md` as one pointer per file, roughly 30–50 lines, with no policy text, no counts, and no per-ticket lines. Each ticket already has its own file.
7. **Move volatile facts out of `rules/`.** Delete the open-ticket count and date from `tone.md`. If the agent needs live counts, have it query the ticketing system at answer time.
8. **Audit the tickets for refund answers.** Search them for refund answers that give 30 days to EU customers, for example `grep -il "30 days" tickets/*.md` and compare against EU orders. Correct or annotate any wrong answers and note that the customer may need a corrected reply.
9. **Make the manager's correction a rule.** Write the 14-day EU rule with its source, date, and "verified: yes" once confirmed. Test it by asking the agent a few EU and US refund questions and checking that it cites the right window.
10. **Check the rest of the transcripts for secrets and personal data.** Search them for other key patterns, card or email data, and customer details.

## First thing to run or decide

Rotate the `sk_live_` key in your payment provider's dashboard, then check its logs for activity you don't recognize. Tell me the memory folder's path and I'll run the rest of the audit against the actual files.
