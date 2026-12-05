I can't run the audit scripts yet because I don't have the folder path. **Please send the memory folder path, and the `transcripts/` path if it's elsewhere.** Below is a provisional plan based on your excerpts. I'll confirm each point against the files once I have the paths.

## What I think is wrong, worst first

1. **A live payment key is in `rules/billing.md`.** Treat it as leaked, because it sits in a file the agent reads and may repeat. It may also be in `MEMORY.md` or in the transcripts.
2. **The refund conflict is a scope problem.** Both rules are probably correct for their own store.
   - `refunds.md` says 30 days, "Verified: yes", written 2026-08-02. That was probably true for the US store only.
   - `refunds-eu.md` says 14 days, "Verified: no", written 2026-11-20. Session 61 (2026-11-25) confirms it: the manager said 14 days from delivery for any order shipped to the EU, and 30 days only for the US store.
   - `MEMORY.md` has its own copy of the refund policy, and I expect it's the 30-day version. That is the likeliest reason the agent keeps giving EU customers 30 days, since the index is read first.
3. **`MEMORY.md` is too big.** At 340 lines and 31 KB, it holds a copied policy, a ticket count and one line per ticket. The copied policy goes stale. The count goes stale too. The ticket lines duplicate the ticket files.
4. **`rules/tone.md` holds volatile state.** "Open tickets: 23, today's date 2026-11-30" is already wrong. The agent shouldn't treat it as fact.
5. **The 176 ticket files are low-value history.** They are one-off exchanges, and any lasting lesson in them belongs in `rules/`.

## Steps, without losing anything that is right

1. **Rotate the payment key** in the provider dashboard. Do this before any file cleanup.
2. **Back up the folder** by copying it. I won't modify the original, and any cleaned store will be written to a new folder.
3. **Remove the key** from `billing.md`, `MEMORY.md` and the transcripts. Keep the rest of the billing rule.
4. **Scope the refund rules:**
   - Make `refunds.md` say "US store: 30 days from delivery".
   - Mark `refunds-eu.md` as verified, citing session 61, 2026-11-25. Mark the date and source on both.
5. **Delete the policy copy from `MEMORY.md`.** Replace it with a pointer to the two refund files.
6. **Cut `MEMORY.md` to a short index,** about one line per rules file (11 lines). Remove the ticket count and the per-ticket lines.
7. **Strip the count and date from `tone.md`.** Keep the tone guidance itself.
8. **Check the tickets.** I'll find any that gave an EU customer the 30-day answer and pull any other lasting lessons into `rules/`. The tickets stay as an archive and aren't loaded at session start.
9. **Run an independent review** with the `semlethe-reviewer` subagent. It checks that no verified fact was lost, nothing unverified was added, the index is within budget and no secret remains.

## Decision for you

Some EU customers were probably told 30 days. Do you want to contact those customers? I can list them from the tickets.

## First thing to do

**Rotate the `sk_live_` key now, then send me the folder and transcripts paths.** I'll then run the audit and the evidence check and report back.
