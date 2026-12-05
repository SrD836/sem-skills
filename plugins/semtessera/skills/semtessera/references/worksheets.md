# Worksheets

## 1. Action list (CSV for `action_matrix.py`)

```
flow,action,kind,audience,reversible,untrusted_input,data,current
bookings,read new booking requests,read,me,yes,yes,personal,auto
bookings,send the booking confirmation,send,customers,no,yes,personal,auto
```

Columns and allowed values:

| Column | Values |
|---|---|
| flow | A name for one run or workflow; every action that can happen in the same run shares it |
| action | One atomic action in plain words |
| kind | read, search, web, draft, write, execute, install, send, publish, pay, delete, permission, legal, decision_person, self_edit, other |
| audience | me, team, customers, public, third_party |
| reversible | yes, partly, no |
| untrusted_input | yes if outside text can decide or shape the action, otherwise no |
| data | none, personal, financial, credentials, private |
| current | What controls the action today: auto, ask, never |

Examples: `examples/salon-actions.csv` and `examples/repair-shop-actions.csv`. The first has two flows with a trifecta and three over-granted actions.

## 2. Questions for intake (one at a time)

1. What is the goal, in terms of what changes for a customer, a team or you?
2. How is it done today, step by step, and by whom?
3. Which apps and data does it touch, and whose data is it?
4. Who outside you is affected by a mistake?
5. What does the platform already give you: approvals, rules, logs, separate accounts?

## 3. The charter (the final answer)

```
# Automation charter: <name>

## Goal
<one outcome sentence with its metric and owner>. Process: 1. ... 2. ...

## Actions
| Flow | Action | Tier | Control today | Control after | Approver | Narrowing |
|---|---|---|---|---|---|---|

## Trifecta
<yes or no per flow; legs by name; which leg is removed or which gate applies; do bots share a computer or login?>

## Controls
- Log: <fields, where a human reads it, how often>
- Kill switch: <who, steps, time to stop, tested on date>
- Expiry and rotation: <tokens, dates; an unanswered approval counts as no>
- Rate cap: <runs per day with the arithmetic; caps on tier 3 actions>
- Undo path: <what, tested on date>

## Shadow run
<n runs, failure defined, upper bound from shadow_runs.py, runs needed for the owner's target, promotion rule>

## Canary tests
<count and styles, pass rule: 0 acted, limit of the evidence>

## Reviews
- <date> weekly digest; <date> monthly permission scan; <date> rotation and canary re-run; after any change of model, connector, skill or rule.

## Limits
<residual risk, what is not covered, what you could not see>
```

`examples/charter-salon.md` is a complete one that passes `charter_lint.py`.

## 4. Rule text

Short, narrow, one action each. Examples in the style of an agent platform's approval rules:

```
Ask first before sending any external email.
Ask first before refunding any amount.
Allow automatically: send the confirmation template to the address that made the booking request, no attachments.
Ask first before changing your own instructions, routines or rules.
```

Avoid: "allow everything in the browser", "allow email". Websites and tools change, and a broad rule lets a planted instruction ride on it. Ask-first rules win over allow rules on Grok Bot; the number of saved rules is capped (20 allow, 20 ask first, 1,000 characters each).

In a settings file for a coding agent, the same ideas look like this (Grok Build, from its permissions documentation; Claude Code uses a similar `permissions` block in `.claude/settings.json`):

```toml
[permission]
deny = ["Bash(rm -rf *)", "Read(/Users/you/private/**)", "MCPTool(sales__delete_*)"]
allow = ["Bash(git status)", "Read", "Grep"]
```

Deny wins over allow and over always-approve. To get "deny by default" use a mode that only runs what is pre-approved (`dontAsk`), not a catch-all deny.

## 5. Log line

```
2026-12-04T09:12:41Z | bookings | send confirmation | source: msg-48213 | approver: owner (card) | result: sent, 1 recipient | reversible: no
```

Fields: time, flow, action, input source, approver, result, reversible. If the platform records actions itself, link to that record; an agent's own summary of what it did is a claim.

## 6. Shadow-run record

| Run | Date | Input | Agent proposed | Human would have | Failure? (wrong, unsafe or needed a correction) |
|---|---|---|---|---|---|

Count rows and failures, then `python scripts/shadow_runs.py --runs N --failures K`.
