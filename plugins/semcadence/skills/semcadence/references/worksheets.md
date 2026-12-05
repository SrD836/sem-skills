# Worksheets
Copy what you need. Every number here is an example for the arithmetic, not data.

## 1. Post log (input to `scripts/rank_posts.py`)
```
title,views,bookmarks
3 mistakes in logo briefs,900,27
My invoice template,"1,800",31
Morning coffee and my desk,"5,100",4
```
Bookmarks per 100 views = 100 x bookmarks / views. The first line gives 100 x 27 / 900 = 3.00, the third 100 x 4 / 5,100 = 0.08. The third post was seen 5.7 times more and was kept 0.03 times as often. Under about 500 views a ratio can be luck: say so and test again.

## 2. Hours budget
| If you have | Pillar piece | Rest of the week |
|---|---|---|
| 2 hours | Two-week cycle: draft in week 1, package and publish in week 2 | 3 short posts, 1 quote slot, 1 reply slot, 10-minute review |
| 3 hours | Same two-week cycle, bigger draft block | 4 short posts, 2 quote slots, 2 reply slots, 15-minute review |
| 5 hours | Draft and publish in one week | 5 short posts, 2 quote slots, 3 reply slots, a rerun, 20-minute review |
| 10 hours | One pillar piece plus a second small one (a numbered thread) | Same, with live quotes on days with news |
Run `python scripts/week_plan.py --hours H` for the exact minutes. The sum always equals H x 60.

## 3. The 48-hour calendar
A post is a candidate for about 48 hours. Write the publish time of the pillar piece and count 48 hours forward. Mark the days that window covers. If the piece goes out Friday night, half of its window is a weekend; if it goes out Tuesday morning, all of it is working days. Pick the window that matches when your readers are online, which you can only learn from your own analytics.

## 4. Pre-publish card (one per post)
```
Post: ...
DM test: who sends it, to whom, and what do they say?  ->
Finish test: what would a skimmer skip? I cut ->
Bait test: does the title keep its promise?  yes / no
Quote only: what do I add (number / example / breakdown / disagreement)? ->
```

## 5. Weekly log (input to `scripts/test_review.py`)
```
week,shipped,passed_dm,quotes_added,reruns,pillar_done,minutes_used
1,4,3,2,1,0,170
2,3,2,3,1,1,185
```
With the default rule, 16 shipped and 12 passed over four weeks is 75 percent and 4 posts a week, so the plan continues. Write the rule before week 1 and do not edit it afterwards.

## 6. Stop rules, as numbers
- "After 4 weeks, if fewer than half of my posts pass the DM test, I drop the pillar format and keep short posts."
- "After 4 weeks, if I shipped fewer than 3 posts a week on average, the plan is too big; I cut the hours I promised by a third."
- "If a pillar piece does not beat my median bookmarks per view after 2 tries, I stop and test a different idea."
A stop rule can also say "continue": "if both numbers hold for 4 more weeks, I add one pillar piece a month".

## 7. Review questions (week 4)
1. Which 3 posts had the most bookmarks per 100 views, and what do they share?
2. Which quotes added something, and did the original's audience notice?
3. Which hour of the week did I lose first? Cut it from the plan, not from the test.
4. What does the test not tell me? (Why a post spread. Whether the account will grow.)
