# The same method for a system of agents

When several agents plan, write, review and merge, cognitive surrender can sit between the agents: a model reviews a model, and nobody has formed a view. This file says where the human goes and what must not depend on a model's word. It is a design aid from one essay and common engineering practice; none of the placements has been tested in trials.

## Map the checkpoints

For each stage of the pipeline, write who decides and what evidence they see.

| Stage | Who decides | Evidence that must be outside the model |
|---|---|---|
| What to build (the spec) | A human | A short written spec you can read in two minutes |
| Writing the change | The agent | Tests the writer did not author; a style guide from your code |
| Review | A different model, different instructions (and a deterministic check) | Held-out tests, type check, schema, replay or shadow run |
| Merge | A human for high-risk changes, a rule for the rest | The sample drawn by `review_sample.py`; the revert rate (see below) |
| Deploy and watch | A human reads the metric | A dashboard or log count the agent does not produce |
| Irreversible action (delete, pay, send, rotate a key) | A human, always | The exact diff or command, shown before it runs |

## Rules

1. **A reviewer agent is not a human.** Put it on another model and give it different instructions from the writer; do not let it see the writer's reasoning. Even so, it can share the writer's blind spots. It reduces risk; it does not replace the sample.
2. **A check the agent can edit is not a check.** Tests, schemas and golden files live where the agent has read access and no write access, or are re-run from a clean copy.
3. **Sample by risk, on purpose.** Use `review_sample.py` with a seed and write the rates down. Reading "a few" is not a rule. For systems that matter the essay says to spend your own time: raise the rates for those classes.
4. **Count what goes wrong.** Revert rate = changes reverted within N days / changes merged (your data; N is yours). If it rises, move the classes toward Drive. If it is flat and the sample finds nothing, the rates may come down, with a dated review.
5. **Stop-and-ask list for the orchestrator.** Write the list of actions the agents must not take without a human: anything irreversible, anything touching money, credentials, production data or other people's accounts, any change to the checks themselves.
6. **Do not auto-approve the approvals.** If the supervising human's approvals are mostly one-word, run `rubber_stamp.py` on that human's own session and treat an alarm as a fault in the design: there is too much to review or too little to check against.
7. **Read the logs with your own eyes.** Keep one log view that a person can read in ten minutes and that the agents do not summarise.
8. **Named owners.** Every agent, job and check has a person, not a team (see `sembosun` for keeping the system itself maintained).

## Sizing the human part

Use `triage.py` on the backlog with hours and `--capacity` set to the hours people really have to read, drive and do by hand. If the result is over 100 %, the pipeline asks for more human judgement than exists: reduce the work, slow the merge rate or accept more gates on purpose and write that decision down. The essay's point stands: agents can drive the time to build toward zero, and comprehension has not moved much.

## Inputs for the reviewer subagent

`semmetis-reviewer` takes the delegation sheet, the change list and any session log. It runs `gate_check.py`, recomputes the numbers and reports problems. It never rewrites the sheet and should run on a model different from the one that wrote it.
