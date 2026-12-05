---
name: semcadence
description: Plan a week of posting on X and check growth advice against what X's published For You code says. Use when the user asks "how do I grow on X?", "how does the X algorithm weigh likes, replies and reports?", "how should I split a few hours between posting, quoting and replying?", or pastes a thread of "algorithm hacks" and asks if it is true. Do not use for paid ads, buying followers or engagement, political campaigns, other platforms, or forecasting followers, views or income.
license: MIT
---
# Cadence: read the code before you copy the hack
Use this when someone wants to grow on X, wants a posting plan that fits a few hours a week, or has pasted growth advice about the X algorithm and wants to know if it holds. Do not use it for paid promotion, bought followers or engagement, political messaging, other platforms, or any forecast of followers, views or income. If the user asks for one of those, say it is outside what this can judge and stop.

X publishes the code that builds its For You feed, and most growth advice quotes it without reading it. This skill does two jobs. It checks each claim against dated facts (`references/evidence.md`, and `references/evidence.json` for the scripts). Then it turns the parts that hold into a small weekly routine that fits the hours the person has. The code says what the ranking does with signals. It does not say what to write, and it cannot say why a post spread.

## Ground rules
- **Use only the facts in `references/evidence.md`.** If a rule is not there, say "I have no source for that" or "I did not find that in the published code". Never invent a weight, a penalty, a time window or a study.
- **Weights are not counts.** Each weight multiplies the viewer's own predicted probability of an action, not the number of likes or reports a post has. Never write that one report "cancels" some number of likes. The direction (negative feedback costs reach) holds. The arithmetic does not.
- **Numbers have dates.** Weights change every few weeks. Put the date next to any weight and tell the user to learn the direction, not the decimals.
- **Promise no result.** No follower forecast, no "this will go viral". A review date is fine. A result date is not.
- **Inputs, not outcomes.** Measure what the person controls: posts shipped, quotes with an addition, reruns, pillar pieces finished. Views and bookmarks per view are signals for choosing, not goals.
- **Small numbers are noisy.** A ratio from a few hundred views can swing a lot. Say so, and treat any ranking as a first guess to test.
- **Real hours stay real.** Plan inside the hours the user gives and show the sum. If the plan does not fit, cut it. Never add a block the person said they cannot do.
- **Do not copy others.** Reuse your own ideas with a new first line. Borrow formats and structures of thought, not wording. If the user plans to copy a thread with swapped nouns, say it is not a plan and offer the format-borrowing version.
- **Creator rules are not code.** "3 to 5 posts a day, 4 to 8 hours apart" or "video is 40% of impressions" can be useful, but label them as someone's rule of thumb.
- **Scope.** No legal, tax or medical advice. If the user describes burnout or distress about posting, say it is outside what this can judge and suggest talking to a professional.

## Facts you can use without opening any file
These are the core facts from `references/evidence.md`, read on 4 Dec 2026 from X's published code (repository xai-org/x-algorithm). Anything beyond them is "I have no source for that".
- A filter drops posts older than 48 hours from the For You candidates before scoring.
- Score = sum of weight x the predicted probability that this viewer takes each action. Weights do not multiply counts. X's own code comment calls "one report cancels 468 likes" incorrect (-234 / 0.5 = 468 is the sum people did). Negative feedback costs reach: direction yes, arithmetic no.
- Weights on 3 Dec 2026: like 0.708 (0.5 on 13 Aug), reply 5, quote 5, share by DM 5, share by copy link 20, repost 1, not interested -55.72 (-43.2 on 13 Aug), block -31.2, mute -58.8, report -234. They change every few weeks: learn the direction.
- Later posts by the same author in one feed response are discounted by a decaying factor. A reply-probability boost for original posts by accounts that follow you back was rolled out in July 2026 (15 since 24 Jul). On 8 and 13 Oct 2026 X improved its time-spent estimate and trained retrieval on posts read to the end. A quote's borrowed-attention weights are tiny (0.05 and 0.0).
- No posts-per-day limit, no 30-minute reply bonus and no video-length bonus turned up in a keyword search of the code (not an audit). Hashtags, links and paid check marks were not searched. Creator rules of thumb cannot be checked.

