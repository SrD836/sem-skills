I couldn't load the semscribe skill. It failed twice with an execution error. So what follows is my own setup, not that skill's.

## Should you keep the change?

Not on this evidence. You can adopt it as a trial, but don't treat it as proven.

- **The test isn't independent.** You rewrote the prompt after seeing the 4 failures, then scored it on the same 12 emails. A prompt aimed at those failures will do well on them.
- **Two emails is within noise.** The model's output varies run to run. At 12 cases, one email is about 8 points. Going from 8/12 to 10/12 after a single run could easily be luck. Run the old prompt a second time and it might score 9.
- **Some of your failures aren't a wording problem.** An invented delivery date and last week's invoice total mean the model didn't have this week's facts, or wasn't told what to do without them. Rewording the prompt won't reliably fix that.

Keeping the new prompt for now costs you nothing, because it's easy to reverse. Just call it "trial" until it passes the test below.

## What you write

**1. Weekly input (you fill it in every Friday, about 3 minutes).** This is the real fix for the date and invoice failures.
- Client name
- This week's done and next items
- Delivery dates (only confirmed ones)
- Invoice total for this week, or "none"

**2. Memory folder (small, stable facts only).**
- `clients.md`: the 6 clients, tone and contact for each, and anything they dislike.
- `style.md`: your voice. Include banned openers ("Excited to share", "Thrilled to", "Happy to announce") and a 2–3 line example of an opening you like.
- Don't store dates or invoice totals here. They go stale, which is how last week's total got quoted.

**3. Skill file (`friday-status-email`).** The rules below are the core of it:
- Use only dates and amounts from the weekly input. If one is missing, write `[TBC]`. Never estimate.
- Never open with a banned phrase from `style.md`.
- Lead with what changed this week, then what's next, then anything needed from the client.
- End with a one-line list: "Facts used: dates X, invoice Y". That makes checking quick.

## What you test

Write 3 yes/no checks. Every one must be answerable from the email plus the weekly input.
1. Does every delivery date appear in the weekly input? (Fail if any is invented.)
2. Does the invoice total match this week's figure, or is none quoted if there's no invoice?
3. Does it avoid banned openers? Check this with a text search, not by eye.

Add a fourth check only if you can state it clearly, such as "needed no edits beyond a name or typo".

Test cases:
- Keep your 12 old emails with their inputs reconstructed. Mark those 12 as the practice set.
- Add 4–6 new cases with traps: a missing date, no invoice this week, an invoice that changed.
- Run each prompt version 3 times on every case. That gives you counts large enough to see past the noise.
- If you use a model to grade the checks, use a different model from the one that wrote the email.

## How you decide next time

- Adopt the new version if two things hold. It passes at least 3–4 more emails than the old one over the 3 runs. And it never invents a date or invoice figure on the trap cases.
- Then run it live for 3–4 Fridays and log pass or fail and your editing minutes. Your baseline is 8/12 passing and about 15 minutes of fixing per email.
- Keep it if the trap failures stay at zero and your editing time drops. Roll back if any invented fact gets through to a client.
- Change one thing at a time. Each time you edit the prompt, add the failure that prompted the edit as a new test case.

If you want, I can write these as actual files (`clients.md`, `style.md`, the skill file, the checks list and a results log) in your working folder.
