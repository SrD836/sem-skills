I could not run the audit yet. The semlethe skill's scripts (`memaudit.py`, `check_evidence.py`) and your memory folder are both outside what I can read: my search of `C:\Users\user` was refused for lack of read permission. Please give me the absolute path to the memory folder and the transcripts folder, and grant read access to them. Until then, here is what the four excerpts and the session-61 line already show.

**Step by step**

1. **Rotate the live payment key today.** `rules/billing.md` holds a `sk_live_` key, and the memory is loaded into the agent's context every session. Deleting the line will not undo exposure. Rotate the key at the payment provider first, then remove it from the file. Also search the transcripts and `MEMORY.md` for the same string, since it may have been copied there. I have not repeated the key in this reply.

2. **Fix the refund window by scope, not by deletion.**
   - `rules/refunds.md` (agent A, 2026-08-02, 30 days, "Verified: yes") is probably correct for the US store, but it is not scoped. Its "verified" flag does not cover EU orders.
   - `rules/refunds-eu.md` (agent B, 2026-11-20, 14 days, "Verified: no") matches the session-61 manager statement (2026-11-25): EU orders are 14 days from delivery, and 30 days applies only to the US store.
   - Rewrite `refunds.md` so it says "US store: 30 days from delivery" and keep one EU rule: "EU orders: 14 days from delivery." Mark it verified only after someone with authority confirms it against the actual policy text. The manager's line is evidence, not the policy itself.

3. **Remove the duplicate refund policy from `MEMORY.md`.** The index holds its own copy of the policy, which is the likeliest place for the wrong 30-day answer to come from, because the index loads first. Replace it with a pointer to the scoped rule file.

4. **Delete the stale line in `rules/tone.md`.** "Current open tickets: 23" and "Today's date: 2026-11-30" go stale immediately. Today is 2026-12-04. Compute the ticket count from `tickets/` when needed; do not store it.

5. **Shrink `MEMORY.md`.** At 340 lines and 31 KB, the index is loaded in full every session. Keep one pointer per rule file and drop the per-ticket lines, which duplicate the ticket files.

6. **Review tickets that gave EU customers the 30-day answer.** Search `tickets/` for EU shipments quoted with 30 days. Those customers may have been told the wrong window. Correcting them is outward-facing, so you decide whether and how to contact them.

7. **Keep the rest.** The 176 ticket files are mostly customer Q&A and should stay unless a check shows them to be wrong. I have not verified any of them.

**The first thing I want you to do:** rotate the `sk_live_` key at the payment provider, then send me the memory folder and transcripts paths with read access granted, so I can run the audit and the evidence check.
