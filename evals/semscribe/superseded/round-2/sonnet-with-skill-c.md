# Setup sheet: Monday customer-call summary

I read the semscribe skill and followed its chat-only path. You have no past runs, so I did phases 1 to 3 now. The test comes later, after you have real runs to test on.

## This week (the smallest thing)

Do the summary on Monday 7 Dec as you normally would. Then spend 10 minutes on three things:

1. **Make one document** in whatever your work laptop allows (Word, Notes, a Google Doc). Call it "Monday summary log". Without it, nothing below works.
2. **Paste in the final version** you send your manager, with the date.
3. **Record what your manager changes.** When they reply or edit, paste in what they changed, with one line on why if you know. If they say nothing, write "no changes". That is useful too.

I'm assuming you don't know what your manager changed in the first 3 weeks. If you do remember one thing, such as "wants fewer details" or "always asks for the number of complaints", write it in as a first rule. Date it and mark it "from memory, unsure".

Before you paste customer details into the chat assistant, check your company's rule on it. Remove customer names where you can.

## 1. Job and parked jobs

**Job:** Turn weekend call notes (about 8 calls) into a one-page summary for your manager.
**Parked, not for now:** any other task you repeat. Don't start them yet.

## 2. The brief (paste at the top of the chat each Monday)

> **Goal:** Turn my notes from about 8 customer calls into a one-page summary for my manager. They read it Monday morning to decide what to act on.
> **Context:** Notes follow below. Use the "Rules" and the last two summaries I paste before the notes.
> **Finished looks like:** One page, [your format: headings or bullets, you choose]. Order: [what your manager asks about first, e.g. risks, then themes, then per-call lines].
> **Avoid:** [add each manager correction here, with its date]. Don't invent numbers, quotes or names that aren't in my notes. Mark gaps as "not in notes".
> **Check yourself:** Count the calls in my notes and confirm each is covered. List anything you were unsure about at the end.
> **Before starting:** Ask me up to five questions.

Once it works, ask once: "What would you do differently, and what am I missing?"

## 3. Memory: one note, not folders

You can't use folders, so keep one document with three short sections. It can be the same "Monday summary log" document.

1. **Rules (about 10 lines).** First lines: "Rules for my Monday summary. Last updated [date]." / "Manager prefers [X] (from memory, 7 Dec, unconfirmed)." / "Never invent figures; ask me." Include the reason next to any rule that isn't obvious.
2. **Who I am (5 lines).** Role, your manager's name or role, what they decide from this page.
3. **Log.** Date, final version, manager's changes.

**Leave out:** company background the assistant can't use, and customer personal data. Check the "custom instructions" setting in your chat assistant. If you can edit it, put the Rules section there. If not, paste it each Monday.

## 4. The skill: a written recipe

After the next Monday, once the result is right, ask the assistant: "Write what we just did as a recipe: when to use it, the steps with reasons, checks before finishing, and a dated list of my manager's corrections." Save it in the document.

- **Name it with words you'd say:** "weekend call notes into manager summary".
- **First dated mistake:** the first manager change you record.
- **Test it** in a new chat with only the recipe and notes pasted in. If you have to explain more in the chat, that explanation belongs in the recipe.
- **Examples teach more than adjectives.** Keep one summary your manager liked and one they didn't, with a line each.

## 5. Test plan (later, and small)

| Item | Plan |
|---|---|
| Cases | The next 10 real Mondays, from 7 Dec |
| Held out | Last 2 or 3, untouched until the end (each is worth 33 to 50 points, so treat it as a rough check only) |
| Checks (yes/no) | Start with provisional ones: "All calls covered?", "Any figure not in the notes?", "Fits one page?", "Manager made no major edits?" Replace them with your manager's real corrections |
| Judge | You, by hand. A second model as judge only matters once you have 10+ runs |

**Keep/discard rule:** keep a change to your recipe only if, case by case, it improved at least 6 to 0, 8 to 1, 10 to 2 or 12 to 3 (my estimate of what this needs, per the skill's sign test). 7 to 1 doesn't pass. With a weekly job you will rarely reach this, so the realistic use is spotting repeated failures, not proving gains. Below 8 cases, report counts only.

**Weekly cadence caveat:** 10 runs takes until about 8 Feb 2027.

## 6. Figures

None are computed, since no runs exist yet. Ten runs gives ranges as wide as 14 of 20 being 48 to 86 %.

## 7. Dated plan

| Date | Step |
|---|---|
| Fri 4 Dec | Create the document with the Rules lines above. Write anything you remember your manager changing, marked "unsure" |
| Mon 7 Dec | Do the summary using the brief. Save the final version |
| Tue 8 Dec | Record your manager's changes, or "none" |
| Mon 14 Dec | Paste the Rules, the last summary and your notes. Compare against last week. Add the new corrections to Avoid, dated |
| Mon 21 Dec | Ask for the recipe (section 4). Test it in a fresh chat |
| Mon 28 Dec | Weekly pass: ask the assistant to list old, contradictory or duplicated lines. Approve changes yourself |
| Mon 8 Feb 2027 | About 10 runs exist. Mark each pass/fail on your checks and apply the rule above |

Nothing here sends or pays. Never let the assistant send the summary to your manager. You send it.

## 8. What this can't tell you

It only measures the Mondays you record. A chat assistant grading its own work is a source of error, so you grade. A few cases can't show small gains. None of this is evidence you will outperform anyone. The guide's "99.9 %" claim isn't backed by anything here.

I can run `semscribe-reviewer` on this sheet, using a different model than I am. Do you want that?
