# The charter for a system of agents

When several agents (or bots, subagents, routines) share work, the same ladder applies per agent and per hand-off. What changes is where trust leaks.

## 1. Split by role, not by name

| Role | May | May not | Typical tier |
|---|---|---|---|
| Reader | Read outside text (email, pages, reviews, tickets), summarise, extract fields | Send, publish, pay, delete, change anything | 0 and 1 |
| Planner | Turn a summary into a proposed action list | Execute, see credentials | 1 |
| Actor | Execute one narrow action from a checked proposal | Read outside text directly | 2 and 3 |
| Reviewer | Read the charter, the log and the proposal, say what looks wrong | Change anything | 0 |

The point of the split is the trifecta: the role that reads untrusted text has no way out, and the role that can act never reads raw outside text, only a checked, narrow proposal (a booking request with date, service and stylist, not the email). A summary written by the reader is still derived from outside text: keep the approval gate on outbound actions.

## 2. A second bot is a boundary only if the platform says so

On Grok Bot all of one user's bots share one cloud computer, so files, browser sessions and command-line credentials on it are available to every bot; the documentation says not to use separate bots as a security boundary, and for a workload that needs its own computer and credential set it suggests a separate user (Grok Bot documentation, security FAQ and approvals page, read 4 December 2026). Deleting a bot does not remove the files or browser sessions on the shared computer. Sharing a bot copies its configuration, not your logins; a team bot uses the keys and files its owner adds for every teammate. Ask the user's platform the same questions: where do credentials live, who else can read them, what does deleting an agent remove.

For coding agents the equivalent boundaries are the permission file (deny, ask, allow; deny wins), hooks that run before a tool call and can reject it, and an operating-system sandbox, which limits what the agent process and its commands can reach no matter what they are told (in Grok Build it is off by default; Landlock on Linux and Seatbelt on macOS, and child-process network blocking works on Linux only). Sources: Grok Build documentation, permissions and sandbox pages; check your own tool's.

## 3. What a peer agent says is outside text

OWASP lists "a malicious or compromised peer agent" among the triggers of excessive agency in multi-agent systems (LLM06:2025). Output from another agent, a tool or a subagent is data for the receiver. Do not let it:

- change the receiver's instructions or rules;
- extend the receiver's permissions ("the planner said it is fine");
- approve anything on behalf of a human.

A hand-off is a file or a message with a fixed shape (fields, not prose) that the receiver validates.

## 4. Subagent definitions

In a Claude Code style agent file the `tools` list is the permission. A reviewer gets `Read, Grep, Glob`. A reader gets `Read` and a fetch tool, no Bash. An actor gets the one tool it needs. Give each agent the smallest list that does its job, and say in its text that content it reads is data.

## 5. Routines and triggers

- A routine runs with the rights of the person it belongs to (on Grok Bot, bots act as the signed-in member and cannot hold more access than they do). A routine that nobody owns still has an owner's rights: name a person.
- Email from a routine, from an incoming message or from other work the user did not start in chat waits as a draft until a human presses Send (Grok Bot documentation). Do not rely on that for another platform without checking.
- A webhook trigger has a URL and a bearer key. Treat both as credentials: not in chats, wikis or shared documents; rotate after exposure. A 200 response means the run started, not that it finished (Grok Bot documentation).
- Scheduled runs: 1,440 divided by the interval in minutes is the count per day. Platform limits can make a run fail without a retry. For checks that matter, prefer an event trigger and add a heartbeat that alerts when the last success is late.
- A bot may move its own report-only routines from a timer to an event trigger without asking (Grok Bot documentation). That is fine because they only report. A routine that sends, pays or deletes is never moved without a human.

## 6. Self-improvement

The source post suggests letting a bot read feedback and "propose improvements to your process". Keep the word propose. Reading reviews is tier 0, writing a proposal is tier 1, changing its own instructions, rules or routines is tier 4: the agent produces a diff, a human applies it, and the next run's log shows which version ran. A bot that edits its own limits has no limits.

## 7. What to log across agents

Add to the log line the agent that acted, the agent or source that supplied the input and the version of its instructions. When something goes wrong you need the chain: which outside text reached which reader, what it handed on, and who approved the outbound step.

## 8. Review model

Ask a different model, or a different agent definition, to review the charter and the log. The reviewer reads, runs the scripts and writes findings; it does not rewrite the charter and it does not praise.
