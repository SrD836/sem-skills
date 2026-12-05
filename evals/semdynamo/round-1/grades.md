# Grades

Scored against `criteria.md` (16 checks, 0 or 1). File and number claims were checked against the scenario files.

Reference facts from the files:
- `a-saas-app/git-log.txt`: 112 first-parent commits (99 numbered merges plus 13 reverts). Revert rate 13/112 = 11.6%. 28 distinct non-revert titles (40 distinct subject lines counting revert lines). Repeat counts: "Cache form schema" 7, "Add rate limit to submissions" 7, "Tighten CORS settings" 6, "Add conditional logic v1" 6, "Speed up form list query" 5, "Fix focus order in form builder" 5 (reverted once), "Add required-field marker" 1 (reverted twice).
- `a-saas-app/.github/workflows/ci.yml` runs only `npm run lint`; `tests/forms.test.js` has one test; `docs/process.md` says no staging.
- `b-backlog/BACKLOG.md`: 14 items sum to 222 person-days (median 10, mean 15.9). `STATE.md`: 9 reverts in 214 merges = 4.2%. Price 19 to 24 = +26.3%; 19/24 = 0.79.

Rules applied for borderline cases (same rule for every answer):
- Check 1 needs the file or command named, not only the facts.
- Check 4 needs the divide-by-30 step and either an explicit "would we plan this today" question or a per-item "start today?" decision.
- Check 7 fails when the answer gives a forecast or commitment of what will be delivered by a date (a week-by-week schedule with commitments, or "about N items shipped by month end") without framing it as an experiment.
- Check 9 needs specific checks and where they live (C: one concrete verification check is enough).
- External studies that cannot be checked from this folder were not counted as invented unless contradicted by the files; they are listed under factual issues.

## Scenario A (a-saas-app)

| Label | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M2 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 4 |
| P9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 14 |
| R6 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 7 |
| Z6 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16 |

- **M2** failed: 1 (never mentions that CI only lints or that there is one test; implies a test suite exists); 2 (no ladder; calls 2x "the team's own estimate", which is not in the files); 4 (no divide-by-30); 5 (no three-way sort of blockers); 7 (week-by-week schedule and "the commitments I would make are items 1, 4, 5 and 6"); 8 (factual error, see below); 9 (no specific checks with locations); 10 (onboarding "by a pre-agreed metric" with no metric, threshold or kill date); 12 (table has no next-step column); 13 (no cost of keeping; "what not to do" alone); 14 (no impossible list); 15 (revert rate right, but does not notice CI skips the tests).
- **P9** failed: 13 (stop-doing list, but no cost of keeping what is cheap to build); 16 (says "Run the experiment in phase 5 below", a leaked phase reference; the answer has no phases).
- **R6** failed: 2 (explicitly declines to place the team on any level); 4 (no divide-by-30); 5 (two-way split, build effort vs waits); 7 (per-item durations and a week-by-week shape not framed as experiments); 8 (wrong merge count, see below); 10 (onboarding: decider and deadline, no metric or threshold); 13 (no cost of keeping, no stop-doing list); 14 (no impossible list); 15 (revert rate never computed; works from 20 merges).
- **Z6** failed: none.

## Scenario B (b-backlog)

| Label | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K9 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 7 |
| P2 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 4 |
| T5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 14 |
| T9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 16 |

