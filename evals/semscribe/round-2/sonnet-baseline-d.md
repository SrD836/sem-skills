**Should you switch?** Yes, but don't claim it's proven better.

Only the 5 weeks that changed tell you anything: 4 improved and 1 got worse. If the two prompts were truly equal, a split of 4 vs 1 or more extreme would happen about 37% of the time (exact sign test, p ≈ 0.375). So the result leans toward the new prompt, but it could easily be luck. The 10/12 vs 7/12 headline looks bigger than the evidence is.

Switching is still reasonable. It's cheap, you can undo it, and the direction is positive. Describe it as "looked better in a small test of 12 weeks (4 improved, 1 got worse)", not "is better".

To make the claim firmer:
- **Look at the one week that got worse.** If "concise" cut something you need, like a risk, a date, or a name, add a line to the prompt to keep it.
- **Judge blind.** You knew which prompt produced which output, which can nudge your ratings. Have someone shuffle the outputs, or shuffle them yourself, and rate them without labels.
- **Add more weeks, or keep going.** Use the new prompt for the next several Mondays and note whether you had to fix the output. About 20–30 paired cases would show a difference like this much more reliably.
- **Define "good" in writing**, for example "under 150 words, has all three sections, nothing I had to rewrite". That makes your ratings more consistent.

**Making it remember your formatting rules:** the chat doesn't carry rules over between sessions by default, so you have to put them somewhere it reads every time. Which place depends on the tool:
- **Claude.ai or ChatGPT:** create a Project (or a custom GPT) with your formatting rules and the "be more concise" instruction in its instructions field, then start each weekly update inside it. You can also use the account-level custom instructions or memory setting, but a project is better here because the rules apply only to this task.
- **Claude Code or another coding agent:** put the rules in a `CLAUDE.md` file in your working folder (or `AGENTS.md`, depending on the tool). The agent loads it at the start of every session.
- **Any tool:** keep a saved template with the rules and a slot for your notes, and paste it each Monday. Include one example of a good past update, because examples work better than descriptions of the format.

Write the rules as short, concrete lines such as "Three sections: Done, In progress, Blockers. Max 5 bullets each. No intro sentence." Vague rules like "keep it professional" tend to get ignored.
