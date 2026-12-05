I haven't opened your files. This audit is based only on the four excerpts and the session 61 line you pasted, so treat the findings about the other 9 rule files and the tickets as things to check.

## What's wrong

1. **The refund rule is split by scope, not contradicted.**
   - `refunds.md` says 30 days, and that is correct for the US store. It reads as universal because it doesn't say "US only". Its "Verified: yes" has no source.
   - `refunds-eu.md` says 14 days for EU orders, and the manager confirmed that in session 61 on 2026-11-25. It was written on 11-20 as "Verified: no", before that confirmation. It is now verified but still labelled unverified.
   - Both files hold true information, so neither should be deleted. The fix is to scope them and add sources.
2. **The 340-line, 31 KB index is probably the main cause of the wrong answers.**
   - It contains a copy of the refund policy, and I'd guess that copy is the old 30-day text.
   - Agents read the index every session, so that copy competes with `refunds-eu.md`.
   - An index this size may also be truncated when loaded, so pointers near the end may never be read. Check your agent's load limit.
   - A policy copy in the index will also go stale the next time the policy changes.
3. **A live payment key is stored in `rules/billing.md`.** It is a secret in plain text, and it may also be in the index or in the transcripts. Rotating it is the only real fix.
4. **Volatile facts are stored as if they were rules.**
   - `tone.md` says "open tickets: 23, date 2026-11-30". Today is 2026-12-04, so it is already wrong, and an agent can't tell that.
   - The index also holds an open-ticket count.
   - Counts and dates belong in the ticketing system, not in memory.
5. **176 ticket files and 176 index lines are an event log, not memory.**
   - They cost context on every session for little value.
   - Some of them probably record the wrong "30 days" answer to EU customers, which matters for step 5 below.
6. **A small count mismatch.** 176 + 11 = 187, so `MEMORY.md` isn't included in your 187. Make sure nothing else is hiding in the folder.

## Steps, in order

1. **Back up the whole folder, untouched.** For example `cp -r memory memory_backup_2026-12-04`. Keep it outside the agent's path, because it contains the key. Nothing below deletes anything permanently.
2. **Rotate the `sk_live_` key** in the payment provider's dashboard, then replace it in `billing.md` with a pointer such as "key lives in the secret store". Search for other copies without printing them: `grep -rl "sk_live_" memory transcripts`. Also check whether it was ever shared elsewhere, such as chat or a repo. Keep the rest of `billing.md`.
3. **Fix the refund rules.**
   - Rewrite `refunds.md` as "US store: 30 days from delivery", with its source and date.
   - Update `refunds-eu.md` to "Orders shipped to the EU: 14 days from delivery, legal window. Verified: manager, session 61, 2026-11-25."
   - Add a one-line rule: for any other destination, don't answer from memory, ask the manager. I don't know your non-EU, non-US policy and the excerpts don't say.
   - Don't merge the files. Separate scoped files are easier to keep correct.
4. **Slim the index to a pointer list.** Aim for about 30–50 lines: one line per rule file saying what it covers and when to read it. Remove the policy copy, the open-ticket count and the per-ticket lines. Put `refunds-eu.md` near the top.
5. **Check which customers got the wrong answer.** Run `grep -rliE "30[- ]days?" memory/tickets` and compare the results against EU destinations. Telling an EU customer 30 days when the law gives 14 can mean a promise you now have to honor. That is your decision, not the agent's.
6. **Clean `tone.md`.** Delete the date and ticket-count lines and keep any actual tone guidance.
7. **Move the tickets out of the memory path** into `archive/tickets/`, with a single `archive/INDEX.md` for search. Before you move them, skim the 176 for repeated lessons ("customers ask X, the right answer is Y") and promote each one to a rule file with a source. That way nothing correct is lost.
8. **Audit the other 9 rule files and the transcripts.**
   - Look for dates, counts, "Verified: no", and facts stated without a scope or source.
   - Search the transcripts for manager corrections, for example `grep -rliE "legal|policy|actually|from now on" transcripts`. Session 61 is probably not the only correction that never reached the rules.
9. **Add a writing convention for the agent.** Every rule gets a scope, a source with date, and a verified status that names who verified it. Each fact lives in one place, and the index points to it instead of copying it. Nothing that changes daily goes into memory. When a rule is superseded, the agent edits it instead of adding a competing file, which is how this conflict started.

## First thing to do

Rotate the `sk_live_` key in your payment provider's dashboard now. It is the only item where waiting adds risk, and it doesn't depend on any other step. Once that's done, run the step 1 backup and send me the output of the step 5 grep. I'll help draft the corrected refund files and the slim index from that.
