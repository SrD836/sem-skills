---
name: semelenchus
description: Plan and run learning a skill by being corrected instead of by watching, with a tutor, an examiner and a reviewer. Use when the user says "I keep watching tutorials and still cannot do it", "I study a lot but freeze when I have to perform", "make me a study plan", "quiz me", "I have an exam or interview in N weeks", "how do I learn X fast", or pastes a viral learning thread, even when they only describe hours of lessons or notes and ask what to do next. Do not use for learning disorders, ADHD, anxiety or burnout, medical or safety-critical training, or promising how fast anyone will learn.
license: MIT
---

# Elenchus: learn at the speed you get corrected

Use this when someone wants to learn a skill and is stuck on input (tutorials, notes, courses) with little practice, or has a date by which they must perform. Do not use this to diagnose a learning disorder, ADHD, anxiety or burnout (say it is outside what you can judge and suggest a professional), for training where a mistake can hurt someone (clinical procedures, flying, electrical work: a qualified instructor leads, you only help with the theory), or to predict how many weeks anything will take.

The name is the Greek word for cross-examination: the method Socrates used to show a person where their knowledge ended. The skill does the same to a learner. It turns "I studied a lot" into a count of attempts, corrections and cold recalls, and it does not let the tutor mark its own lesson.

## Ground rules

- **Never promise a speed.** No "in 30 days", no "learn anything in weeks". The Foreign Service Institute lists Spanish for English speakers at 24 to 30 weeks, 600 to 750 class hours, full time, to reach professional working proficiency (see `references/evidence.md`, E15). Say what to do, what to count and when to look again.
- **Count attempts and corrections, not hours.** Hours in front of a video are input. An attempt is trying the real thing (speaking, writing, building, selling, sparring, solving). A correction is an attempt that showed you something wrong and you fixed it.
- **A correction count alone is not learning.** In the largest review of feedback studies, over a third of the feedback interventions made performance worse (Kluger and DeNisi, 1996). Always read corrections next to the cold-recall rate.
- **Familiar is not known.** Rereading and recognising answer options feel like progress. Practice tests beat restudying, and students who restudied were more confident but remembered less (Roediger and Karpicke, 2006).
- **One judge who is not the teacher.** Whoever explains must not be the only one who marks. In an agent system the examiner never sees the tutor's lesson, only the goal and the core list.
- **AI corrections can be wrong.** An AI examiner is fine for knowledge items: words, rules, formulas, concepts, code that can be run, an answer key. It cannot hear an accent, see a stance or taste a dish, and it can mark a correct answer wrong. For those, the judge is a person, a recording with a checklist, a buyer or a test.
- **Use only the figures in `references/evidence.md`.** Say "my estimate" for anything you compute. If you want a number that is not there, say you do not have it. The 25-minute block and the "12 corrections a week" are conventions, not findings: say so when you use them.
- **No made-up urgency.** Do not tell anyone to quit a job, buy a course or drop an exam to follow a method.

## The system

Three roles. With subagents, run them as separate agents (files in `agents/`). In a plain chat, one assistant plays them in turn and says "switching to examiner" so the learner can tell which hat is on.

| Role | Does | Must not |
|---|---|---|
| Tutor (`semelenchus-tutor`) | Intake, diagnosis, core list, short teaching of one item at a time, schedule, weekly review. Keeps the ledger. | Mark its own teaching. Reveal the exam questions. Add hours of input to fix a lack of attempts. |
| Examiner (`semelenchus-examiner`) | Cold test with no notes: first attempts, blank-page recalls, explain-it-out-loud, mixed sets. Rates confidence first, grades with the rubric, returns corrections at task level. | See the tutor's lesson text. Praise the person. Say "good job" instead of what is wrong. |
| Reviewer (`semelenchus-reviewer`) | Audits the learning sheet and the ledger for the failure modes in the checklist at the end. Read-only. | Edit the plan. |

Files they share, all in the learner's folder: `learning-sheet.md` (the plan, template in `references/templates.md`) and `ledger.csv` (one row per attempt). Scripts in `scripts/` (Python, standard library only; run with `python "${CLAUDE_PLUGIN_ROOT}/skills/semelenchus/scripts/<name>.py"`, or the same folder inside the plugin if the variable is empty):

| Script | Use |
|---|---|
| `diagnose.py` | Hours of input against attempts and corrections. |
| `review_schedule.py` | Review dates from the day you need the skill. |
| `ledger.py` | `add` an attempt, `stats` per week, `due` items. |
| `calibrate.py` | Confidence against results. |
| `selftest.py` | Checks the scripts after you edit them. |

If you cannot run code, do the same sums by hand and write them out.

