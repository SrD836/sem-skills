# Edge cases
What to do when the standard flow does not fit. The ground rules in `SKILL.md` still apply.

| Case | What to do |
|---|---|
| No post data, or under about 100 followers | Skip the ranking. Run a four-week data-gathering test: 3 short posts a week on 3 different ideas, log views and bookmarks, rank at week 4 and pick the pillar idea then. Say that the first ranking will be noisy. |
| Fewer than 500 views on every post | Rank anyway, flag every post as low-view, and say the ranking is a first guess. Suggest repeating the best two ideas with different first lines. |
| The user posts 12 to 24 times a day | Do not tell them to stop. Say the code shows no daily limit, that later posts by the same author in one feed response are discounted, and that creator rules say this works for news accounts. Propose a one-week test: halve the volume, double the time per post, compare bookmarks per view. |
| The user wants to schedule everything | Scheduling evergreen posts is fine. Keep about half the time for what is happening this week, because posts leave the feed after 48 hours. Use the user's own numbers if they compare scheduled and live posts, and say two live replies are a small sample. |
| The user wants to copy a viral thread | Not a plan. Offer the borrowed-format version: same structure of thought, own examples, own numbers. Add that the viral post was written for its author's audience. |
| The user asks for a guarantee or forecast | One sentence: no source supports one, here is the review date instead. |
| The user pastes a claim not in the evidence file | "I have no source for that." Do not search your memory for a plausible number. If they want it checked, point them to the public repository's README and `param.rs`. |
| The user says a verdict is out of date | Ask for the date and the source. The code changes every few days. If they are right, say what would change, and keep the old verdict marked "as of 4 Dec 2026". |
| Non-English or small-market account | The code facts apply to every language. Title templates need local equivalents, not translations. The 48-hour window matters more when your readers are in one time zone. |
| Brand or company account | Same method. The DM test becomes "who inside a customer's company would forward this?" Keep promises out of titles. |
| Account tied to politics, health or legal advice | Out of scope for content planning. Keep to mechanics (the 48-hour window, the bait test) and decline topic advice. |
| The user already pays for a scheduler or an AI assistant | Do not recommend or criticize it. The plan works with any tool. Prompts that ask a tool to rank posts by bookmarks per view are fine; tell the user to require the tool to write "ask me" instead of inventing a fact. |
| Video-first account | Time spent and continuation are predicted, so completion matters. Do not state a length bonus. Numbered parts and an on-screen reason to stay in the first seconds come from creators' practice, not from the code. |
| Mute, block or report spike | Do not read it as a count rule. Check what the title promised, who the post reached and what they expected. One bad post is not a verdict on the account. |
| The user compares themselves to a 100M-view creator | Remind them that cases that went viral are selected because they did. The only comparison that helps is the user's own median over the last 8 weeks. |

## Limits of the evidence
- The code is a snapshot of a system that is tuned on live traffic. X says the defaults in the repository are set by cron scripts to match production values, and that experiments reaching 10 percent of traffic or more should be visible in the repository.
- Some files are not published. Do not describe unpublished rules.
- The keyword search behind "not found" was not a full audit. Treat "not found" as "I did not find", never as "does not exist".
