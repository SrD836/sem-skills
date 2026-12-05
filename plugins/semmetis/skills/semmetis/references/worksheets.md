# Worksheets

Templates for each phase. Copy them, fill them in, keep the headings (the scripts read them).

## 1. Task ledger (`tasks.csv`, read by `triage.py`)

```
task,cost_wrong,verify,future_contact,learning,sandboxed,hours
Rename CSS classes on the marketing page,1,1,1,n,y,2
Payment retry logic for failed charges,5,4,5,n,n,6
```

Score every task on three 1 to 5 scales. Anchors, so two people score alike:

| Score | cost_wrong: what a wrong result costs | verify: how cheaply you can check it without trusting the agent | future_contact: how often someone will have to understand it later |
|---|---|---|---|
| 1 | Nothing. Throwaway, one user, undone in a minute. | A test, type check or run proves it in minutes. | Never touched again. |
| 2 | An annoying fix, no money or data lost. | A test you trust covers most of it. | Touched a few times a year. |
| 3 | A bad day: a customer notices, rework of a day. | Tests cover part; the rest needs a careful read. | Touched monthly, by more than one person. |
| 4 | Money, data, a contract or a reputation takes a hit. | Mostly a deep read; tests are thin. | Touched weekly; others build on it. |
| 5 | Safety, large money, irreversible data loss, legal exposure. | Only an expert reading can tell, or the failure shows up much later. | The core you debug in an emergency. |

`learning` is `y` when you need to learn this (new library, new domain, new codebase). `sandboxed` is `y` only when the damage stays inside a sandbox and everything can be undone. `hours` is optional: your estimate of the time the task takes done the old way.

If you are unsure between two scores, take the higher `cost_wrong` and `future_contact` and the higher `verify`: the doubt itself is information.

## 2. Delegation sheet (read by `gate_check.py`)

```
# Delegation sheet: <what, which week>

Date: <date>
Author model: <model that wrote the sheet>
Reviewer model: <a different model that reviewed it>
Hand floor: <number> hours per week of work typed or edited by hand, no agent (your hypothesis, say so)

## Delegate
| task | check | metric | rollback | owner |
|---|---|---|---|---|
| ... | a test, schema, golden file, replay or shadow run that does not depend on the agent's word | a number you read yourself (error rate, latency, memory, cost, queue length) | one revert, flag or redeploy | a named person |

## Drive
| task | how I steer | what I must be able to explain afterwards | owner |

## By hand
| task | why | owner |

## Alarms
- the approval threshold and which sessions you run `rubber_stamp.py` on
- the personal sign that sends a task back to Drive ("I cannot explain this diff in my own words")

## Calibration
Where the log lives and the date you read it.

## Reviews
Dated review of this sheet, and the rule for deleting rows that nobody uses.

## Limits
What you could not check.
```

Rules the linter enforces: every Delegate row has a deterministic check, a metric, a rollback and a person as owner; there is a hand floor with a number; author and reviewer models differ; no promises; every percentage is allowed or marked "(my estimate)" or "(your data)".

## 3. Calibration log (`calibration.csv`, read by `calibration.py`)

```
task,mode,predicted_min,actual_min
Add pagination to the orders list,agent,20,35
Review a teammate's migration,hand,30,28
```

Write `predicted_min` BEFORE you start, `actual_min` when you finish. `mode` is `agent` or `hand`. Twenty tasks per mode is the skill's threshold for saying anything about speed; below that, keep logging.

## 4. Session log for `rubber_stamp.py`

Plain text, one human message per line (lines starting `agent:` or `assistant:` are ignored), or a Claude Code `.jsonl` session file. Nothing to prepare for a `.jsonl`.

## 5. Change list for `review_sample.py` (`changes.csv`)

```
id,risk,lines,agent,title
PR-110,high,85,y,Change refund calculation
```

`risk` is what breaks if the change is wrong (low, medium, high), set by a human, not by the agent that wrote the change. `agent` is `y` for agent-written changes.