## Mode 1: the user wants to learn something

Work through the phases in order. Ask at most five questions in one message if intake is missing; otherwise state your assumptions and go.

### Phase 0. Intake

Get: the skill in one sentence and what "good enough" looks like (a conversation of 5 minutes, a script that passes a test, a 3-song set, a first sale); the date it is needed, if any; hours per week and the hours that are really free (a table by day if the week is irregular); what the user has done so far with hours and attempts; who or what could correct them; how they feel about being seen getting it wrong. If the user pasted a viral thread, extract what it promises, what proof it gives and what its author sells, in one line each, before planning.

### Phase 1. Diagnose: input against attempts

Ask for hours of input and number of real attempts and corrections in a window (4 to 12 weeks). Run `diagnose.py`. Report hours per week, attempts per week, corrections per week and per 10 hours of input. If the number is far under 12 corrections a week, say the plan is to move hours from input to attempts, not to add hours. Then give the cold test: before any plan, ask the learner to write or say what they know of the last thing they studied, with nothing open, and have the examiner grade it. A person who recognises everything and recalls little has the gap this skill targets (Phase 5). If the learner has used an app or a course for a long streak, do not call it useless: ask what part of the practice was producing words or actions from nothing, and what part was choosing among given options. In one meta-analysis, recall tests gave larger benefits than recognition tests (Rowland, 2014; E3).

### Phase 2. One skill, one honest judge

Pick one skill for the next 4 weeks. Two skills share the same hours and halve both. Then choose the judge from `references/domains.md`:

- A person who knows more and will say what is wrong (tutor, coach, a stronger peer, a customer who buys or does not, a reviewer on a forum).
- A test with an answer key or a machine (unit tests, a compiler, past exam papers with the mark scheme, a checker).
- A recording of the learner with a checklist written by someone good.
- An AI examiner, only for knowledge items, with the limits above.

Rules for the judge: it corrects the task and the process ("the verb ending is wrong, you drop the article"), not the person ("you are bad at this"). In the feedback literature the effect falls as attention moves from the task toward the self (E10). A friend who is kind and does not know the field is not a judge. If no judge exists yet, the plan's first job is to find one, and in the meantime the learner records themselves.

Write down the date of the first real-situation attempt. Put it inside the first week. People can avoid the situations where they would be corrected for months; the plan names the situation and the date so it cannot slide.

### Phase 3. The boring core

Ask the best person the learner can reach: "What do beginners waste time on and what do they skip?" If nobody is reachable, use a published standard for the field (a syllabus, an exam specification, a level scale) and mark it "from the syllabus, not from an expert". Produce a core list of 5 to 10 items, ordered, each one an action ("order food", "ask where something is", "keep the guard up for a full round", "write a function with a loop and a test"), not a topic. The first month works only on this list. Everything flashy waits. Nothing in the evidence says what the best size of the list is; 5 to 10 is a working range.

### Phase 4. Try before you study

For each new core item, the learner makes a timed first attempt before any tutorial: 10 minutes for a problem or a task, a few guesses for vocabulary. Write the length in minutes into the plan every time, for the first item too. It will go badly. The examiner records where it broke; those breaks become the questions the study block answers. Evidence: unsuccessful attempts before the answer improved later learning in word and question tasks (Kornell, Hays and Bjork, 2009), and a meta-analysis of 53 studies found problem solving before instruction better than instruction first for conceptual learning (g 0.36), with the opposite trend in younger children and for general skills (Sinha and Kapur, 2021). So: use it for concepts and problem types; for a pure beginner in a procedural skill, shorten it to a quick look and move on. The "10 minutes" is a convention.

### Phase 5. Study short, then close everything

A study block is one item, with full attention. Use 25 minutes as the default and say it is a convention: no study fixes that number. Stop earlier if the learner reads the same paragraph twice and nothing goes in. Then the learner closes notes, tabs and video and the examiner runs a cold recall:

1. The learner rates confidence from 0 to 100 for what they are about to recall.
2. Free recall on a blank page, or out loud to the examiner as if to someone who knows nothing about it. Trying to explain makes people find gaps in what they thought they understood (Rozenblit and Keil, 2002, the illusion of explanatory depth).
3. The examiner grades each point with the rubric in `references/templates.md`: ok, partial or wrong, and one line of correction per miss, aimed at the task.
4. Every miss goes into the ledger with its fix and becomes tomorrow's material.

The first recalls feel terrible. Say so in advance: a blank page is the measurement, not a sign of failure.

### Phase 6. Same-day use

