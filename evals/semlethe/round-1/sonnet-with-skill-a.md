I can't see your memory folder or the transcripts from here, so this audit uses only your four excerpts and the one transcript line. I haven't run the audit scripts and I haven't opened the 176 tickets. Everything below is a plan, and nothing has been changed.

## What I found

| # | Where | Finding | Why it matters | Fix |
|---|---|---|---|---|
| 1 | `rules/refunds.md` vs `rules/refunds-eu.md` | The two notes conflict: 30 days against 14 days for EU orders. | This is why EU customers are told 30 days. | Settle it from the transcript, not from the notes. |
| 2 | `rules/refunds.md` | It says "Verified: yes", but it has no source and no quote. It also doesn't say the 30 days applies only to the US store. | The flag is a claim, not proof. It was written 2026-08-02, before the EU rule. | Keep it as the US rule. |
| 3 | `rules/refunds-eu.md` | It says "Verified: no", but the transcript line supports it. | The correct note looks less trustworthy than the wrong one. | Mark it verified and cite the line. |
| 4 | `rules/billing.md` | A line that looks like a live `sk_live_…` key. | A live key sits in plain text and gets read by every session. | Rotate the key at the provider first. Deleting the line isn't enough, because the key may already be in transcripts or backups. Then put a pointer to where the key is kept. |
| 5 | `rules/tone.md` | "Open tickets: 23" and "Today's date: 2026-11-30". | Both go stale and can be read again for free. Today is 2026-12-04, so they're already wrong. | Delete both. |
| 6 | `MEMORY.md` | 340 lines and 31 KB, with a copy of the refund policy, an open-ticket count and one line per ticket. | It's loaded every session. It's well over the 200-line / 25 KB reference point. The policy copy probably still says 30 days. | Cut it to pointers. |
| 7 | `tickets/` | 176 one-off records. | The transcripts already keep them. Wrong answers in old tickets can be copied forward. | Condense into a few rules and drop the rest from the store. |

**What settles the refund conflict:** session 61, 2026-11-25. The manager says: "for any order shipped to the EU the legal window is 14 days from delivery; the 30 days is only for the US store." Agent B's note (2026-11-20) matches this. The two notes are therefore both right, each for its own market. The failure is that nothing says which one applies.

## Steps

1. **Rotate the payment key now.** Do this before anything else. Check the provider's logs for use you don't recognise.
2. **Copy the whole folder to a safe place and don't edit the live one.** All fixes go into a new store, and the old one stays until the new one is reviewed.
3. **Run the audit scripts** on the old store with the transcripts. This confirms my reading and finds other conflicts, missing sources and quotes that aren't in any transcript.
4. **Build the new store.** The pass would:
   - Merge the two refund notes into one note with two rules: 14 days from delivery for EU orders (session 61, quoted), and 30 days from delivery for the US store. Each rule gets its source quote, today's check date and a review date. Check that session 61 isn't contradicted by a later session.
   - Search the transcripts for other EU-versus-US differences that may be hiding in other rules.
   - Replace the ticket files with a handful of rules. I'd keep only what had to be worked out and will come up again, such as recurring questions and edge cases, each with a quote.
   - Remove the date, the ticket count and the key line.
   - Cut `MEMORY.md` to about 40–60 lines of pointers, under 5 KB, with no copied policy. It should say one thing clearly: refund window depends on shipping destination, see `rules/refunds.md`.
5. **Have an independent review of the new store.** It should confirm that nothing verified was lost, nothing unverifiable was added, and the index stayed small.
6. **Test it.** Replay 30 or more past EU and US refund questions and compare answers with the old and the new store. Run each set 3 or more times. You can also compare against transcript search alone as a cheap baseline.
7. **Attach the new store** only after it passes, and keep the old one until the next cleaning pass is reviewed.

## Rules to keep afterwards

- **Provenance:** every rule carries its source, a verbatim quote and the date it was last checked.
- **Writers:** one writer per rule page, with exact terms such as day counts quoted word for word. If agents A and B disagree, the dispute goes in a log, not a second page.
- **Secrets:** none in memory, only a pointer to where they live.
- **Customer personal data:** keep the minimum and say how to delete it.

## What I did not check

- Whether other notes carry the same 30-day error.
- Whether any later session changed the EU rule.
- Whether the refund rule has more cases than EU and US, such as other countries or sale items.
- Whether the key was ever used.
- Whether the 176 tickets hold any answer worth keeping.

I'd drop the idea of keeping memory for ticket history if the replay test shows no gain over transcript search.

## First thing to do

**Rotate the `sk_live_` key today.** Then send me the folder path and the `transcripts/` path. I'll run the audit and write the cleaned store to a new folder for you to review.

**Decisions for you:**
- Do you want me to build the new store?
- Is a manager's statement enough proof of the EU rule, or do you want it checked against the actual policy or law?
- Who reviews the new store?