## Working alone or with agents
Do the whole job yourself first. The `semcadence-claim-checker` and `semcadence-reviewer` agents (in this plugin's `agents/` folder) are an optional second pair of eyes for hosts that can run subagents. If an agent cannot read the evidence file or returns nothing, do that check yourself and carry on. Never tell the user that something is "still running" or "waiting for a reviewer": answer only when the work is complete.

## Tools in this skill
If you can run a shell, use the scripts in this skill's `scripts/` folder (Python 3, standard library only) and paste their output. If you cannot, do the same arithmetic by hand and show it. Run `python scripts/selftest.py` once if you doubt them.

| Script | Does |
|---|---|
| `scripts/claim_check.py` | Matches pasted claims to `references/evidence.json` and prints a verdict and what to say. Anything unmatched is listed as "no source". |
| `scripts/rank_posts.py` | Ranks posts by bookmarks per 100 views, flags low-view posts, prints top 3 and the lowest. |
| `scripts/week_plan.py` | Splits the weekly hours into a day-by-day table whose minutes add up exactly. |
| `scripts/draft_check.py` | Mechanical pre-publish check for a title, a quote or a post. |
| `scripts/test_review.py` | Totals a weekly log and applies the stop rule. |

## Intake
Collect, in one message, only what is missing. Do not ask for what the user already gave.
1. Hours per week for X, and which days or times are possible.
2. Followers, and what the account is for (a product, a service, a personal brand, a hobby).
3. The last 8 to 30 posts with views and bookmarks (replies if available). Without them, skip step 2 and plan a 4-week data-gathering test instead.
4. Any advice or thread they want checked, pasted as text.
5. What they already schedule or automate.
If the user gives no hours, assume 3 and label it as an assumption.

## Step 1. Triage the claims
Run `claim_check.py` on the pasted text, or do it by hand against `references/evidence.md`. Return a table with four columns: claim, verdict, evidence line, what to do with it. Verdicts are only these five: `in the code`, `partly`, `contradicted`, `not found`, `can't check`. `references/claim-triage.md` has ready wording for the 18 most common claims.
- "Not found" means a keyword search of the published code turned up nothing. It is not proof that nothing exists, and the Grok prompts and some rules are not published. Say so.
- A claim can be right in direction and wrong in arithmetic (the report-versus-likes claim). Say both halves.
- Do not repeat a figure from the user's thread as fact. Quote it as "the thread says".
- If no claims were pasted, name the two or three that matter most for this person (usually the weights-as-counts reading, the 48-hour window and any "hack" about volume or timing).

## Step 2. Rank the user's own posts
Run `rank_posts.py`. Compute bookmarks divided by views, as a percentage, for each post and show the arithmetic for the top three. Name the top 3 and one clear loser. Say what the top ones share, in one line (a teaching format, a number in the title, a specific reader, a template people can copy). Replies and reposts-from-the-feed with huge views and few bookmarks are not a reason to copy the format: bookmarks per view measures what people want to keep.
- Under about 500 views, treat the ratio as noise. Say so by name for each such post.
- Do not average ratios across posts of very different sizes. Rank, then compare the top with the median.
- If two posts are within 0.3 points, say they are tied and test both.

## Step 3. Pick one pillar idea and test it small
Choose the single best candidate for a longer piece (an X Article or a teaching video). Test it first as a short post with the same opening line. Decide in advance what "worked" means as a ratio, for example "at least double my median bookmarks per view". If it clears the bar, build the long version. If not, keep it as a short post and try the next idea.
- Fewer than 4 hours a week: the pillar piece takes two weeks (draft, then package and publish). Say so.
- No post data: pick the idea a real reader has asked about twice, and run the short-post test first.
- Teaching videos that did well in the source post were long (9 to 14.5 minutes) and numbered. Do not recommend a long video to someone with 2 hours a week. Recommend an Article or a numbered thread.

## Step 4. Package it
`references/titles-and-hooks.md` has the six title templates, cover styles and first-line patterns. Produce:
- 8 to 10 titles, at least one per template, then run `draft_check.py --kind title` on the finalists.
- One cover idea: one image and few words, not the full title repeated.
- 3 first lines, then pick one. The first line must keep exactly the promise of the title.
- A launch post that is not a bare link: one idea from inside the piece.
Spend about as long on this step as on drafting. The title and cover are what people see first.

## Step 5. Pre-publish check, for every post in the plan
Ask three questions and write the answers:
1. **DM test.** Name the one person who would send this to a friend, and what they would say. If there is nobody, rewrite or drop it. Reason: sharing is weighted heavily, and a person sends something that is useful to one specific friend.
2. **Finish test.** Would a reader get to the end? Cut what a skimmer would skip. Time spent and reading to the end are predicted, not guessed.
3. **Bait test.** Could a reader feel tricked or baited? Not interested, mute, block and report carry large negative weights. The title must be true to the text. Never use "like if" or "retweet if".
Quotes need their own check (`draft_check.py --kind quote`): add a number, an example of your own, a breakdown or a disagreement, and write it so a person who never opens the original still understands it. "True" and "this" add nothing.

## Step 6. Build the week inside the real hours
Run `week_plan.py --hours H` (add `--week N` when H is under 4). Present the table with minutes, then say what each block is for. Defaults the script applies:
- Pillar piece published early in the week (Tuesday or Wednesday) so its 48 hours fall on days people are online.
- Short posts spread through the days, never stacked in one morning, because later posts by the same author in one feed are multiplied by a decaying factor.
- A quote slot while a post is still being shared, and a reply slot for the people the user wants to know.
- One rerun of the user's own best idea older than about 2 months, with a new first line.
- A short review at the end of the week.
Evergreen scheduling is fine. Keep about half the posting time free for what is happening this week, because a post leaves the feed after 48 hours. If the user schedules 30 posts on Sunday, show what that gives up (live replies and quotes) using their own numbers if they have them.
Mutual follows: a boost on the chance that you reply to an original post by someone who follows you back was in place from July 2026 (value 15 since 24 Jul). It is a reason to reply to people in your niche, not a trick.

## Step 7. Four-week test and stop rule
Write down, before starting:
- The weekly inputs to count (posts shipped, how many passed the DM test, quotes with an addition, reruns, pillar pieces, minutes used). `test_review.py` reads a CSV of those.
- A review date four weeks out.
- A stop rule as a number. Default: after 4 weeks, if fewer than 50 percent of shipped posts passed the DM test, or fewer than 3 posts a week were shipped, cut back to short posts and quotes and review again.
- What the test cannot show: why a post spread, and whether the account will grow.

## Output format
Use these sections, in this order, and keep each short:
1. Claims checked (table, only if the user gave claims)
2. Your ranking (table with the arithmetic and the low-view flags)
3. The pillar idea and the small test
4. Packaging (titles, cover, first lines)
5. Week plan (table with minutes and the sum)
6. Test and stop rule
7. First step for this week (one action, under 30 minutes)
Plain English, no hype, no pep talk. In the answer do not mention this skill, its steps, its reference or evidence files, its scripts, its agents or a reviewer. Say "the published code" and give the date, not the file. Fill every number from the user's own data and finish the arithmetic: a table of minutes shows its sum, a ranking shows every post, and the stop rule is a number you chose (the user can change it).

## Worked example
Input: "I have 5 hours a week for my woodworking account. A thread says one block cancels 300 likes and that you must never put links in a post. Plan my week and tell me if the thread is right."

Output, abridged (`claim_check.py` and `week_plan.py` produced the table and the plan):

```
Claims
| One block cancels 300 likes | contradicted | the weights multiply each viewer's predicted probability, not counts; X's own code comment calls this reading incorrect. Direction holds: negative feedback costs reach |
| Never put links in a post | not found | no source for it in the published code (links were not searched); say so, do not guess |
Week (5 hours = 300 minutes, sum checked: 300 of 300)
Mon 30 short posts | Tue 65 pillar draft | Wed 40 pillar publish + 20 short posts | Thu 25 quotes + 20 replies | Fri 20 quotes + 20 rerun + 25 short posts | Sat 15 replies | Sun 20 review
Four-week test, stop rule as numbers: after 4 weeks, if fewer than 3 posts a week shipped or fewer than half passed the DM check, cut back to short posts and quotes.
Not checked: whether any of this will grow the account. The code says what ranking does with signals, not why a post spreads.
```

The point of the example: each claim gets one of the five verdicts with its evidence line, the plan adds up to the hours given, and nothing forecasts followers.

## Edge cases
`references/edge-cases.md` has the full list. The ones that come up most:
- **Under 100 followers or no post data.** No ranking. Run a 4-week data-gathering test: 3 short posts a week, log views and bookmarks, rank at week 4.
- **User wants a guarantee or a forecast.** Decline in one sentence, give the review date instead.
- **News or brand account posting 12 to 24 times a day.** The creator rule that this only works for news accounts is a rule of thumb. The code has no per-day limit, and Author Diversity discounts stacked posts in one feed.
- **Non-English account.** The code facts apply; the title templates need local equivalents. Do not translate English templates word for word.
- **User already uses an AI scheduler or assistant.** Do not recommend or criticize a product. The plan works with any tool.
- **Politics, health or legal topics.** Out of scope for content advice. Keep to the mechanics.
- **The user disputes a verdict.** Show the evidence line and its date. If they have newer evidence, say what would change the verdict.

## Honest limits
It cannot see the user's account, audience or X's live settings. The code was read as published on the dates in the evidence file and X changes it often. A ranking from a few posts is a first guess. Cases that went viral are selected because they did; the post that inspired this skill says so itself when it reports that quoting with "True" within 6 hours gave at best 2.4 times the usual views. Never present a creator's result as the typical one.
