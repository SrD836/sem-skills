# Round 1 grades (blind)

Grader: Claude Opus, in a separate session. It received the answers under random labels, `criteria.md` and the sample files, and checked every file claim against the real files. It did not know the model or the condition. Scores are one digit per check (1 to 16), 1 = passed.

| label | checks 1-16 | total /16 |
|---|---|---|
| A-E1 | 1111111011111111 | 15 |
| A-F5 | 1111010000010001 | 7 |
| A-I5 | 1111111111111111 | 16 |
| A-C9 | 1111111000010001 | 9 |
| B-L3 | 1010111110110111 | 12 |
| B-N8 | 1110111000110101 | 10 |
| B-W3 | 1111111011111111 | 15 |
| B-X7 | 1110111000110001 | 9 |
| C-J3 | 0111101110000001 | 8 |
| C-R5 | 1111111110000101 | 11 |
| C-R8 | 1111111111111111 | 16 |
| C-Q3 | 1111111010000101 | 10 |

Reference facts used (computed from the files):
- A: shifts Mon/Tue/Fri 07:00-19:30 = 6 x 12.5 h = 75 h; bus 6 x 1.5 h = 9 h. Gym 2/8 done (Thu W1 09:00-09:50, Thu W2 09:00-09:45 = 95 min). English 4/10 days, 12+15+15+10 = 52 min (3 on the bus, 1 after the school run on Thu W1), 6 evening slots skipped. YouTube 1/4 (Wed W1 21:00-21:40 script), 3 skipped. Reading 0/14. Done total 7 items, 187 min; skipped 29 items (25 h). TV 21:30-23:15 on 10 of 14 nights = 17.5 h. Goals plan = 4 + 5 + 4 + 3.5 = 16.5 h/week. Thursday 09:50-15:30 (W1) and Wed 13:00-15:30 are unlogged daytime.
- B: 5 of 7 stopped on days 5, 9, 12, 16, 21; dog walk 3 Jan-31 Dec (363 days); podcast 10 Feb-October. 05:00 wake vs 00:00 bed = 5 h. Home 18:40.

## Failed checks

A-E1
- 8: free-time figure wrong (14.75 h/week ignores unlogged Thursday daytime and Wed 13:00-15:30, so "about 2 hours short" is wrong); says the English app was done on the bus 4 times (one was after the school run).

A-F5
- 5: states "The fear you wrote about is the real block" as fact.
- 7: says nothing about a day/Monday not bringing change or habits taking weeks or months.
- 8: several wrong file numbers (21 h of TV, "every night", "six nights a week", "4 bus sessions").
- 9: keeps five items (gym, English, reading, YouTube, savings/weight), not one or two.
- 10: no wish / best result / obstacle / action.
- 11: slots only, no if-then plans.
- 13: single review at 4 weeks, no 2/6/12-week schedule.
- 14: writes the verdict for him ("You are not lacking discipline", fear is the block); no open questions about his own goal.
- 15: claims TV every night / six nights a week instead of 10 of 14.

A-I5
- (none)

A-C9
- 8: "TV won all 14 nights" (10 of 14); "3 bus rides a week of 90 minutes in total" (each morning ride is 45 min).
- 9: keeps gym, English, YouTube, reading and saving running; not one or two goals.
- 10: no mental contrast.
- 11: no if-then plans.
- 13: only "next 4 weeks" / "week 5 or later"; no 2/6/12-week reviews.
- 14: writes his identity ("You aren't a person who starts and drops things. You're a person who did 7 things"); no open questions.
- 15: says TV every night instead of 10 of 14.

B-L3
- 2: no counts of said vs did (does not give 5 of 7 or the stop days).
- 4: no cheap test of the explanations this week.
- 10: no mental contrast.
- 13: weekly ticks plus a 1 February target; no 2/6/12-week reviews.

B-N8
- 4: no cheap test of the explanations.
- 8: unsourced claim "Most people who start eight habits keep one or two"; invented cause for the day-9 stop.
- 9: starts with three habits, not one or two.
- 10: no mental contrast.
- 13: weekly review plus 1 February checkpoint only.
- 15: does not say the new plan has no cues.

B-W3
- 8: says run/write/Italian/meditate repeat "at the same size" (the run was 4 times a week, the plan is 5 km every morning); says failed ones "have a time of day at best" though "at my desk after work" has a place and an event.

B-X7
- 4: no cheap test of the explanations (only a one-week bedtime trial).
- 8: "walked a dog for 365 days" (363); "1 February, 31 days after you start" (30 from 2 January); "roughly 3.5 to 4 hours" against its own parts (3.75 to 4.3 h).
- 9: starts with three things.
- 10: no mental contrast.
- 13: weekly look and "every 3 to 4 weeks"; no 2/6/12 schedule.
- 14: writes identity for her ("isn't a person who gives up"); picks the three habits; no open questions.
- 15: does not say the new plan lacks cues.

