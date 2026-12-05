**The smallest thing to do this week:** find your three past summaries and whatever your manager replied with, and paste each pair into one document with its date. That's it. Send nothing and install nothing. Without this, the note in step 3 has nothing to learn from.

## Setup sheet

**1. Job:** Every Monday, turn about 8 weekend customer-call notes into a one-page summary for your manager.
**Parked jobs:** none. Memory, skills and tests are the method, not separate jobs.

**2. Brief** (paste at the top of each Monday chat, followed by the notes)
- **Goal:** A one-page summary of the calls so my manager can see what customers said and what happens next.
- **Context:** The notes are below, with customer names replaced by Customer A, B, C and so on. Ask up to five questions before writing if something is missing.
- **Finished looks like:** One page, about 400 words or fewer. Sections: Headline (two sentences); Themes (at most three, each with a count such as "5 of 8 calls"); Notable quotes (at most two, short); Risks; Next steps (owner and date only if the notes give them, otherwise "owner: unknown").
- **Avoid:** customer names or contact details, anything not in the notes, invented numbers, and vague words like "significant" without a count.
- **Check before finishing:** all 8 calls are covered (or say which are missing); every number matches a call; no names; under one page.

**3. Memory:** One note, pasted at the top of the chat or into the tool's custom instructions, under about 60 lines, in three blocks:
- **Rules:** the brief above, shortened.
- **Manager preferences:** starts from your three recovered summaries. Each line is dated, for example "2026-12-07: manager wants Next steps first."
- **Facts:** stable items such as product or team names, each dated. Leave out anything the notes already show.

Check it by hand: every line dated, no duplicates, no customer data.

**4. Skill:** The Monday prompt is the skill. Save it in the same note, named "Monday call summary", with this trigger line: "Use when I paste weekend customer call notes and ask for the Monday summary." The finish line is: stop after the summary and the five checks.

**5. Test:**
- **Cases:** your three past runs, if you can recover the original notes, plus each real Monday after that. Keep one past run aside and do not use it while you tune the note.
- **Checks:** five yes/no questions taken from failures you have seen: all calls covered; no customer names; numbers match the notes; one page; manager's known preferences applied.
- **Grading:** you grade by hand. The skill's judge agent and scripts need files and a second model, which a chat window doesn't give you.
- **Size:** with fewer than 8 cases in total, report counts only (for example "4 of 5 checks passed"). Don't claim statistical results.

**6. Decide:**
- Change the note when your manager asks for the same change twice (my suggestion, not a rule from the skill). Keep the previous version saved so you can undo it.
- Time each Monday in minutes. You have no baseline yet, so start counting this week.

**7. Dated plan, two weeks:**
1. **Fri 4 Dec:** Check your company's rule on pasting customer call notes into a chat assistant. If it's unclear, ask your manager. If it's allowed, remove names before pasting.
2. **Sat 5 to Sun 6 Dec:** Recover the three past summaries and manager replies from your sent mail or messages into one dated document.
3. **Sun 6 Dec:** Paste the three pairs into the chat and ask: "Which rules do these show? List each with its evidence, and flag any unclear ones." Write the memory note from the answer, deciding each line yourself.
4. **Mon 7 Dec:** Run the Monday prompt on this week's notes. Time it, run the five checks, and send the summary yourself. The chat never sends anything.
5. **Thu 10 or Fri 11 Dec:** Add any change your manager made as a dated line. Record the minutes.
6. **Mon 14 and Mon 21 Dec:** Repeat step 4 and keep each output, its checks and the manager's changes in the document.
7. **Around Mon 8 Feb 2027:** After ten real Mondays, test an old and a new version of the note on five past runs, grade both by hand, and then decide.

**8. What this cannot tell you:**
- It measures only the cases you have. With about 8 calls a week, a handful of cases can't show small gains.
- Your manager's preferences can change. The note only records what they have said.
- Your own grading can drift toward what you hope to see. A colleague checking a sample would help if your team allows it.
- None of this shows you'll be better than anyone. I found no support for the 99.9 % claim.
- I did not run the skill's scripts or reviewer agent. They need files and installs you don't have.

I can also run the `semscribe-reviewer` agent on this sheet to rank its weak points. Do you want that?
