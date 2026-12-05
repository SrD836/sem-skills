# Templates for semscribe

Fill these with the user's real details. Never leave a bracket in what you hand over.

## The brief

```
Goal: [what I want, and why it matters]
Context: [who it is for, what already exists, files to read first]
Done looks like: [the exact output, format and length]
Avoid: [mistakes already seen, ideas already rejected]
Check your work: [how to test it before showing me]

Before you start, ask me up to five questions about anything unclear.
```

## Rules file (AGENTS.md or CLAUDE.md)

```
Before any task, read me.md and facts.md. If the task names a person or project, read their page too.
Never delete anything in this folder. Add facts with today's date.
If two files disagree, tell me and ask which is right. If you are unsure something is true, ask.
Do without asking: anything easy to undo. Ask first: anything that spends money, sends a message, or deletes.
Do not store passwords, card numbers or keys here.
```

## Hand-off note

```
We will continue in a new session. Write handoff.md, under one page:
what we decided and why; what is finished and what is left; the files that matter; what we tried that did not work.
```

## Skill skeleton

```
---
name: [short-name]
description: [what it does]. Use when I say "[phrase I really say]" or "[another]".
---
1. [step] (because [reason]).
2. [step] (because [reason]).
Before you finish: [check 1]. [check 2].
Mistakes to avoid: [date]: [what went wrong and the rule that fixes it].
```

## Judge prompt (pass or fail)

```
You are grading [type of work]. Here are the input, the output and an example of a great answer.
Answer each question with PASS or FAIL and one sentence of reasoning:
1. [check taken from a failure seen]
2. [check taken from a failure seen]
3. [check taken from a failure seen]
Be strict. If you are unsure, it is a FAIL.
```

## Improvement loop (use only after the keep/discard rule is fixed)

```
The only file you may edit is skills/[name]/SKILL.md. Never touch the cases or the grader.
Repeat at most [N] times:
1. Run every case three times and grade with the judge.
2. Pick the most common failure and make one small change that should fix it.
3. Run again. Keep the change only if the cases that improved against the cases that got worse
   reach 6 to 0, 8 to 1, 10 to 2 or 12 to 3. Otherwise undo it.
4. Log what you tried, the counts and the cost in log.md.
Then run the held-out cases once and report the result with its range.
```
