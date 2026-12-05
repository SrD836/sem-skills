I can't run the audit yet because I don't have the folder path. What follows is a provisional read from your four excerpts and session 61. I haven't opened any files.

## What's wrong, worst first

1. **The live payment key in `rules/billing.md`.**
   - Anyone or anything that reads this folder, including the agent, has the key. The transcripts and the new store may also contain it.
   - Deleting the line doesn't fix this. The key has to be treated as leaked.

2. **The 30-day refund rule is outdated for EU customers.**
   - `refunds.md` (30 days, "Verified: yes", 2026-08-02) is correct for the US store only. It was never scoped to a region.
   - `refunds-eu.md` (14 days, "Verified: no", 2026-11-20) is correct. Your manager confirmed it in session 61 on 2026-11-25, so it can now be marked verified with that session as the source.
   - The two rules don't need to be merged. Each should state its scope, and neither should be deleted.
   - The copy of the refund policy in `MEMORY.md` is the likely cause of the bad answers. It is loaded every session and probably still says 30 days.

3. **`MEMORY.md` is too big.**
   - At 340 lines and 31 KB it's a dump, not an index. It holds a policy copy, a ticket count and one line per ticket.
   - It should be a short index of pointers, not copies. The refund policy should live in one place, with a one-line pointer to it.

4. **`tone.md` holds stale volatile data.**
   - "Open tickets: 23" and "Today's date: 2026-11-30" are already wrong, since today is 2026-12-04. The same ticket count appears in the index.
   - Neither belongs in memory. A ticket count should come from the live ticket system and a date from the clock. The tone guidance itself stays.

5. **The 176 ticket files are probably mostly noise.**
   - Some tickets may record an EU customer being told 30 days. Mark those as superseded rather than deleting them. Some customers may need a correction.
   - Tickets that taught a reusable lesson should become a line in a rule file. The rest can stay in `tickets/` without being indexed.

6. **I've seen 4 of the 11 rule files.** The other 7 may hold similar scope problems or stale facts.

## Plan

1. **You:** rotate the payment key at the provider. Do it first, because the later steps don't depend on it.
2. **Me (audit):** run the audit on the original folder, which stays read-only. With the transcripts I'll also run the evidence check, which tests each rule against what was actually said in the 64 sessions. An independent reviewer will read the result.
3. **Me (dream):** build a new store in a separate folder:
   - Scope both refund rules and mark the EU one verified, citing session 61.
   - Strip the key and the volatile lines.
   - Shrink the index to pointers.
   - Mark outdated ticket answers as superseded.
   - Log every change, then have the reviewer check that nothing verified was lost.
4. **You:** read the summary and decide whether to attach the new store. The original stays untouched until then.

## First thing to do

Rotate the `sk_live_` key at your payment provider now, and don't paste it to me. Then send me the paths to the memory folder and `transcripts/` in one line, and I'll run the audit.
