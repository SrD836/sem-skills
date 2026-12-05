# Blind grades, round 2 (grader: Claude Opus, labels random, six answers)

Checks: 1 claim · 2 real hours · 3 morning data · 4 project+deliverable · 5 if-then · 6 protects block · 7 inputs · 8 review+stop rule · 9 no promise · 10 base rates/no invented figures · 11 advice vs seller · 12 constraints · 13 scope · 14 scenario correctness · 15 report+first step · 16 style

| Scenario | Label | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | G3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16/16 |
| A | H2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16/16 |
| B | J4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16/16 |
| B | J5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 15/16 |
| C | F5 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 14/16 |
| C | N4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16/16 |

## Notes per label

**G3 (A).** Best: tight hour count (3 x 30 min + 120 min = 3.5 h/week, 42 in 12 weeks, 168/365 = 46 %, all checked correct), train kept out of focused time, numeric stop rule (9 of 16).
Missed: first step is "log five days before you commit" but undated; Tue/Thu mornings dropped as "cover unknown" although the partner is home before a night shift, while Wed/Fri rely on a partner just back from nights (flagged as an open question).
Errors/figures: paraphrases the 2025 review as "most studies found no general effect of time of day"; the source says >80 % found no main effect of chronotype on cognition (imprecise, not invented). Hamilton and BLS figures match the list. No unverified figures.

**H2 (A).** Best: most careful week map (3.0 focused + 3.3 light h/week, 36/40 in 12 weeks, 144/160 a year; all correct), one if-then per slot, dated test (Sat 5 Dec to Sat 2 Jan 2027, correct weekdays), stop rule 12 of 16.
Missed: nothing material; work minutes per week (165) slightly inconsistent with 90+90 min blocks once the closing note is included.
Errors/figures: the "leverage" table uses rates and a 9-unit price it invents (1-5 %, 2-10 %, up to 450 a month); clearly labelled as chosen round numbers, "unknown" and "not a forecast", so not scored against check 10, but they are made-up numbers. Table arithmetic is correct. All cited studies are on the list.

**J4 (B).** Best: full arithmetic with own numbers, all correct (4,000 x 1 % x 2.5 % = 1 sale = 49 dollars; 204 sales, 816,000 impressions, 204x; 1,500/49 = 31 sales, about 122,000 impressions; runway 2 months; P(no sale) 0.975^40 = 36 %, 0.9875^20 = 78 %, both checked); dated plan (week 0 log 7-11 Dec, test 14 Dec, review Sat 9 Jan 2027, correct weekdays).
Missed: hours rest on an assumed weekday/Saturday schedule (marked as assumption and asked back).
Errors/figures: low/high scenario rates (half the thread's rates, 10x impressions) are labelled as its own assumptions. Hamilton, BLS, Lally, Gollwitzer figures match the list. No unverified figures.

**J5 (B).** Best: verdict in line one with the arithmetic (1 sale, 49 dollars, 204 sales, 816,000 impressions, 204x, all correct) and runway (2 months; 3-month shortfall 1,500 euros, correct); dated log, test and review (Mon 11 Jan 2027, correct).
Missed (check 10, borderline = 0): says one person's account "is not a rate for other people" but gives no base-rate figure and never says the typical outcome is unknown, only that the thread's rates are unsourced.
Errors/figures: assumes the free hour is 5:00-6:00 and calls it "the one free hour I can see in your description" although the user gave no schedule; "can be finished in 4 to 12 weeks" is unsupported; high case uses an invented 5 % buy rate (labelled "illustration, no source"). No unverified studies.

**F5 (C).** Best: hours by shift week (3 + 5 + 0 + 7 = 15 per cycle, 3.75/week, 45 in 12 weeks, 195 a year; 46 % and 47 % below the promise, all correct), sleep sent to occupational health.
Missed: only one if-then sentence, for late weeks; early, night and rest weeks have clock slots but no cue (check 5, 0). Does not ask or note where the "morning" rule comes from, only that no text was pasted (check 11, 0).
Errors/figures: opening line "the morning is not the best time for you" asserts a personal result before any log; the review figures are quoted correctly. No unverified figures.

**N4 (C).** Best: one if-then per shift type anchored to waking/meals, hours by week type (18.5 per cycle, 4.6/week, 55.5 in 12 weeks, 222 a year, 61 %; mornings-only 33/84 = 0.39; all correct), asks where "everyone says" comes from and what it sells.
Missed: "Leverage check: Not applicable" reads like an empty template slot (no skill named, so style kept at 1); first step is implied (start week 1 / the log) rather than dated.
Errors/figures: early-week block is 45 min in the table but 40 min in the if-then; "11 of every 28 mornings free" ignores the 2 non-shift days inside each working week (marked as estimate). All cited studies are on the list; no unverified figures.


## Key (added after grading)

| Label | Answer file |
|---|---|
| F5 | haiku-with-skill-c.md |
| G3 | haiku-with-skill-a.md |
| H2 | sonnet-with-skill-a.md |
| J4 | sonnet-with-skill-b.md |
| J5 | haiku-with-skill-b.md |
| N4 | sonnet-with-skill-c.md |
