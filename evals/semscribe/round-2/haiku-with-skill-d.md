**Short answer: don't say the new prompt is better yet. The evidence so far is "maybe."**

**What your numbers show**

- Old prompt: 7 of 12 good (range about 32 to 81 %).
- New prompt: 10 of 12 good (range about 55 to 95 %).
- These ranges overlap widely, so the totals alone don't separate the two prompts.
- The case-by-case count is the better test. Four weeks improved, one got worse, seven didn't change. The sign test for 4 improved vs 1 worse gives p ≈ 0.38. Your decision rule needs about 6 to 0 or 8 to 1 to count as real, so this is "no evidence yet."
- You graded the results yourself, probably knowing which prompt produced each one. That bias can favor the change you wanted. If you didn't hide the labels, re-grade blind.

**What to do**

1. Keep the new prompt as a trial, and tell the team you're trying a shorter format. Don't call it better.
2. Re-grade the 12 pairs blind. Have someone else shuffle the outputs and label them A/B, or ask a different model to pick the better one for each week. Write a yes/no check from each failure you've seen, such as "does it include the blockers from my notes?" or "is it under 200 words?"
3. Look at the one week that got worse. Was it a long week with a lot in the notes? "Be more concise" may cut details you needed.
4. Run the new prompt for the next 4 to 6 weeks, grading each output blind before you check which prompt made it. Then count the cases that improved and worsened against the rule above.

**How to make the agent remember your formatting rules**

Put the rules in one short file that the tool reads every time, rather than repeating them in each chat.

- If your tool has custom instructions or a project note (a chat window with no file support), paste the rules there. Keep it under a page.
- If you use a coding-style agent that reads files, put them in `AGENTS.md` (or `CLAUDE.md` for Claude Code).
- Include the rules, for example: section headings, bullet length, word limit, and how to show blockers or dates.
- Add one or two past updates you liked as examples. Examples teach format better than adjectives.
- Add a short reason next to any rule that isn't obvious, and date each rule.
- Once a week, delete rules that are out of date or repeated.

I haven't run the scripts because you didn't attach per-case results. If you export one row per week and version (`week,version,pass`), I can run the comparison with `score.py`.