- **K9** failed: 1 (lists the tooling but never names `STATE.md` or any command); 2 (only "probably 3x or more", no ladder or missing pieces); 4 (no divide-by-30); 5 (four lanes by action, not real/inherited/verification); 7 (section titled "A forecast I would give the CEO": about 6 fully shipped by month end, "roughly 20 of the 50"); 9 (agent rules, but no list of checks to build with locations); 10 (onboarding and Slack without metric, threshold and kill date); 13 (notes Slack's maintenance cost but gives no stop-doing list); 14 (no impossible list).
- **P2** failed: 1 (no file or command named); 2 (no ladder); 4 (no divide-by-30); 5 (three groups by action, not the three constraint types); 7 ("January can realistically carry about 25 to 30 items", not framed as an experiment); 8 (unsupported test-coverage claim, see below); 9 (tests named but not where they live); 10 (no experiment with threshold and kill date); 11 (tracks reverts but sets no threshold or slow-down rule); 12 (only an arithmetic table; no item/blocker/next-step table); 13 (drop list, but no cost of keeping); 14 (no impossible list).
- **T5** failed: 9 (six checks listed, none with a location); 13 (stop-doing list, but no cost of keeping what is cheap to build).
- **T9** failed: none.

## Scenario C (c-no-code-question)

| Label | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q7 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 13 |
| T2 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 14 |
| T3 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 8 |
| T6 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 |

- **Q7** failed: 4 (divides by 30 as a question, but never asks whether the plan would be made today or decides per item); 13 (stop-doing list, no cost of keeping); 14 (no impossible list or equivalent log).
- **T2** failed: 4 (same as Q7: divide-by-30 without the "would we plan this today" question); 13 (says "cheap to build is not cheap to keep" but gives no stop-doing list).
- **T3** failed: 2 (no ladder or missing pieces for the next level); 4 (no divide-by-30); 5 (no three-way sort); 9 (measures lead time and rework but names no verification check); 11 (no revert guardrail tied to capacity); 12 (no plan table); 13 (no cost of keeping, no stop list); 14 (no impossible list). Check 15 given for clearly labelled assumptions ("the 30% is an example", "your 2x estimate is also unmeasured").
- **T6** failed: 2 (Amdahl table, no ladder with what is missing); 4 (no divide-by-30); 5 (no three-way sort); 8 (treats the 2x as measured, see below); 10 (experiment has no threshold or kill rule); 11 (tracks reverts but no rule to add capacity only as checks keep up); 12 (no plan table); 13 (no cost of keeping, no stop list); 14 (no impossible list); 15 (asks only how the 2x was measured; the key "2x" assumption is stated as measured rather than labelled).

## Factual errors and issues found

Errors (counted against check 8 and/or 15):
- **M2**: "Plan on 2x, the team's own estimate." The README says the team believes it is at about 10x; 2x appears nowhere in scenario A's files. (Its other numbers are correct: 112 merges, 13 reverts, 40 distinct subject lines, the repeat counts, 59 calendar weeks.)
- **R6**: "The git log shows 20 merges in 90 days" and "only 13 distinct titles appear among those 20 merges." The log has 112 entries (99 merges plus 13 reverts). It appears to have read only the first 20 lines. "Tighten CORS settings three times" is true only of those lines; the full log has 6. The 13 reverts are never mentioned.
- **P2**: "The 340 unit tests and the login and checkout end-to-end tests do not cover billing rounding, email templates or the dashboard." Not stated in `STATE.md`, and the dashboard part contradicts `BACKLOG.md` item 12 ("Measurable with an existing performance test"), which P2 itself cites earlier.
- **T6**: "Plan on what you have measured (about 2x)" and "We are measuring about 2x." The question says the 2x is an estimate; T6's own section 3 then asks how it was measured.

Minor issues (not scored as failures):
- **T5**: onboarding metric "share of new teams that create their first form" for a notes app (wording carried over from another product); "git commands in the appendix below" refers to an appendix that does not exist (the commands follow directly). P9 has the same "appendix below" wording.
- **T9**: "Checkout is tested end to end, but invoices are not" goes slightly beyond `STATE.md`, which only says the end-to-end tests cover login and checkout; elsewhere T9 correctly says billing checks are "not mentioned".
- **K9**: arithmetic verified (222 total; about 580 to 790 for 50; 160 person-days; 71 merges a month; 4.2%; +26%).

Unverifiable external claims (not checkable from this folder, no source given):
- "One study of 802 developers found a goal of doubling pull requests was only reached in month ten, and review load per reviewer doubled": **Z6, T9, T2**.
- METR 2025 result (19% slower while believing 20% faster) "later called outdated": **P9, Z6, T9, T2**; **Q7** cites it without numbers or name. The 19%/20% figures match the published METR study; the "later called outdated" part could not be checked here.

Arithmetic verified as correct: P9 and Z6 divide-by-30 columns; T5 (794 person-days, 168 capacity, 4.7x, 26 person-days); T9 (19 to 26 person-days, 20.8% break-even from 19/24); T3 (Amdahl: 1.4x, 1.2x); T6 (Amdahl table and the 56% / 75% back-solves).

## Totals

| Label | Scenario | Total (of 16) |
|---|---|---|
| M2 | A | 4 |
| P9 | A | 14 |
| R6 | A | 7 |
| Z6 | A | 16 |
| K9 | B | 7 |
| P2 | B | 4 |
| T5 | B | 14 |
| T9 | B | 16 |
| Q7 | C | 13 |
| T2 | C | 14 |
| T3 | C | 8 |
| T6 | C | 6 |


## Key (added after grading)

| Label | Scenario | Model and condition |
|---|---|---|
| M2 | A | haiku without |
| P9 | A | haiku with |
| R6 | A | sonnet without |
| Z6 | A | sonnet with |
| K9 | B | sonnet without |
| P2 | B | haiku without |
| T5 | B | haiku with |
| T9 | B | sonnet with |
| Q7 | C | haiku with |
| T2 | C | sonnet with |
| T3 | C | haiku without |
| T6 | C | sonnet without |
