I couldn't audit the folder itself. The memory folder isn't in this working directory (`/tmp/tmpfruhm8_n` is empty), so this audit is based on your four excerpts and the session 61 line. Send me the folder path and I'll go through all 187 files and the 64 transcripts.

## What the excerpts show

**1. The refund rule has three conflicting sources.**
- `rules/refunds.md` (agent A, 2026-08-02): 30 days, "verified: yes."
- `rules/refunds-eu.md` (agent B, 2026-11-20): 14 days for EU orders, "verified: no."
- Session 61 (2026-11-25), a manager's statement: EU is 14 days from delivery, and 30 days applies only to the US store.

The later, more specific sources point to 14 days for the EU. But none of them is a checked policy source, and agent A's "verified: yes" from August could still be right for the US. Nothing in memory says which file wins, so the agent can pick either one.

Context for the decision: under the EU Consumer Rights Directive (2011/83/EU), the statutory withdrawal period for distance sales is 14 days from receipt, not delivery. If your written policy promises EU customers 30 days, that's a business decision you can keep. If it doesn't, the agent is misquoting your terms. Get the actual current policy text and have someone who knows EU consumer law confirm it before you write anything into memory.

**2. A live payment key is stored in memory.** The `sk_live_` line in `rules/billing.md` is a credential, not a rule. It has to be rotated. Deleting it from memory isn't enough, because it may also be in transcripts, backups, or synced copies.

**3. `MEMORY.md` duplicates the other files.** It holds a copy of the refund policy, an open-ticket count, and one line per ticket. The policy copy is the stale-rule source, the count is already stale, and the per-ticket lines repeat `tickets/`.

**4. `rules/tone.md` contains volatile data.** "Open tickets: 23" and "Today's date: 2026-11-30" are wrong now (today is 2026-12-04). A date or count shouldn't live in memory. The agent should read the date from its environment.

**5. Ticket files likely contain the wrong answers the agent is copying.** 176 ticket files, many telling customers "Y" on refunds, can teach the agent the 30-day answer by example. Some customers may have been told 30 days and then refused.

## Steps

1. **Rotate the `sk_live_` key** in your payment provider now. Then search the memory folder, the transcripts, and any backups or git history for that key, and remove every copy you find. Don't paste the key into chat or logs.
2. **Snapshot the whole memory folder** (copy it elsewhere) before editing anything, so nothing is lost.
3. **Decide the refund policy** (owner plus EU-law review). Write one file, `rules/refunds.md`, with the current EU and US windows, the source document, the date verified, and the effective date. Merge anything right from `refunds-eu.md` into it, then delete `refunds-eu.md`. Keep the old 30-day text only in the archive, marked superseded.
4. **Shrink `MEMORY.md`** to one pointer line per file. Remove the policy copy, the ticket count, and the per-ticket lines. The `tickets/` folder already has that data.
5. **Remove the volatile lines from `tone.md`.** Keep the tone guidance.
6. **Find the wrong refund answers in `tickets/`.** Search for refund-window statements sent to EU customers. Move those files, and any transcripts you need, to an archive folder the agent doesn't load. Don't delete them. Then decide with the owner whether affected customers need a correction or a refund.
7. **Trace the error in the transcripts.** Find the first "30 days" statement for EU customers, then check whether any session after 2026-11-25 repeats it. If one does, the manager's correction never reached memory, and that's the root cause to fix.
8. **Add a write rule:** when a newer source conflicts with a memory file, update that file and note the change and its source and date. Don't create a second file on the same topic. Every rule needs a source and a date.
9. **Test in a fresh session.** Ask several EU and US refund questions and confirm the answers match the confirmed policy and cite the source. Repeat after any further change.

## First thing to run

Rotate the `sk_live_` key in your payment provider dashboard, then tell me the memory folder path. Once I have it, I'll run a search for the refund-window and key patterns across the folder and transcripts, and give you the list of affected files. I'd also need the current written refund policy for the EU and US stores, or the link to it, before step 3.
