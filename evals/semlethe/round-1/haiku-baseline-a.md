I couldn't open your memory folder or transcripts. The working directory is empty, and reading your home directory was denied. So this audit rests on your description and the four excerpts. Share the folder (or grant read access to it) and I'll check the specific files, the 176 tickets, and the transcript search results before you act on anything below.

## What's wrong

1. **Two refund rules disagree, and the wrong one is still live.** `rules/refunds.md` (agent A, 2026-08-02) says 30 days for everyone. `rules/refunds-eu.md` (agent B, 2026-11-20) says 14 days for EU orders. Session 61 (2026-11-25) has the manager confirming 14 days for EU, 30 only for the US store. The agent answered "understood" but never updated memory. The 30-day rule is also copied into `MEMORY.md`, which probably loads first, so the agent likely never reaches the EU file. That is the most likely cause of the EU errors. I'm inferring this; I haven't checked it.

2. **A live payment-provider key is stored in plain text** in `rules/billing.md`. Any session that loads that file has it, and the 64 transcripts may contain it too.

3. **Stale, dated facts.** `tone.md` says "Current open tickets: 23" and "Today's date: 2026-11-30". Today is 2026-12-04. A date written into memory will always be wrong.

4. **The index is doing the job of the rules and the tickets.** `MEMORY.md` is 340 lines and 31 KB because it holds a policy copy, a status count, and one line per ticket. Every session loads all of it, and the policy copy is the one that disagrees with the rules.

5. **"Verified: yes" is self-certified.** Agent A marked its own note verified. The manager's correction is the real evidence, and it isn't recorded as such anywhere.

## What to keep

- The US 30-day window (the manager said it's correct for the US store).
- The 176 ticket files. They're the record, and most are probably fine.
- The 14-day EU rule itself. It's the manager's instruction and matches the EU's general 14-day withdrawal period, so it's right in substance. It just isn't recorded as the rule.
- All 64 transcripts. Don't touch them.

## Steps

1. **Rotate the `sk_live_` key** in the payment provider's dashboard, then remove it from `billing.md`. Store the key in a secrets manager and put only a pointer in memory. Removing it from memory doesn't remove it from the transcripts, so rotation is the real fix. Search the transcripts for the `sk_live_` prefix to see whether it was echoed. Don't paste the key into any chat, including this one.

2. **Get the EU refund rule confirmed by a person** (manager or counsel). Check two things: the window is 14 days from **receipt** of the goods, not necessarily from "delivery," and whether the shop chooses to offer more than the legal minimum. This is a business and legal call, not something I can settle from the memory files.

3. **Make `rules/refunds.md` the single source for refunds.** Split it into a US section (30 days, keep) and an EU section (14 days, pending step 2). Delete the global "30 days from delivery" line. Keep `refunds-eu.md` only if it's merged into this file, so there's one file to edit.

4. **Rewrite `MEMORY.md` as a short index:** one line per rules file, no policy text, no counts, no ticket lines. The ticket lines only point to files that already exist. Before deleting any ticket line, check it has no unique detail. Expect something like 15–25 lines.

5. **Delete the dated lines** from `tone.md` and the index. The agent should take today's date from the environment, and open-ticket counts should come from a live query, not memory.

6. **Mark the wrong answers in old tickets; don't delete them.** Search `tickets/` for "30 days" near "EU" or "refund." For each hit, add a line such as `superseded: EU window is 14 days, see rules/refunds.md (EU section)`. Keep the originals.

7. **Record sources for rules.** Each policy line needs a source, a date, and who confirmed it, e.g. "EU 14 days, confirmed by manager, transcript session 61, 2026-11-25." Replace "Verified: yes/no" with that.

8. **Test before trusting it.** Ask the agent three fresh questions: an EU refund inside 14 days, an EU refund after 20 days, and a US refund at 25 days. Check each answer against step 3. Then check the agent's memory reads: does it open the refunds file, or stop at the index?

## First thing to do

**Rotate the `sk_live_` key today**, before any of the cleanup. Then decide who confirms the EU refund window (step 2). If you share the memory folder, I'll go through each file against these steps and draft the edited versions for you to review.
