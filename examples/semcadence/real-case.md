# A real run of semcadence

The request below was sent to Claude Sonnet with the `semcadence` plugin loaded (round 4 of the evals, graded in evals/semcadence/round-4/grades.md by the blind grader). The answer is unedited. It is one run, not a promise of what every run will say.

## Request

I run a small bakery account on X with 900 followers and I can give it 4 hours a week. My last 8 posts, as views / bookmarks: sourdough starter day 3 photo 1,200 / 9; why my croissants flatten (thread) 3,400 / 61; closed Monday 400 / 0; price list update 700 / 3; 3-ingredient focaccia recipe 2,100 / 74; behind the oven 900 / 5; thanks for 900 followers 1,500 / 2; flour prices rising 600 / 7. A thread I read claims "X cuts reach by 90 percent for any account posting more than 3 times a day" and "a reply is worth exactly 5 likes". Check those claims and plan my week.

## Answer

## 1. Claims checked

| Claim | Verdict | Evidence | What to do |
|---|---|---|---|
| "X cuts reach by 90% for accounts posting more than 3 times a day" | not found | The published code (read 4 Dec 2026) has no posts-per-day limit. My search was by keyword, not a full audit, and some rules aren't published. The nearest real mechanism is a decaying discount on later posts by the same author within one feed response. | Treat "90%" as the thread's number. Spread posts across the day instead of stacking them. |
| "A reply is worth exactly 5 likes" | contradicted | Each weight multiplies a viewer's predicted chance of an action, not a count of likes or replies. On 3 Dec 2026 reply is 5 and like is 0.708, a ratio of about 7, not 5. Like was 0.5 on 13 Aug. | The direction holds: replies are weighted far above likes. The "exactly" doesn't, because weights change every few weeks. |

Related point: a post leaves the For You candidates after 48 hours, so each post gets a short window.

## 2. Your ranking (bookmarks ÷ views)

| Rank | Post | Arithmetic | Ratio |
|---|---|---|---|
| 1 | 3-ingredient focaccia recipe | 74 / 2,100 | 3.52% |
| 2 | Why my croissants flatten (thread) | 61 / 3,400 | 1.79% |
| 3 | Flour prices rising | 7 / 600 | 1.17% |
| 4 | Sourdough starter day 3 | 9 / 1,200 | 0.75% |
| 5 | Behind the oven | 5 / 900 | 0.56% |
| 6 | Price list update | 3 / 700 | 0.43% |
| 7 | Thanks for 900 followers | 2 / 1,500 | 0.13% |
| 8 | Closed Monday | 0 / 400 | 0% (under 500 views, so noise) |

- The median is 0.66%, the average of 0.56% and 0.75%.
- **What the top two share:** both teach something a reader wants to keep (a recipe, a fix for a specific problem).
- **Treat #3 with caution.** Flour prices has only 600 views, so 7 bookmarks could easily be luck.
- **The clear loser is "thanks for 900 followers".** It had 1,500 views and 2 bookmarks. That's expected for a thank-you post, so keep it for the relationship and don't expect it to perform.
- **Don't judge "closed Monday" or "price list" by bookmarks.** They are notices, not content.
- This is a first guess from 8 posts.

## 3. Pillar idea and small test

**Pillar:** the croissant fix. It has the most views of any post (3,400) and the second-best ratio, and it answers a problem readers clearly have.

- **Test:** post a short version first, with the same opening line as the planned long piece.
- **Bar for "worked":** at least 1.31% bookmarks per view (double your median of 0.66%), with at least 500 views.
- **If it clears the bar:** build the long version as a numbered X Article or thread, in this order: butter temperature, proofing, shaping, oven.
- **If it doesn't:** keep it as a short post and try the starter-troubleshooting idea next.
- **Rerun:** if the focaccia post is more than about 2 months old, rerun it with a new first line.

## 4. Packaging

**Titles:**
1. Why your croissants flatten: 4 causes, in the order to check them
2. I fixed flat croissants by changing one thing
3. Flat croissants? Check your butter first
4. 4 proofing mistakes that flatten croissants
5. The croissant fix nobody told me, after 3 failed batches
6. What a flat croissant is telling you
7. How I'd rescue a flat croissant batch, step by step
8. Croissant troubleshooting: symptom → cause → fix

**Cover:** one close photo of a flat croissant beside a good one, with 2–3 words ("Flat vs. fixed"). Don't repeat the title.

**First lines (pick one, and keep exactly the promise of the title):**
- "Flat croissants are almost never a recipe problem. They're a butter problem."
- "Four things flatten a croissant. Check them in this order."
- "My croissants were flat for months. This is what finally fixed them."

**Launch post:** one real tip from inside the piece, not a bare link.

**Before each post, check three things:**
- **Who would DM it?** Name one specific friend (for example a home baker who struggles with laminated dough) and what they'd say.
- **Would a reader reach the end?** Cut anything a skimmer would skip.
- **Is it true to the title?** Nothing bait-like, and no "like if". Reports, mutes and blocks carry large negative weights (report -234 on 3 Dec 2026).

For quotes, add your own number or example. "True" and "this" add nothing.

## 5. Week plan (4 hours = 240 minutes)

| Day | Block | Min |
|---|---|---|
| Mon | Short post: croissant opening line (the test) | 30 |
| Tue | Draft the pillar piece | 60 |
| Wed | Check the test result, then package and publish the pillar (60 min). If the test is below the bar, spend this on 2 short posts instead. | 60 |
| Thu | Quotes with an addition (25) + replies to local bakers and customers (20) | 45 |
| Fri | Rerun of the focaccia idea (20) + replies (10) | 30 |
| Sun | Review: log posts, views and bookmarks | 15 |
| **Sum** | 30 + 60 + 60 + 45 + 30 + 15 | **240 of 240** |

- Publish the pillar early in the week so its 48 hours fall on days people are online.
- Spread posts across days. Don't stack them in one morning.
- Reply to people in your niche who follow you back. A reply boost for that case was in the code from July 2026, though the weights change often.
- Leave Saturday empty. Post notices like "closed Monday" or price changes whenever they're needed, outside this time budget.

## 6. Test and stop rule

- **Count each week:**
  - posts shipped
  - how many passed the DM test
  - quotes with an addition
  - reruns
  - pillar pieces
  - minutes used
- **Review date:** 3 Jan 2027, after 4 weeks.
- **Stop rule:** if fewer than 3 posts a week shipped, or fewer than 50% passed the DM test, cut back to short posts and quotes only, then review again. You can change these numbers.
- **What this can't show:** why a post spreads, or whether your account will grow. I'm not forecasting followers or views.

## 7. First step this week (about 20 minutes)

Write the three croissant first lines above in your own words, pick one, and schedule it as Monday's test post.
