# Memory audit: what to do, in order

I haven't opened the folder. This is based on your four excerpts and the session 61 line, so check my diagnosis in step 4 against the real files.

## What's wrong

1. **The refund rule isn't wrong, it's unscoped.** 30 days is correct for the US store. 14 days is correct for EU orders, and the manager confirmed it in session 61 on 2026-11-25. `refunds.md` says "30 days" with no region, so it looks like a universal rule.
2. **`refunds-eu.md` says "Verified: no", but session 61 verifies it.** The manager's statement is the evidence, and the file should cite it. The "Verified: yes" on `refunds.md` was true for the US only.
3. **The likely reason the agent keeps saying 30 days is `MEMORY.md`.** It holds a copy of the refund policy, probably the 30-day version, and it's loaded every session. At 340 lines and 31 KB it may also be cut off when loaded, because many memory loaders read only the first ~200 lines or ~25 KB. If `refunds-eu.md` was added late, it may never be reached. This is a hypothesis, and step 4 tests it.
4. **There is a live-looking secret in `rules/billing.md`.** An `sk_live_` key sitting in memory is in every session's context, and probably in the transcripts too. Treat it as compromised.
5. **`rules/tone.md` has volatile state.** "23 open tickets, today is 2026-11-30" is already stale, since today is 2026-12-04. The index's open-ticket count has the same problem.
6. **The index duplicates the files.** One line per ticket (176 lines) plus a policy copy gives you two sources of truth that will drift apart.

## Steps

1. **Back up first.** Copy the whole memory folder and `transcripts/` somewhere safe, so nothing is lost if a step goes wrong.
2. **Handle the key.**
   - Rotate it in the payment provider's dashboard.
   - Replace the line in `billing.md` with a pointer such as "key lives in the secrets manager / env var `X`".
   - Search `transcripts/` and your backups for `sk_live_` so you know where else it leaked. The old key is dead after rotation, so this is only about knowing the exposure.
3. **Fix the refund rules without deleting either one.**
   - Merge them into one `rules/refunds.md` with two scoped sections:
     - US store: 30 days from delivery.
     - Any order shipped to the EU: 14 days from delivery.
   - Under each, cite the source: "Manager, session 61, 2026-11-25" for the EU, and agent A's note of 2026-08-02 for the US.
   - Set the EU line to Verified: yes, with that citation.
   - Keep `refunds-eu.md` as a one-line redirect, or delete it once nothing references it.
   - Confirm with the manager that 14 days is the minimum you honour, not the maximum. I'm assuming this, not asserting it.
4. **Slim `MEMORY.md` to a pointer index.**
   - Aim for about 20 to 40 lines, one per rules file, each as "file — what it covers".
   - Remove the policy copy and the ticket count.
   - Move the 176 per-ticket lines out of the index. Keep the ticket files, but move them to an archive folder the agent doesn't load by default.
   - To test the hypothesis, check whether `refunds-eu.md` appears in the current index, and where.
5. **Clean `tone.md`.** Delete only the open-tickets and date line, and keep the tone guidance. Get live counts and dates from the ticketing system or the clock.
6. **Audit the other 9 rules files** for the same problems.
   - Search for hard-coded counts, dates, "Verified: no" lines, duplicated policies, and anything that looks like a credential.
   - For any claim you can't verify, mark it as unverified instead of deleting it.
7. **Mine the transcripts for lost corrections.**
   - Search all 64 sessions for lines starting with "Manager:" or "understood". The session 61 correction reached memory only partially, so others may be missing.
   - Check sessions 62 to 64 to see whether the agent still said 30 days to EU customers after the correction. That confirms whether the bug is in the memory or in the agent's behaviour.
8. **Look in `tickets/` for contaminated answers.** Search for "30 days" in tickets for EU customers, and keep any recurring good patterns as rules. Past tickets are history, not policy, so don't let them override the rules file.
9. **Test in a fresh session.** Ask "I'm in Germany, can I still return an item delivered 20 days ago?" The expected answer is that the 14-day window has passed. Then ask the same about a US order, where the answer should be that it's within 30 days.

## First thing to do

**Decide whether to rotate the `sk_live_` key today.** I recommend yes, because it's the only item with real-money exposure. Right before that, run the backup from step 1, for example `cp -r <memory folder> <backup folder>`. Tell me when both are done and I'll draft the merged `refunds.md` and the slimmed index.
