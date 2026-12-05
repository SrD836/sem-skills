**Should you keep the change?** Keep it as a provisional change, not a proven one. The guide's rule "keep it if the score went up" is too weak for this test.

- **The scores overlap.** Old was 8 of 12 (range about 39 to 86%) and new was 10 of 12 (about 55 to 95%). Both are my estimates. A 2-case difference at n=12 is within noise.
- **The test couldn't have proved it.** Only the 4 failed emails could have improved. The best result possible is 4 improved and 0 worse. The skill's bar is at least 6 to 0, so a perfect run still wouldn't pass.
- **The 12 cases are used up.** You rewrote the prompt after seeing them, and you ran it once.
- **Keeping it is still low-risk.** You review every email anyway. The "Excited to share" failures are very likely fixed by a banned-phrase rule on its own.

**What I'd change:** the invented date and the stale invoice total are missing-information problems. A better prompt can't know either one. The fix is a short `facts-this-week.md` that you refresh every Friday. Anything not in it becomes `[CONFIRM: ...]`.

**The setup, in `<scratchpad>/friday-status-email-setup.md`:**
- **What you write:** a 5-line brief and three one-page files. They are the rules (`AGENTS.md` or `CLAUDE.md`), `facts-this-week.md` with dated facts per client, and `voice.md` with 3 emails you liked, 2 you hated and the banned openers. There is also a one-page skill, `friday-status-email`.
- **What you test:** the next 4 Fridays, 24 emails. Each week, draft every client with both the old and new prompt on identical facts, and send only the one you pick. Grade three yes/no checks:
  1. Every delivery date appears in the facts file.
  2. The invoice total matches the facts file.
  3. The email doesn't open with "Excited to share" or a similar opener.

  Check 3 is a plain text match. Checks 1 and 2 go to the `semscribe-judge` agent on a different model from the drafter. Also log your minutes of fixing per email.
- **How you decide next time:** compare case by case. Keep the new version only at 6-0, 8-1, 10-2 or 12-3 improved to worse. Anything less is "no evidence", so keep the simpler version. Don't edit the prompt during those 4 weeks.

A small gain may stay unproven even after 24 emails. The skill's own limit applies: these checks only cover the three failures you saw.

I couldn't run the scripts (`score.py`, `audit_memory.py`), because there are no results or memory files yet. Everything stays a draft, and nothing is sent.

Do you want me to run the `semscribe-reviewer` agent on the setup sheet before you rely on it?
