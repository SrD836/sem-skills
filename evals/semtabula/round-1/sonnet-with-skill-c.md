The setup commands weren't approved, so I haven't created the workspace folder or the calendar file. The plan below doesn't depend on them. Each command is listed at the end if you want them run.

# Plan: monolith position paper, due Fri 29 Jan 2027

## What I think went wrong
In the last 8 weeks you wrote 2 × 3 h = 360 min, about 45 min a week. Each session produced about 1,400 words (about 8 words a minute), and you judged the draft as if it were final. Then you deleted it. The block size was not the real problem. The real problem was that your first draft had to be good enough to keep.

The fix has two parts:
- **Sessions:** short ones, every weekday, with a first draft that is allowed to be bad and is frozen.
- **Pace:** the calendar sets the pace, not inspiration.

This method is a bet. Reviews of writing-to-learn find small average effects, and the one study of forced schedules was tiny (3 groups of 9). I can promise a method, not a result.

## The routine
- **Mon–Thu, 07:30, 30 min.** Write for 25 min with no deleting, no typo fixing, and `[CHECK]` where you need a fact. Spend the last 5 min logging minutes and words, and writing the first line of tomorrow's session.
- **Fri, 07:30, 10 min.** Weekly review against the checkpoints below. Use the other 20 min only to catch up on a missed session.
- **Sundays stay untouched.**
- Anything you can't bear to lose goes to `junk.md`, never into the bin.
- If a day is bad, shorten that session to 10 min. Don't drop it.

## Dated plan

| Week | Dates | Minutes | What you do |
|---|---|---|---|
| 1 | Mon 7 – Fri 11 Dec | 120 + 10 | **Brief and mess.** Mon: fill in the brief (question, what you think now, confidence 0–100, form of the paper). Mon–Thu: one half-idea per session, 25 min each, 400–800 words each. Fri 11: freeze all four as `v0-mess`. |
| 2 | Mon 14 – Fri 18 Dec | 120 + 10 | **Surface and test.** Mon: list claims, gaps and tensions between ideas, and write "I understand this about N%". Tue–Thu: test one load-bearing claim per session (example, counterexample, reversal, so-what). Fri 18: write your position in at most 2 sentences and 45 words. |
| 3 | Mon 21 – Tue 22 Dec | 2 × 15 | Test claims. Holiday week, so the plan is deliberately smaller. |
| 4 | Mon 28 – Wed 30 Dec | 3 × 15 | Same. Anything unsourced goes in `unchecked`. |
| 5 | Mon 4 – Fri 8 Jan | 120 + 10 | **Draft v1.** Mon: restate the position and list the sections (my default: problem, position, options rejected, evidence, risks, what you're asking for). Tue–Thu: one section per session. |
| 6 | Mon 11 – Fri 15 Jan | 120 + 10 | Mon–Tue: finish v1 sections. Wed: tidy pass 1, cutting hard. Thu: tidy pass 2. Fri 15: v1 is complete. |
| 7 | Mon 18 – Fri 22 Jan | 120 + 10 | Mon: tidy pass 3. Tue: plain test. Wed: receipt (what you believed before and after, what surprised you, what's still unchecked). Thu: cold read. Fri: fix. |
| 8 | Mon 25 – Thu 28 Jan | 120 | Mon: reviewer cold read, plus one human colleague if you can. Tue–Wed: fix what they couldn't follow. Thu 28: final read. **Fri 29: submit only. No writing.** |

That comes to about 845 min, or 14 h, spread over 8 weeks. Last period it was 6 h.

Two checks on length:
- **Word targets.** My default of 400–800 words in 25 min is 16–32 words a minute, against your earlier 8 a minute with deleting. If you get 250, that's fine. Under 150 words counts as a note, so keep going.
- **Paper length.** I don't know how long the paper needs to be. Find that out this week, because it sets the section sizes in week 5.

## How you'll know it's working
Judge the process by numbers, not by whether the draft feels good. The checks below are my defaults.

| Check | Date | Working | Not working |
|---|---|---|---|
| Sessions done | Every Friday | At least 3 of 4 | Fewer than 3 for two weeks in a row, so shorten sessions to 15 min |
| Words per mess session | Weeks 1–2 | At least 250 | Under 150, so you're editing while writing |
| `v0-mess` frozen and untouched | Fri 11 Dec | Four ideas, about 1,000 words or more | You deleted or polished it |
| Position in at most 45 words | **Fri 18 Dec** | You can write it, even if you doubt it | You can't, see the rule below |
| Claims tested | Fri 18 Dec, then Fri 8 Jan | Every load-bearing claim has a real test and the open list is shrinking | Claims marked done with no test |
| Understanding estimate | Mon 14 Dec vs Wed 20 Jan | You can name what moved | Same number and same view, with nothing surprising |
| Sections drafted | Fri 8 Jan and Fri 15 Jan | 3 by the 8th, all by the 15th | Fewer than 3 by the 8th |
| Stranger's read | Mon 25 Jan | They can state your position without you | They can't |

**The rule for Fri 18 Dec:** if you can't state your position in 45 words, the problem is your thinking, not your writing. Go back to testing claims. Don't polish. If you can't say it plainly by Fri 8 Jan, tell whoever is waiting for the paper that it's at risk. That gives them 3 weeks of warning, not 1 day.

## Do these before Monday
1. Put the Mon–Thu 07:30 slots on your calendar. Delete the ones you know you'll miss, such as Dec 24 and Dec 31 if those are days off.
2. Write the four half-ideas as four lines on a single page. Each is tomorrow's mess topic.
3. Tell one colleague the 25 Jan read date.

## Setup commands (not run)
```
python <skill>/scripts/workspace.py init thinking/monolith-split --question "Should we split the monolith, and if so how and in what order?" --author human --minutes 25
python <skill>/scripts/cadence.py ics thinking/monolith-split/slots.ics --start 2026-12-07 --time 07:30 --days mon,tue,wed,thu --weeks 8
```
Say the word and I'll run them. Then on Monday you write the brief yourself. I won't fill it in for you.
