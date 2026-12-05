# Delegation patterns

How to run each class from `triage.py`. The ideas come from the essay "Resisting Cognitive Surrender" (Kunal, 2026) unless marked "mine"; each has a prompt or a rule you can paste into an agent's instructions.

## DRIVE: you steer, the agent assists

The essay: for work you care about, "choosing to drive" means intervening in every decision. It is slower to type, but it forces you to engage with each one and gives you the chance to override. The author edits his own posts with a Codex session that suggests, and makes every change by hand. His `AGENTS.md` line for it:

> Never edit files directly, always wait for the author to request or confirm changes, or let him make the edits directly.

Rules of Drive:

1. Small steps. One decision per turn: ask for options and a recommendation, choose, then ask for the next step.
2. You type or accept each change yourself. The agent proposes, shows the diff and waits.
3. The agent explains what it uses. The essay's variant: ask the model to explain any obscure flags and commands so you learn as you go. A paste-ready line: "Before you run or write a command, flag or API you did not use earlier in this session, say in one sentence what it does."
4. A comprehension check at the end (mine): without looking, write three sentences on what changed and why. If you cannot, the task goes back one step.
5. Use it where you will have to debug the result later, where you are learning, or where a wrong result is costly and hard to check.

## Comprehension scaffolding (for DRIVE and for big changes)

- **Four-column review.** The essay has the agent build a view of the pull request with four columns: the usual two for the diff, a third with the agent's running commentary on why it made each change, and a fourth where you write comments and directions. Ask for it as a static HTML file or a markdown table per file.
- **Stacked changes.** Ask for the work as a stack of small changes, each easy to read, with the instruction "make the change easy, then make the easy change" (Kent Beck; the essay links his post, which was not opened for this skill). You review a stack of 6 small diffs faster and more honestly than one of 600 lines (mine: no number measured).
- **Run it.** Walk the code in a debugger, or have an agent drive the debugger while you read, until you can say how data flows through the real path. Execution beats reading when the system is opaque.
- **Explainer harness.** A shell helper that wraps agent commands and asks for an explanation of each flag. The author keeps one called `x`; you do not need his.

## DELEGATE_WITH_GATES: hand over, with a net

The essay lists what makes delegation safe. Each item becomes a column or a line in the delegation sheet.

| Safeguard (essay) | What to write in the sheet | What good looks like |
|---|---|---|
| Observability, black-box and white-box, with your own handle on the metrics instead of the agent's view | `metric`: a number you read yourself | Two or more independent sources (a dashboard and a log count) agree before you trust it |
| Non-functional requirements as canaries | `metric`: memory, CPU, latency, queue length | A baseline from before the change and a limit written down |
| Deterministic validation: held-out code or tools the model cannot argue with | `check`: a test the agent did not write, a schema, a golden file, a property test | The agent cannot see or edit the check |
| Shadow traffic: run the candidate against real traffic with no side effects | `check` for services | Same inputs as production, outputs compared, nothing written |
| Style guide built from your own code and writing | A file in the repository the agent reads first | Generated from your past work, reviewed by you |
| Fast deploys, so changes ship and revert quickly | `rollback`: one revert, flag or redeploy | You have done it once this month |
| Build to throw, then rewrite with what you learned | Note on the row: first version is a prototype | The next iteration starts from the old one and its limits |

Two cautions from the essay: complete delegation usually means building a better sandbox or feedback loop first, and the throw-away rewrites do not suit a team that reviews every iteration, so agree with the reviewers or do not send the early versions for review.

## BY_HAND and the hand floor

Bainbridge (1983): when automation does the easy cases, the operator loses the practice needed for the hard ones. The essay: the harder tasks are the ones the agent fails at, and you have no practice because you never did the easy ones. So some work stays in your hands on purpose, not because it is the best use of time but because it is the practice.

- Pick a **hand floor** in hours per week. Nobody has measured the right dose for developers; it is your hypothesis, to be read against calibration and surprises (see below). Start from the smallest number you would actually keep in a bad week.
- Choose the hand work among the tasks that exercise what you need in an emergency: reading the failing path, writing the core logic, debugging without a replay.
- Rotate it: the same task every week turns into a ritual.

## Alarms

- **Approval streak.** The essay's warning sign: repeatedly tapping "yes, continue". Run `rubber_stamp.py` on the session. When it fires, either build the check that makes handing the task over honest, or stop approving and read the decisions (the essay's two exits).
- **Restart loop (mine).** If you start a new agent session to fix what the last one broke more than twice, stop and read the failing path yourself. The essay describes the loop ("spin up one more session and hope") but gives no number.
- **Borrowed confidence.** The agent sounds equally sure when it is right and when it is wrong, and, in the Wharton experiments, people's confidence rose with an AI that was wrong half the time. Ask for its evidence, not its certainty.
- **Gell-Mann amnesia (the essay's term).** The agent looks brilliant in the area you do not know and clumsy in yours. Treat the first impression as a reason to check, not to trust.

## Accountability

"I'm responsible and accountable for what I build, not the agents." Surrendering agency makes you accountable without ownership. Every row of the sheet has a named person as owner; "the team" or "the agent" is not a name.

## When surrender is fine

The essay does not ban it: prototypes, throw-away work, sandboxes and low-cost tasks can be handed over entirely. The test is whether you decided it (class DELEGATE, written down) or drifted into it.
