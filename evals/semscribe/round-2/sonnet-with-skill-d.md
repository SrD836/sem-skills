**Verdict:** Switch to the new prompt if you like it, since it costs nothing. Don't yet say it is better. 4 wins to 1 loss is not enough to separate the prompt from luck.

**Your numbers**
- Old prompt: 7 of 12 good (58%, range 32 to 81%).
- New prompt: 10 of 12 good (83%, range 55 to 95%).
- The gap is 3 cases, which is 25 points. The two ranges overlap heavily, and one week is worth about 8 points.

**Case by case (4 better, 1 worse, 7 unchanged)**
- Only the 5 weeks that changed carry information. The 7 unchanged weeks are ties.
- The rule for keeping a change is at least 6 to 0, 8 to 1, 10 to 2 or 12 to 3. A 4 to 1 split gives a two-sided sign test p of about 0.375 (my estimate). If the new prompt were no better, a split like this would come up often.
- Two more things could inflate the result:
  - You graded the outputs yourself and probably knew which prompt made which. Shorter updates may simply read as better to you.
  - Each week was run once. A chat can write a good update one time and a weak one the next.

**What you can say today:** "On 12 past weeks, the shorter prompt gave 10 good updates against 7 for the old one. 4 weeks improved and 1 got worse. That is promising but not confirmed."

**How to confirm it**
1. Grade blind: have someone, or a script, shuffle the old and new outputs so you can't tell which is which.
2. Run each week 2 or 3 times per prompt, so one lucky draw doesn't decide it.
3. Write down the yes/no checks you used to call an update "good", for example "under N lines", "no filler" and "blockers listed". That keeps your judgement steady between weeks.
4. Add the next 8 Mondays as new test cases and keep both versions' outputs. Only the new weeks count as a fair test.
5. Decide with the rule above, using at least 6 better and 0 worse, or 8 to 1.

**Making the agent remember your formatting rules**
- Put the rules in a file or setting the tool reads every time. In a plain chat, that means custom or project instructions. In Claude Code, it means `CLAUDE.md`. Other agents use `AGENTS.md`.
- Keep the file under one page. Write only what the agent can't work out itself, such as heading order, tone, length and what never to include. Give a reason next to any rule that isn't obvious, and date each rule.
- Better still, save the Monday update as a skill. It would hold the steps, your formatting rules, one example update you love and one you hate, and a finish line. Test it in a fresh session with no earlier chat. If you have to add context by hand, that context belongs in the file.
- When you correct an output, add the correction to the file with its date instead of fixing it by hand.
- Put your concise rule in the file too, so the prompt and the formatting rules live in one place.

**Plan**
- Sat 2026-12-05: write your 3 to 6 yes/no "good update" checks and save the formatting rules in the instructions file.
- Mon 2026-12-07: run both prompts on that week's notes. Grade blind and log the result.
- Mon 2026-12-14 to 2027-01-25: repeat each Monday, 7 more weeks in all.
- Mon 2027-01-25: apply the keep rule across all weeks. Announce the new prompt as better only if it passes.

**What this can't tell you:** It covers only your 12 weeks and your own taste. A small sample can't show small gains. It also can't show whether your readers prefer the shorter updates.
