# Grades (blind, 16 checks, 0 or 1)

File claims were checked against the scenario files. Verified facts from `a-saas-app/git-log.txt`: 112 merges (first-parent, 90 days), 13 "Revert" commits (13/112 = 11.6%; 13/99 non-revert = 13.1%), none of the reverts carries a PR number, 28 distinct non-revert titles, 23 of them repeat (94 merges, so 71 repeat merges beyond the first), "Add rate limit to submissions" and "Cache form schema" 7 times each, "Add required-field marker" reverted twice, "Fix focus order in form builder" 5 merges and 1 revert. `ci.yml` runs only `npm ci` and `npm run lint`; one test in `tests/forms.test.js`; no `eslint.config.*`. B: 14 estimates sum to 222 person-days (median 10, mean 15.9); 9/214 = 4.2%.

## Scenario A (a-saas-app)

| Label | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16 |
| H8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 14 |

- F4 failed: none. (Minor: "no test devices" for the mobile app is asserted without a file behind it; not enough to fail check 8.)
- H8 failed: 8 (cites an unsourced "study of 802 developers" with specific figures, month ten and doubled review load, and says METR "later called that result outdated"; neither can be verified from the files or a cited source); 16 (says "which is why the skill asks for evidence in the repo", mentioning a skill).

## Scenario B (b-backlog)

| Label | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| J3 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 12 |
| N7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16 |

- J3 failed: 4 (divides by 30, but has no "would we plan this today?" question and the per-item column is "Start in January?", a scheduling slot rather than a start-today decision); 5 (piles are easy/real/verification/decision/stop; no inherited-constraints group); 7 (commits to delivery by date: "ship a first wave of about 15 to 20 items" in January, API "build in February", "Wave 2 (February)", not framed as experiments); 8 (onboarding metric "publish a first form" belongs to a form builder, not this notes app, and it says "Same as in the other answer", pointing to text that does not exist in this answer).
- N7 failed: none. (Minor arithmetic slip noted below; it does not invent or overstate.)

## Scenario C (c-no-code-question.md)

| Label | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L5 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 10 |
| V2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 13 |

- L5 failed: 2 (says "plan at 2x" but never names the next rung or what is missing to reach it); 4 (no divide-by-30 step; only "ten times less"); 5 (piles are verification gap / decision / real constraint; no inherited group); 7 ("The main goal, at 2x. This is what the team commits to", a quarter commitment not framed as an experiment); 8 (same unsourced "802 developers" study and "METR later called that result outdated" claim); 13 (stop-doing list exists, but the costs given are planning costs, not the cost of keeping cheaply built things: support, docs, customer attention).
- V2 failed: 8 (same unsourced "802 developers" study and "METR later called that result outdated" claim); 10 (experiment is a template whose kill date is only "a fixed date", no date or interval given); 12 (summary table rows are placeholders and there is no separate short list of what to do first).

## Factual errors found

- H8, L5, V2: "a study of 802 developers ... doubling pull requests reached only in month ten, review load per person doubled" is presented as fact with no source; unverifiable. All three also say METR "later called that result outdated", also unsourced. (The METR 19%/20% figure, the Microsoft one-in-three and Google/Bing 10 to 20 percent rates, and Faulkner 2003 are known published figures; they were not counted against N7, which uses only those.)
- H8: mentions "the skill" in the answer body.
- J3: onboarding metric "publish a first form" does not fit Northwind Notes (a notes app); "Same as in the other answer" refers to nothing in the answer. It also assumes "next month" is January 2027 without saying so (its "four Thursdays" and "168 engineer-days" figures are consistent with that assumption).
- N7: extrapolation to the other 36 items gives "roughly 9 batch, 8 ship small, 3 evidence, 15 human judgment"; 4/14 of 36 is about 10.3, and the four numbers sum to 35, not 36. Minor. All its other arithmetic checks out (median 10, mean 15.9, 222/30 = 7.4, 500 to 790 person-days, 71 merges/month, 24 person-days for items 1, 2, 6, 12, 1 - 19/24 = 20.8%).
- F4: "no test devices" for the mobile app is not supported by any file (minor). All other file and number claims verified (13/112, about 12%; ci.yml lint only; one test; process.md quote; revert titles).
- No answer got the revert-rate arithmetic wrong.

## Totals

| Label | Scenario | Total (of 16) |
|---|---|---|
| F4 | A | 16 |
| H8 | A | 14 |
| J3 | B | 12 |
| N7 | B | 16 |
| L5 | C | 10 |
| V2 | C | 13 |


## Key (added after grading)

| Label | Scenario | Model and condition |
|---|---|---|
| F4 | A | haiku with (round 2 skill) |
| H8 | A | sonnet with (round 2 skill) |
| J3 | B | haiku with (round 2 skill) |
| N7 | B | sonnet with (round 2 skill) |
| L5 | C | haiku with (round 2 skill) |
| V2 | C | sonnet with (round 2 skill) |