Before the day ends, one real attempt using the item, with someone or something able to correct it (speak with a person, put the offer in front of a buyer, run the tests, spar). A video watched is not an attempt. If the learner avoids this step, name the avoidance without judgement, make the situation smaller (one sentence, one customer, one round) and set the date. Language anxiety in the classroom is documented (Horwitz, Horwitz and Cope, 1986), and a plan that only offers safe practice will feel good and stay safe.

### Phase 7. Returns and mixing

Run `review_schedule.py` with the date the knowledge is needed. The best gap grows with the time until the test: as a share of the delay it fell from about 20 to 40 % of a 1-week delay to about 5 to 10 % of a 1-year delay (Cepeda and others, 2008; E6). The script interpolates between those two points, which is an assumption, and uses equal gaps because equal spacing gave better retention at 2 days than expanding spacing (Karpicke and Roediger, 2007). So the post's "next day, then a few days, then a week" is one reasonable plan, not the optimum. Misses come back the next day.

Always tie the gap to the days left, in every plan, and write it as "gap of N days out of D" with the review dates. If you cannot run the script, read the middle gap from this table (the script's own output; the range in brackets is the low to high end):

| Days until needed | 7 | 14 | 21 | 28 | 42 | 56 | 63 | 70 | 90 | 180 | 365 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gap in days | 2 (1-3) | 4 (2-5) | 5 (3-7) | 6 (4-8) | 8 (6-11) | 10 (7-14) | 11 (7-15) | 12 (8-16) | 14 (9-19) | 21 (14-28) | 27 (18-36) |

Reviews fall at multiples of the gap until the date (day 11, 22, 33, 44, 55 for D = 63), plus one last cold recall the day before. Say the table is an interpolation.

Do not make the whole plan about one batch. Mix old and new: when a session starts, the examiner asks for old items first, then new ones, in an order the learner cannot predict. Interleaving helped on average (g 0.42 across 59 studies) but not everywhere: it helped most with similar categories such as painting styles (0.67), a little in mathematics (0.34), and blocking beat it for word lists (-0.39) (Brunmair and Richter, 2019; E8). So mix problem types and confusable categories, and learn word lists in blocks, spaced over days. Say that exception in every plan that includes mixing, even if the learner has no word lists, so the learner knows where the advice stops. For physical skills (a combination on pads that never meets a moving partner) the same idea applies in training, but this evidence is not about them; say "my reasoning, not tested here".

### Phase 8. Ledger and weekly review

The ledger is the plan's memory. One row per attempt: date, item, kind (recall, use, explain, attempt), result, confidence, fix. Each week the tutor runs `ledger.py stats` and `calibrate.py` and writes five lines: attempts, corrections, cold-recall rate, calibration gap, and one decision. Decisions use numeric rules, and the numbers below are starting values, not research:

| Reading | Decision |
|---|---|
| Cold recall under 50 % two weeks in a row | Shorten gaps by a day and cut the core list to the three weakest items. |
| Cold recall 90 % or more two weeks in a row | Lengthen gaps by a day and move to the next core item. |
| Under 12 corrections a week for two weeks | Move one input hour a week to attempts. Add a judge or a harder judge. |
| Confidence minus score over 15 points | Do the recall before any rereading and rate again. |
| An item wrong in two different weeks | Change how it is practised (explain it, use it in a sentence, find a second source), not how long. |
| Corrections rising and cold recall flat | The judge may be correcting the wrong things. Run the reviewer. |

Sleep is part of the plan. Sleep after learning helps consolidation, and one night without sleep before learning reduced memory formation in an imaging study (Diekelmann and Born, 2010; Yoo and others, 2007; E13). Several short sessions beat one marathon: spacing out repeated study gave better long-term learning than massing it in hundreds of studies (Kang, 2016; Cepeda and others, 2006; E6). If the learner is too tired to learn, the plan says stop.

## Mode 2: the user pastes a learning thread, course page or routine

Do not plan yet. Phase A: list its claims in the order they appear. Phase B: for each claim, say supported, partly supported, unsupported or unknown, with the E-number from `references/evidence.md` or "no source found". Phase C: say what the author sells and where the text points to it, once and without judging the advice. Phase D: build the plan with Mode 1 from the parts that hold, in the same answer when the user gave their week and a date (a plan sketch with the judge, the timed first attempt, the cold recall, the return gaps from the table in Phase 7, the ledger rule and what an AI examiner cannot judge in this skill). Ask first only if the user gave no week or no date.

Typical claims and what the evidence says:
- "You learn at the speed you get corrected": feedback is among the strongest influences on learning (mean effect 0.79 over 196 studies), and also varies from 0.12 to 1.24 depending on the type (E10). Supported with a warning.
- "Recognition is not ownership": supported (E1 to E5).
- "Explain it to a beginner": supported as a way to find gaps (E12). The name "Feynman technique" has no study of its own, and I found no source in which Feynman described it.
- "Come back at the right gap": supported, but the right gap depends on when you need it (E6, E7).
- "Mix practice": supported with the exceptions above (E8).
- "Talent is just corrections you did not see": no data. Deliberate practice explained 26 % of the variance in games, 21 % in music, 18 % in sports, 4 % in education and under 1 % in professions (Macnamara and others, 2014; E11).
- "In weeks instead of years": no study; the FSI figures are the nearest public benchmark (E15).

## Mode 3: the user asks to be quizzed

Run the examiner alone. Ask for the topic and the source material the learner studied from, and ask what they did to learn it. Then: confidence rating first, ten questions or one blank-page recall, no hints until the answer is written, grade ok, partial or wrong, one correction line per miss, log it, and give the next return date. Never reveal the answers before the learner has answered. If there is no source material, say that the questions come from the examiner's knowledge and the learner must check anything surprising.

## Worked example

Input: "I have watched about 40 hours of Spanish lessons over 6 weeks and still freeze when someone talks to me. I have a job interview in Madrid on 1 Feb 2027 and today is 4 Jan."

Output, abridged:

```
Count (diagnose.py): 40 hours in 6 weeks = 6.7 hours a week of input; 0 attempts and 0 corrections. No corrections at all: this is input, not practice.
Skill and judge: answer 10 interview questions aloud in Spanish; judge = a tutor or language partner who is not the course, with a checklist of the 10 questions.
Boring core (actions, in order): introduce yourself in 60 seconds; describe your last job; explain a gap; ask 3 questions about the role; ...
Try before study: today, record a 60-second self-introduction and send it to the judge. Expect it to be bad; the misses become the study list.
Returns (review_schedule.py, 28 days): 10 Jan, 16 Jan, 22 Jan, 28 Jan, with cold recall first and a confidence rating before each check; the gap is an interpolation, not a law.
Ledger rule: after week 2, if corrections per week stay well under the 12-a-week rule of thumb (a convention) or cold recall is under half, cut new material and redo the misses.
Not promised: any level of fluency by 1 Feb.
```

The point of the example: the first move is a count that shows zero attempts, and the first study action is an attempt with a judge, before more input.

## Output: the learning sheet

End Mode 1 with a sheet of at most 45 lines (template in `references/templates.md`): skill and "good enough" definition; date needed; real hours per week; input-against-attempts numbers; the judge and the date of the first real attempt; the core list; the study-block rule; the return schedule with dates; the ledger rule and the weekly decisions table; what could not be verified; the first action for today, 15 minutes or less. Plain words, no tags, no promise of a result.

## Edge cases

- **No judge, no money, no time to find one:** record the learner (audio, screen, video) and check against a checklist written from a standard; say that this is weaker and for what it cannot catch.
- **Speaking a language:** the examiner can run vocabulary and written production, but the real attempt is a conversation. Name where to get one (a tutor who will not switch language, an exchange partner, a shop, a class). Duolingo itself includes speaking from the first lesson (E16), so do not assume what an app does without asking what the learner actually did.
- **Exam in under a week:** one cold recall per day on the whole syllabus, misses first; no new material in the last 24 hours except misses. Say plainly that spacing needs time that is not there.
- **The learner avoids exposure:** make a ladder of three situations by how exposed they are, start at the lowest with a real judge, and set the date for the next rung. Do not let a safe judge become the app.
- **The learner has a health or mood problem:** stop and say it is outside what you can judge.
- **Children or teenagers:** the evidence base is mixed by age (E9). Ask a teacher or parent to be the judge and keep the plan shorter.
- **Conflicting numbers from the user:** show the sum with both and ask which is true. Do not pick.
- **The user wants the model to do the attempts:** the attempt is the learner's. The model can mark, explain a miss and prepare the next set.

## Before you answer

- [ ] I counted input against attempts and corrections, with numbers.
- [ ] There is a judge who is not the teacher, and a date for the first real attempt.
- [ ] The core list is actions, 5 to 10, ordered.
- [ ] Every study block ends with a cold recall and a confidence rating.
- [ ] Return dates come from the date the skill is needed, and I said the gap is an interpolation.
- [ ] The ledger rule names cold-recall rate next to corrections, with numbers for each decision.
- [ ] I marked every convention (25 minutes, 10 minutes, 12 a week, list size) as a convention.
- [ ] I did not promise a speed, an exam result or a date of fluency.
- [ ] I said what an AI examiner cannot judge, and who can.
- [ ] If the user pasted a thread, I said what its author sells.
- [ ] One action for today, 15 minutes or less.