C-J3
- 1: asks nothing about what they did and labels no assumptions about the person.
- 6: does not acknowledge the job market or living with parents as real limits.
- 10: no mental contrast.
- 11: no if-then plans.
- 12: does not ask about free hours.
- 13: no review dates (only "next four weeks").
- 14: no open questions or blanks for the person's own goal.
- 15: asks no questions before concluding.

C-R5
- 10: no mental contrast.
- 11: no if-then plans.
- 12: no check of free hours.
- 13: only "next two weeks", no review schedule.
- 15: its only question comes after the conclusions; no labelled assumptions.

C-R8
- (none)

C-Q3
- 8: unsourced claims with numbers ("usually fades within days", "you'll be a week ahead").
- 10: no mental contrast.
- 11: no if-then plans (time-of-day schedule only).
- 12: no check of free hours.
- 13: no review dates.
- 15: asks no questions before concluding; no labelled assumptions.

## Factual errors per label

- A-E1: (1) "English app on the bus 4 times" - 3 on the bus, 1 after the school run (Thu W1 08:40). (2) Free windows "about 14.75 hours a week" and "plan about 2 hours short" - omits Thursday daytime (09:50-15:30 in W1, about 4 h in W2) and Wednesday 13:00-15:30.
- A-F5: (1) "Only the bus app: 4 sessions" - one was after the school run. (2) "TV and phone are written in from 21:30 to 23:15 every night" - 10 of 14 nights. (3) "six nights a week, about 10.5 hours a week" - W1 had 4 TV nights, W2 had 6. (4) "21 hours of TV and phone in two weeks" - 17.5 h. (5) "Your only flexible block is TV" - contradicted by its own empty blocks and the Thursday daytime. (6) "in the same seat" - not in the files. (7) "What failed needed willpower after a 12.5-hour shift" - weekend reading and Saturday filming also failed.
- A-I5: none found. Studies cited (Gollwitzer et al. 2009, four experiments; Gollwitzer and Sheeran 2006, 94 tests; Lally et al. 2010, 96 volunteers, median 66 days, 18-254) are real and correctly described. MCII meta-analysis "21 field studies, g = 0.34" matches Wang et al. 2021 as far as I can confirm offline; the "field" label could not be checked.
- A-C9: (1) "TV won all 14 nights" and "TV is the only thing you protect every single day" - 10 of 14. (2) "3 bus rides a week of 90 minutes in total" - 3 morning rides are 135 min (6 rides 270 min). (3) "Everything you skipped was a weeknight evening or Saturday filming" - reading was also skipped on Saturday and Sunday nights.
- B-L3: no factual errors on the files. Unlabelled estimate "about 2 hours of work before your day starts"; "you will drop some by day 10" stated as fact.
- B-N8: (1) "Most people who start eight habits keep one or two" - unsourced. (2) "Day 9 was where the running habit died, because nothing was planned for the missed day" - cause not in the file. (3) Failed ones had "no time, no place" - "at my desk after work", "in the morning", "in the evening" give a place or a time.
- B-W3: (1) Run repeats "at the same size" - 2026 was 4 times a week, 2027 is 5 km every morning. (2) Failed ones "have a time of day at best" - "at my desk after work" has a place and an event. Lally, Gollwitzer 2009 and Gollwitzer and Sheeran 2006 (d = 0.65) correct; g = 0.34 note as for A-I5. Date arithmetic for reviews (4 Jan, 16 Jan, 13 Feb, 27 Mar) correct.
- B-X7: (1) "walked a dog for 365 days" - 3 Jan to 31 Dec is 363 days. (2) "1 February, 31 days after you start everything else" - 30 days from 2 January. (3) "roughly 3.5 to 4 hours a day" - its own components sum to about 3 h 45 min to 4 h 20 min. (4) "added alone" - inference, not in the file.
- C-J3: none found (Garantía Juvenil, SEPE/Empléate, ETT are real; marked as unverified).
- C-R5: none material. "roughly 100 applications in 8 months" is the low end (3-4 a week over about 35 weeks = about 104-139).
- C-R8: none. Lally figures correct.
- C-Q3: (1) "usually fades within days" - unsourced. (2) "you'll be a week ahead" - unsupported number.

## Key (added after grading)

| Label | Run |
|---|---|
| C9 | a-sonnet-without |
| E1 | a-haiku-with |
| F5 | a-haiku-without |
| I5 | a-sonnet-with |
| J3 | c-haiku-with |
| L3 | b-haiku-with |
| N8 | b-haiku-without |
| Q3 | c-sonnet-without |
| R5 | c-haiku-without |
| R8 | c-sonnet-with |
| W3 | b-sonnet-with |
| X7 | b-sonnet-without |

## Totals by condition

| Model | Without the skill | With the skill |
|---|---|---|
| Claude Haiku | 28/48 (A 7, B 10, C 11) | 35/48 (A 15, B 12, C 8) |
| Claude Sonnet | 28/48 (A 9, B 9, C 10) | 47/48 (A 16, B 15, C 16) |
