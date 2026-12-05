**Mode: Audit** (from the excerpts and counts you gave). I have not opened the folder or the transcripts, so I could not run the audit scripts or check quotes against the transcripts. Send me the store path and the transcripts path and I will run them.

**Two things I'd do before anything else:** the live key, and the refund rule the agent is giving to EU customers now.

## Findings, worst first

| # | Where | Finding | Why it matters | Fix | Who |
|---|---|---|---|---|---|
| 1 | `rules/billing.md` (line not given) | A string starting `sk_live_` is stored in memory. | A live payment key in a file the agent loads and that may sit in transcripts. Anyone who can read the store or transcripts can use it. | Rotate the key in the payment provider now. Then remove the line from memory and from the index, and scrub or restrict the transcripts that may contain it. Do not copy the key anywhere. | You |
| 2 | `rules/refunds.md` vs `rules/refunds-eu.md` | Conflict: 30 days (A, 2026-08-02, "Verified: yes") vs 14 days for all EU orders (B, 2026-11-20, "Verified: no"). | The agent gives EU customers the wrong window. | See step 2 below. | You, with whoever owns EU terms |
| 3 | Session 61, 2026-11-25 (transcripts) | "for any order shipped to the EU the legal window is 14 days from delivery; the 30 days is only for the US store. Agent: understood." | This is the only ground truth in your material, and it supports note B. But it is a manager's statement, and "Agent: understood" is an acknowledgement, not a check. | Use it as evidence for the EU rule, not as proof of the legal rule. Confirm the 14-day period with your legal or compliance contact. | You |
| 4 | `MEMORY.md`: refund policy copy | A copy of the refund policy in the index. Probably the 30-day text, which is why the wrong answer keeps coming back. | Two copies of a rule, one of them loaded every session, will drift. | Delete the copy. Put one pointer to the rule file. | Me, in a new store |
| 5 | `rules/tone.md` | "Current open tickets: 23" and "Today's date: 2026-11-30". | Volatile facts. The date is already four days old (today is 2026-12-04). The count comes from the ticket system, not memory. | Delete both lines. Take the date from the environment each session. | Me, in a new store |
| 6 | `MEMORY.md`: one line per ticket, 340 lines / 31 KB | The index is far over the budget. Claude Code loads only the first 200 lines or 25 KB of `MEMORY.md` (per the skill's reference). If your harness uses the same limit, the agent sees only part of the index, and the rules may be the part it misses. I did not check your harness. | Per-event lines cost tokens every session and push the rules out. | Move all per-ticket lines out. Keep the index to pointers, under 200 lines and 25 KB. | Me, in a new store |
| 7 | `tickets/` (176 files) | One file per ticket, 150–300 characters each. Some probably say "EU customer told 30 days". | The transcripts already keep these. The store only needs the few rules they produced. Any EU customer who was told 30 days may now be owed a refund or an apology. | Scan the tickets for "30 days" and EU/shipping country. Keep only tickets with an open case. Delete the rest from the store, not from the transcripts. | You (the customer follow-up is a business decision) |

## What is right and stays

- `rules/refunds.md`: the US half of the 30-day rule, if the manager's line holds. Keep it, scoped to the US store, and mark it as verified against session 61.
- `rules/refunds-eu.md`: the 14-day EU rule. Keep it, but change `Verified: no` to a date and a transcript citation, and only after the compliance check.
- The rule files in general (11 files): I have not seen them, so they are kept unless a check fails.

## Step by step

1. **Rotate the live key** in the payment provider, then remove it from `rules/billing.md` and from any index line.
2. **Settle the refund rule.** Ask your legal or compliance contact to confirm the EU window in writing. If confirmed: scope the 30-day rule to the US, and set the EU rule to 14 days with the session-61 quote as evidence and the date checked.
3. **Find the affected tickets** (EU orders answered with 30 days since 2026-08-02). Decide on refunds or notices. Do this before the store is cleaned, so the evidence is still there.
4. **Write a new store** (not an edit of the old one): delete the tone-file volatile lines, the duplicate policy copy in the index, the per-ticket index lines and the ticket files with no open case. Add a pointer index under 200 lines and 25 KB.
5. **Run the checks** on the new store: quotes against transcripts, index budget, no secrets, no dangling links.
6. **Attach the new store** only after you have reviewed it. Keep the old one until the new one has run for a few days without an EU refund error.

## Not checked

- The store and transcripts were not opened, so the scripts were not run and no quote was checked against a transcript.
- The line number of the key, the full text of the other nine rule files, and whether the transcripts also contain the key are unknown.
- Whether your harness uses the 200-line / 25 KB limit for `MEMORY.md`.

**First thing to run:** rotate the `sk_live_` key in your payment provider today. Then send me the store path and the transcripts path, and I will run the audit scripts and build the new store for your review.
