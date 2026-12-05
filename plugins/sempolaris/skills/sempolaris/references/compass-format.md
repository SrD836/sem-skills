# The compass file

A compass is one JSON file. Plain JSON, so any agent or script can read it and a person can edit it by hand. Example files: `examples/marta/compass.json` (clean) and `examples/messy/compass.json` (every common mistake).

```json
{
  "person": "free text, the name the person chose",
  "week_hours_free": 16,
  "slack_share": 0.2,
  "values": [
    {
      "id": "v1",
      "name": "short label",
      "statement": "a sentence in the person's words, a way of living, not a result",
      "rules": [
        {
          "id": "r1",
          "action": "what is done",
          "cadence": "3x/week",
          "minutes": 25,
          "cue": "after dinner, at the kitchen table",
          "swap": "one episode of a series",
          "minimum_minutes": 5,
          "minimum": "five minutes of flashcards"
        }
      ]
    }
  ],
  "goals": [
    {
      "id": "g1",
      "value": "v1",
      "outcome": "Pass the A2 Dutch exam",
      "deadline": "2027-03-15",
      "measure": "score on a weekly mock test, pass mark 60%",
      "feedback": "a mock test every Sunday",
      "commitment": "exam fee paid and date booked"
    }
  ]
}
```

## Fields

| Field | Required | Meaning |
|---|---|---|
| `week_hours_free` | yes | Hours in a normal week that are free after work, sleep, care and chores. The person's estimate; ask for the calendar if it looks high. |
| `slack_share` | no (0.2) | Share of free time left unplanned. 0 to 0.9. Under 0.1 gives a warning. |
| `values[].id`, `statement` | yes | Id used by rules, goals and the log. The statement must pass the finish test. |
| `rules[].id` | yes | Id used in `log.csv`. Unique across the file. |
| `rules[].cadence` | yes | `daily`, `weekdays`, `weekly`, `monthly`, or `Nx/week` (also `N times per week`). Anything else is an error: the script does not guess. |
| `rules[].minutes` | yes | Normal dose per session, positive number. |
| `rules[].cue` | yes | A time, place or event. "Whenever", "when I have time", "sometime", "later" are errors. |
| `rules[].swap` | yes | The activity this replaces, or the slot that is really empty. "nothing" gives a warning. |
| `rules[].minimum_minutes` | yes | The floor for a bad day. Above the normal dose is an error; above half of it is a warning. |
| `rules[].minimum` | no | The minimum dose in words. |
| `goals[]` | no | A goal needs `value`, `outcome`, `measure`, `feedback`, `commitment`; `deadline` is expected. |

## The log

`log.csv`, UTF-8, header `date,rule_id,minutes,note`. One row per session done, ISO dates, minutes as a number. A minimum-dose session is a session: write `min` in the note. Rows with a bad date or negative minutes are listed and skipped, never silently dropped.

## What the scripts check

`scripts/compass_lint.py compass.json [--json]`: exit 0 clean, 1 errors, 2 unreadable. Error codes: `NO-VALUES`, `VALUE-NO-STATEMENT`, `VALUE-NO-RULE`, `VALUE-DUPLICATE-ID`, `RULE-MISSING-FIELD`, `RULE-DUPLICATE-ID`, `RULE-CADENCE-UNREADABLE`, `RULE-MINUTES-INVALID`, `CUE-VAGUE`, `MINIMUM-ABOVE-NORMAL`, `BUDGET-UNKNOWN`, `BUDGET-OVER`, `SLACK-INVALID`, `GOAL-MISSING-FIELD`, `GOAL-UNKNOWN-VALUE`. Warning codes: `VALUE-LOOKS-LIKE-GOAL`, `TOO-MANY-VALUES`, `TOO-MANY-RULES`, `TOO-MANY-GOALS`, `CUE-SHORT`, `SWAP-NOTHING`, `MINIMUM-NOT-SMALL`, `SAME-CUE`, `SLACK-LOW`, `GOAL-NO-DEADLINE`.

`scripts/week_report.py compass.json log.csv [--week DATE] [--weeks N] [--json]`: sessions against plan, minutes by value, time against free hours, and flags `STALLED`, `DORMANT-RULE`, `DORMANT-VALUE`, `CREEP`, `UNKNOWN-RULE`. Weeks run Monday to Sunday.

The limits of 3 values, 3 rules per value and 3 goals are design choices of this skill, not results of a study. The script's goal detector reads words and numbers, so it will miss some goals and flag some directions: treat each warning as a question.
