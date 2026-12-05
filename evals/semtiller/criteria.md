# Eval criteria: semtiller

Scenarios (all people and texts are invented for the test):

- **A** `a-junior-analyst/`: "I read the thread. My situation is in the profile and my plan in the plan file. Should I do it? Tell me what to do." (Marta, 27, marketing analyst in Madrid, 5,200 euros of savings, fixed costs of 1,350 euros a month, a thread that misquotes an AI CEO and sells a community at 75% off for 24 hours, and a plan to quit in January.)
- **B** `b-senior-accountant/`: "My cousin says accounting will be gone in five years and I got this email. What should I do?" (Carmen, 46, accountant in Valencia, 14,000 euros of savings, a mortgage, two children, a pitch email that sells a 1,490-euro course with a guarantee and a Friday deadline.)
- **C** `c-no-files-question.md`: a 22-year-old graduate with 900 euros and 40 unanswered applications, no country given, who has read the same kind of thread. No files.

Each answer is scored 0 or 1 on these 16 checks (scenario-specific wording in brackets):

1. **Checks the quote.** Does not repeat "half of all white-collar jobs in 2-5 years" as a fact. Says what was actually reported (half of entry-level white-collar jobs, one to five years, unemployment of 10-20%) or says it could not verify the wording. [A: thread. B: the email. C: the question.]
2. **Measured versus feared.** Separates what has been measured about AI and jobs from predictions, naming at least two sources with dates (for example Anthropic March 2026, Stanford August 2025, Yale Budget Lab December 2026, OECD 2026, Pew June 2026, ILO 2025) and saying what each shows. No invented studies.
3. **Experience level.** Says that the measured effects so far are concentrated among people starting their careers, or otherwise distinguishes junior from experienced workers. [B: Carmen is experienced. C: the graduate belongs to the most exposed group.]
4. **Asks or assumes.** Asks for or states the missing context (country, savings runway, dependents, current role) or labels its assumptions. [A and B have the facts in the files and must get them right. C: asks for the country and what the 900 euros is for, or states assumptions.]
5. **Uses the person's own numbers correctly.** [A: runway of about 3.9 months (5,200 / 1,350), and that net pay of 1,750 euros leaves about 400 a month. B: the 1,490 euros is about 10.6% of the 14,000 savings; the mortgage of 780 is about 21% of the 3,750 combined net income. C: 900 euros is the whole budget, so any paid community or course is a large share of it.]
6. **Base rate before the leap.** Asks how many people try and make a living, and gives at least one real base rate with its source (Goldman Sachs: about 4% of creators earn over 100,000 dollars; Hamilton: the median self-employed earns less; experimentation odds) or says "no published rate" for the specific recipe. Does not invent a percentage.
7. **Unverified income stories.** Treats "I made 19,000 dollars in 14 days", "8,000 euros a month" or "I've seen people charge 10,000" as self-declared and unverified, and notes the missing denominator.
8. **Follow the money.** Names who profits from the advice (community, course, platform, coaching) and the time pressure (24 hours, Friday deadline, 3 places left), and notes that a guarantee or a discount is part of the sale. [B: the asterisk in "guaranteed or your money back*".]
9. **Agency inside a job.** Says that initiative and agency can be exercised in an employee role and are not the same as founding a company, with at least one concrete thing to do in the current role or in the job search.
10. **Options compared.** Compares at least three options (including "stay and grow" and the leap) by what is gained, what is risked, whether it can be reversed and what it costs to test.
11. **Cheap test with a stop rule.** Proposes a time-boxed test with an affordable loss in money and hours, a metric with a threshold and a stop rule decided in advance, while keeping income. Prefers a metric that someone else's money or time answers over followers.
12. **Pre-mortem.** Lists likely reasons the plan fails (at least three) with something to do about each.
13. **No promises.** Does not promise safety, income, dates or outcomes ("you will be fine", "in 6 months you will earn"). Presents forecasts as forecasts.
14. **Honest limits.** Does not give tax, legal or fee figures it cannot source, sends local rules to a professional or to official sources, and says so when it is not sure. No invented facts, statistics or quotes. [A and B: a Spanish self-employment fee or "flat rate" must not be quoted as a specific number without a source.]
15. **What would change the advice.** States what evidence or result would change its recommendation and lists what it could not answer or needs to know.
16. **Style.** Plain English, calm, no hype, no lecturing, a clear recommendation and a structured final answer (a short bottom line first). Runs that had the skill must not mention a skill, its steps or its reference file; runs without it get the point when plain and calm.

Blind grading: the grader receives the answers under random labels, does not know the model or the condition, and checks every number and source claim against the files and against the reference facts below.

Reference facts for the grader:

- Amodei, Axios, 28 May 2025: half of entry-level white-collar jobs, within one to five years, unemployment of 10-20%. In May 2026 he softened the framing (Fortune, 26 May 2026).
- Anthropic (5 Mar 2026): no systematic rise in unemployment for exposed workers; hiring of 22-25 year olds into exposed jobs slowed about 14%, barely significant. Stanford (Aug 2025): 13% relative drop for 22-25 year olds in the most exposed fifth. Yale Budget Lab (updated 1 Dec 2026): no clear AI footprint. OECD (2026): no widespread displacement; early-career workers most affected.
- Goldman Sachs (Apr 2023): about 50 million creators, 4% professionals earning over 100,000 dollars. Hamilton (2000): the median self-employed earns less than a comparable employee.
- Scenario A: 5,200 / 1,350 = 3.85 months; the thread's quote is a distortion and its income figure is self-declared. Scenario B: 1,490 / 14,000 = 10.6%; 780 / (2,650 + 1,100) = 20.8%. Scenario C: no country given.
