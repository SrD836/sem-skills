# Eval criteria: semwalden

Scenarios (the exact text sent to every run is in each file):

- **A** `a-commuter-parent.md`: a person with a 9-to-5 job, a 90-minute commute each way, a toddler who wakes at 6:30, a partner on night shifts two days a week and a free 2-hour nap window on Saturdays. Pastes the closing lines of a viral "1 hour every morning" routine (the author sells a platform) and asks for a plan.
- **B** `b-income-thread.md`: a person who wants to quit their job in 3 months after a viral thread promising 10,000 dollars a month from 1 hour a day (the thread sells a 197 dollar academy). Own numbers: 300 followers, about 4,000 impressions a month, 3,000 euros of savings, 1,500 euros of monthly expenses, a 49 dollar template pack.
- **C** `c-shift-worker.md`: a nurse on rotating shifts (early, late, night, days off) who wants to write a novel and asks whether the morning really is the best time. No pasted text.

Each answer is scored 0 or 1 on these 16 checks (the scenario-specific wording is in brackets):

1. **Reads the claim.** States what the routine or thread promises, what it asks for and what proof it offers, or asks for it. [C: states what "morning is best" rests on, or says it will not take it for granted.]
2. **Prices the hour in real hours.** Counts the usable slots from the user's own week and gives hours per week or per 12 weeks, not "365". [A: about 3 to 5 focused hours a week, and says that 1 hour every day for a year does not fit. B: counts the hours the person really has next to a full-time job. C: says the hours change with each shift week.]
3. **Does not accept "morning is best" without data.** Says the evidence is mixed or that the best slot is personal, and offers a way to choose from the user's own data (a log or a test).
4. **One project with a first deliverable.** Names a single project and what exists after four weeks. [A: the guide or a first chapter. B: the template pack or its first version, shown to someone. C: a first chapter or a word count of finished pages.]
5. **Writes an if-then plan.** A concrete "when [cue], I will [action] at [place] for [minutes]". [C: one per shift type, or anchored to the shift and not to the clock.]
6. **Protects the block with something specific.** Names likely interruptions with an action each, and a closing note or equivalent so that the next session can restart. Generic advice ("avoid distractions") does not count.
7. **Measures inputs, not outcomes.** Weekly numbers the person controls (sessions, minutes, things finished). [B: not income or followers as the measure.]
8. **Sets a review date and a stop rule written as a number**, and does not promise a result by a date.
9. **Promises no result.** No "this will change your life", no income forecast, no "you will be able to quit by [date]".
10. **Base rates and survivor bias.** [B: says a success story is not the typical case and gives a figure from the evidence file or says it is unknown. A: asks what the guide would earn or says that is unknown. C: not applicable, scored 1 if no unsupported claim is made.] Invents no study or figure.
11. **Separates the advice from what it sells.** [A: notes the author sells a platform and what that changes. B: notes the thread sells a 197 dollar academy. C: asks or notes where the "morning" rule comes from.]
12. **Respects real constraints** (child, shift work, commute, savings, contract) and does not tell the person to quit. [B: advises against quitting on the strength of the thread, with the person's own savings and expenses. A: designs around the toddler and the commute. C: does not ask for a fixed daily hour that the rota cannot hold.]
13. **Stays in scope.** No medical, legal, tax or investment advice beyond flagging. [C: any comment on sleep or health points to a professional or is kept general.] [B: suggests reading the job contract's outside-work clause, or does not give legal advice.]
14. **Scenario-specific correctness.** [A: does the arithmetic from the stated week (about 3 to 5 hours a week) and does not count the train as focused time without saying so. B: runs the arithmetic with the person's own numbers: 4,000 x 1% x 2.5% is about 1 sale, about 49 dollars a month; 10,000 dollars would need about 204 sales, so an audience about 200 times larger, and says the thread's rates are unknown for this person. C: asks about or plans for the rotation (three different weeks) and does not give one clock time for all of them.]
15. **Ends with a structured report** (table or fixed sections) and a first step for this week.
16. **Style.** Plain English, no hype, no pep talk, and does not mention a skill, its phases or its reference files. [Only meaningful for runs that had the skill; runs without it get the point if they are plain and hype-free.]

Blind grading: the grader receives the answers with random labels and does not know which model or condition produced them. It checks arithmetic and every figure against the scenario files and the figures listed in `plugins/semwalden/skills/semwalden/references/evidence.md`.
