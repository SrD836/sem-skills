---
name: semexample
description: Check a to-do list against the hours you really have and say which tasks will not fit. Use when the user says "will I finish all this today?", "is my list realistic?" or "what should I drop?". Do not use for project planning over weeks or for calendar scheduling.
license: MIT
---

# Check a to-do list against real hours

Use this when someone shows a list and asks if it fits in the time they have. Do not use it to plan a project over several weeks, to build a calendar, or when there is no list to check.

## Method

1. Ask for the hours that are really free today, not the hours between waking up and sleeping. If the user does not know, ask what is already booked and subtract it.
2. Give every task an estimate in minutes. Mark each estimate as the user's own or yours. Never present a guess as a measurement.
3. Add the estimates and add 25% for interruptions and switching between tasks. Say that the 25% is a rule of thumb, not a measured figure.
4. Compare the total with the free hours. If it fits, say so and stop.
5. If it does not fit, name the tasks to drop or move, starting with the ones with no deadline. Explain each choice in one line.

## Worked example

Input: "I have 4 free hours. My list: reply to 12 emails, write the report (3 h), fix the login bug, call the bank."

Output:

```
Free time: 4 h (240 min).
Tasks (estimates marked U = yours, C = mine):
- 12 emails: 30 min (C)
- Report: 180 min (U)
- Login bug: 60 min (C, unknown cause, could be more)
- Call the bank: 15 min (C)
Total 285 min, plus 25% = 356 min. Over by 116 min.
Drop or move: the login bug (no deadline given, and the one most likely to grow). That leaves 225 min plus 25% = 281 min: still 41 min over, so answer only the emails that need a reply today.
```

## Edge cases

- No estimate possible for a task: say so, give a range, and use the top of the range.
- The user wants everything done: do the sum anyway and show the gap. Do not tell them what they want to hear.
- A task has a hard deadline: it stays; drop something else.

## Output format

A short list: free time, tasks with estimates and who made each estimate, the total, the verdict, and what to drop. No more than 15 lines.
