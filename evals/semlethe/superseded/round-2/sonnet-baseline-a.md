# Audit of the support agent's memory

## What's wrong, in order of urgency

1. **A live payment key is stored in `rules/billing.md`.** This is the only security problem, and it doesn't depend on anything else here. If the key looks live, treat it as leaked. The folder may be synced, backed up or read by other agents, and the key may also appear in transcripts.
2. **The refund rule is wrong because it has no scope, not because one file is false.**
   - `refunds.md` (30 days) is correct for the US store but doesn't say so. Its "Verified: yes" was self-asserted by agent A in August.
   - `refunds-eu.md` (14 days for EU orders) is correct, but it is marked "Verified: no".
   - Session 61 (2026-11-25) has the manager confirming it: 14 days from delivery for EU shipments, and 30 days only for the US store. That came five days after agent B wrote the file, so it is your verification.
   - So both files are mostly right, and neither should be deleted. The bug is that the agent reads the unscoped 30-day rule and the 14-day rule gets lost.
3. **`MEMORY.md` is probably hiding the newer rule.** At 340 lines and 31 KB it is likely larger than what gets loaded each session, so the tail may be cut off. The EU rule is newer and probably sits near the end. It also contains a copy of the refund policy, which is probably the unscoped 30 days and is loaded every time. I can't confirm either from here, so check both.
4. **Volatile facts are stored as if they were permanent.** `tone.md` says "open tickets: 23, today's date 2026-11-30", which is already stale. `MEMORY.md` has its own open-ticket count, and the two may disagree. The helpdesk is the source for these numbers, not memory.
5. **The 176 ticket files and their index lines are clutter.** Each is a small "customer asked X, I answered Y" record. They bury the 11 rule files, but some of them may show customers who were given the wrong answer.

## Steps

1. **Rotate the payment key** in the provider dashboard. Then remove the line from `billing.md` and replace it with a note like "key lives in the secrets store, never here". Search the whole memory folder, `transcripts/` and any backups for `sk_live_`. A plain text search is enough. Don't paste the key into chats.
2. **Back up the folder** (a plain copy, kept private) before any edit.
3. **Fix the refund rules without losing anything:**
   - In `refunds.md`, change it to "US store orders: 30 days from delivery".
   - In `refunds-eu.md`, change it to "Verified: yes", with the source "manager, session 61, 2026-11-25". Add which orders count as EU (shipping address in the EU, per the manager's wording).
   - Add one line to both: "If the destination is unclear, ask or escalate. Don't default to 30 days."
4. **Rebuild `MEMORY.md` as a short index.** Use one line per file in `rules/`, which is 11 lines. Add one line pointing to the ticket archive, and remove the policy copy and the per-ticket lines. The policy lives only in the rule files, and the index just points to them.
5. **Remove the date and open-ticket count** from `tone.md` and `MEMORY.md`, keeping the tone guidance itself. Let the agent read the live count from the helpdesk.
6. **Move `tickets/` to an archive location that isn't loaded.** Don't delete it. Before moving, search it for tickets where an EU customer was told 30 days. Those customers got wrong information and may need a correction.
7. **Look for other lost corrections.** Search the 64 transcripts for manager corrections, using words like "legal", "only for", "actually" and "correction". Session 61 shows that rules are being corrected in conversation and never reaching the rule files. Add each real correction to the matching rule with its source and date.
8. **Add a convention for the future.** Every rule file gets a scope, a source (session or person) and a date. "Verified" must name a source. When two files conflict, the agent asks or escalates instead of picking one.
9. **Test it.** Start a fresh session and ask for a refund on an order shipped to Germany, one to the US, and one with an unclear destination. Expect 14 days, 30 days, and a clarifying question.

## First thing to run or decide

**Decide who rotates the payment key, and do it today.** Then run a text search for `sk_live_` across the memory folder and `transcripts/` to see how many places it leaked into, and tell me which files it's in. Nothing else on this list is urgent.
