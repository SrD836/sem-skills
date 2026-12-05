There's no folder or file here, so I followed the skill's phases 0 to 5 and used its edge cases for "only a chat window" and "no past runs". I skipped the scripts because they need files. I didn't ask intake questions, since your message already covers the job, how often, the tool, the problem and the number of runs.

# Setup sheet: Monday customer-call summary

## 1. The job
Turn the weekend's roughly 8 customer-call notes into a one-page summary for your manager every Monday.

Parked, not started: any other repeated task. Pick one after week 4.

On the "99.9%" claim: nothing here can show that, so ignore it. This setup does one thing. It stops you from starting from zero each Monday and tells you whether a change helped.

## 2. The brief
Save this in a document and paste it at the top of the chat each Monday.

- **Goal:** One-page summary of the weekend's customer calls for my manager. They read it to decide what needs attention this week. *(Confirm this with your manager. It's my guess.)*
- **Context:** The notes follow this message. Last week's final summary is pasted below as the model. Read the memory note first.
- **Finished looks like:** One page, in the layout of last week's summary. Fill in the exact sections and length from the first version your manager accepts.
- **Avoid:** Anything my manager changed before, listed in the memory note with dates. Never invent a number, a quote or a customer name that isn't in my notes.
- **Check yourself:** Before finishing, list each call, say whether it appears in the summary, and flag anything you inferred rather than read.
- **Also:** Ask me up to five questions before starting. After the draft, tell me what you'd do differently and what I might be missing.

## 3. The memory
Because you can't use folders, keep one document with three headed sections, each under a page. Open it in your company's notes or word-processing app. Paste it at the top of the chat, or into custom instructions if the tool has them.

**A. Rules**
- Output is one page. Start from the template, not from scratch.
- Use only what is in my notes. Mark any gap as "not in notes".
- Ask before sending anything. Every output is a draft.
- *Leave out:* anything the chat can work out from the notes, and any general description of my job.

**B. My manager's changes** (the part you're missing now)
- 2026-12-07: (what they changed, and why if you know)
- One line per change, always dated. This is the most valuable section, and it fills from week 1.

**C. Facts the assistant may state**
- Product names, team names and terms I use, each dated.
- *Leave out:* customer names, personal details and passwords. Check your company's policy on putting call notes into a chat tool. If notes are sensitive, replace names with "Customer A, B, C".

Every fact gets a date. When two lines disagree, the assistant asks you which one is right. Once a week, ask it to list lines that look old, contradictory or duplicated, and have it ask before changing any.

## 4. The skill (a written routine, with no software)
This is a "skill" in the sense of a saved set of steps. Write it after your second Monday with this method, using the version your manager accepted.
- **Name and trigger words:** the phrases you say, e.g. "Monday call summary", "turn my call notes into the weekly page".
- **Steps and reasons:** for example, "Group by customer issue, not by call, because my manager scans for themes" (check that this is true for you).
- **Checks before finishing:** every call is accounted for, no invented figures, one page.
- **Corrections log:** first entry is the first thing your manager changes, with its date.
- **Finish line:** a one-page draft plus a list of anything the assistant couldn't verify.

If you have to add context in the chat each time, that context belongs in the document.

## 5. The test plan
- With 3 weekly runs, I can't run a real test. The first honest test comes after 10 saved runs, about 10 weeks from now.
- Until then, the check is by hand. Take your three best saved summaries and check each against the yes/no questions below.
- With fewer than 8 cases, report counts only ("2 of 3 passed"), with no keep/discard rule. The sign-test thresholds (6 to 0, 8 to 1 and so on) apply from about 10 cases.
- Held out: when you reach 10 or more runs, hold back the 3 hardest and don't tune on them.
- **Yes/no checks** (adjust once you see real corrections):
  1. Does every call appear, or get marked as missing?
  2. Is it one page?
  3. Is every figure or quote traceable to my notes?
  4. Does it use my manager's layout?
  5. Does it avoid the changes my manager has already made?
- **Judge:** you, for now. Later you can paste outputs into a different assistant or model and ask it to grade yes/no. Check it against your own grading on 10 outputs before trusting it.
- **Figures:** none computed, and I've made up none.

## 6. The next two weeks

| When | Step |
|---|---|
| Today to Sun 6 Dec | Search your sent mail and chat history for the 3 earlier summaries and your manager's replies. Save whatever you find in the document. If you find nothing, say so in section B. Also check your company's rules on pasting call notes. |
| Mon 7 Dec | Do the summary as usual, using the brief above. Before sending, save your notes and the draft. After your manager responds, save the final version and what they changed, with the date. That is the smallest useful step. |
| Tue 8 Dec | Spend 10 minutes turning your manager's changes into dated lines in section B. |
| Mon 14 Dec | Start with the brief and sections A to C pasted in. Compare the first draft with last week's final. Log new changes. |
| Mon 21 Dec | Write the skill (section 4) from the two accepted versions. Run the brief in a fresh chat, with nothing but the pasted note. |
| Mon 28 Dec | Do the weekly clean-up of the memory document. Count how many manager changes repeated from earlier weeks. |
| Mon 4 Jan | Check how many changes repeat. If the same ones keep coming back, the rule isn't in the memory yet. |

Anything that sends or spends stays a draft. You send the summary yourself, and the assistant never does.

## 7. What this cannot tell you
- It only measures what the saved cases cover, and three runs cover very little.
- A judge model is itself a source of error, so check it against your own grading.
- A handful of cases can't show small gains.
- None of this is evidence that you'll outperform anyone.

---

I can run the `semscribe-reviewer` agent on this sheet. It's read-only and returns a ranked list of problems, ideally on a different model from the one that wrote it. Want me to?
