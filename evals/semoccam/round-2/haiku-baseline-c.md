# Plan for moving the four-agent team to the new model

**Short answer:** The engineer is right that the prompts probably carry dead weight and that the new model may need fewer instructions. The proposal to delete all four files and the two rules is not supported by your numbers, and the savings are small compared with the tool definitions and hand-offs. Test each change against the new model before you make it.

## What the numbers say

| Agent | Own file | Fixed load per request* | Tools used / defined | Est. tokens for unused tools** |
|---|---|---|---|---|
| Orchestrator | 1,200 | 9,000 | 5 / 24 | 5,700 |
| Researcher | 1,500 | 9,300 | 6 / 24 | 5,400 |
| Coder | 2,200 | 10,000 | 14 / 24 | 3,000 |
| Reviewer | 900 | 8,700 | 4 / 24 | 6,000 |
| **Total** | **5,800** | **37,000** | | **20,100** |

\*Shared tools (7,200) + skills index (600) + own file. Each agent pays this on every request, which is 4–5% of the 200,000-token window.
\*\*Assumes the 7,200 tokens split evenly across 24 tools (about 300 each). Check your script for real per-tool sizes.

- **Instruction files:** 5,800 tokens in total, about 2.9% of the window. Deleting all four saves at most that.
- **Unused tool definitions:** about 20,100 tokens per cycle, several times the instruction files. Trimming each agent's tool list is the largest saving and carries less risk than cutting rules.
- **Deploy and .env lines:** about 70 tokens combined (40 + 30), roughly 0.035% of the window. Their cost is negligible, and the failures they prevent (an unapproved deploy, committed secrets) are not.
- **Hand-offs:** each free-form message is about 6,000 tokens, roughly 3% of the window, and the receiver reads it in full. Four hand-offs in one task add about 24,000 tokens before any agent does its own work. This is the bigger risk to the window, and nobody has checked these messages for accuracy.

## Is the engineer right?

- **Right:** the prompts probably contain redundancy and stale rules, and a newer model may not need some of them.
- **Wrong on the two named rules:** they are the cheapest and most important lines in the set. Removing them leaves a deploy and secret-handling control that depends entirely on the model obeying a prompt.
- **Wrong to delete all four:** the files hold the team's process and safety rules. Deleting them without measuring is an untested change to a live system. "The new model is much better" is also a claim nobody has measured yet.

## Agent by agent

**Orchestrator**
- **Keep:** "Ask the human before any deploy." Also enforce it outside the prompt: the deploy script should require an explicit approval token or step.
- **Keep:** "Run make test-local before reporting done," but change the orchestrator's job to checking the evidence (the test output) rather than repeating the instruction. The coder runs the test.
- **Fix:** the conflict with the researcher's length rules (see below).
- **Cut tools:** from 24 to the 5 it uses, with the rest available on request through deferred tool loading.
- **Test:** whether the file can shrink once the rules move into tooling.

**Researcher**
- **Fix the contradiction now, before any model change:** the orchestrator says "at most 3 lines," and the researcher's file says "NEVER summarise below 10 lines." Decide one length rule, or better, define the output format (claim, sources, confidence) and let length follow from it.
- **Keep:** "ALWAYS cite a source for every number," but enforce it with a check: every number in the output needs a source ID or URL that a script can find.
- **Test:** whether the 10-line rule causes padding on the new model.
- **Cut tools:** from 24 to about 6.

**Coder**
- **Keep, enforced outside the prompt:** "NEVER commit .env files or API keys." Use a pre-commit secret scanner and .gitignore. A one-line prompt rule can stay as a backup.
- **Keep:** "NEVER read the web." This is a security boundary (web content is untrusted input), not a style preference, so keep it unless you have a specific reason to change it.
- **Keep, enforced by the pipeline:** the make test-local requirement. Require the output in the hand-off.
- **Move:** the file is the largest (2,200 tokens). Move detailed process and style guidance into a repo document the agent reads on demand.
- **Cut tools:** from 24 to about 14.

**Reviewer**
- **Keep but define:** "Reject any change with no test." Add exceptions for docs and config changes, or you will get false rejections. Test the rule on examples of each type.
- **Add:** the reviewer re-runs the tests itself rather than trusting the coder's report.
- **Cut tools:** from 24 to its 4. This is the largest per-agent saving relative to its use (about 6,000 tokens).

## Hand-offs

Replace the free-form 6,000-token message with a short structured record, capped at roughly 800 tokens:

```
task_id, from, to
goal (one line)
status: done | blocked | needs-human
artifacts: file paths, commit SHA, test-output path
claims: [{text, evidence_or_source, receiver_verified: yes/no}]
open_questions
```

Prose belongs only in claims and open questions. Point to artifacts instead of re-describing them. The receiver checks any claim it relies on by reading the artifact or re-running the test. The orchestrator should not pass a researcher's number to the coder without its source ID.

Before changing the format, audit 40–50 current hand-offs. Mark each claim as correct, incorrect or unverifiable. That gives you the baseline error rate and shows whether the free-form messages are carrying errors downstream.

## How to check the plan before changing anything

1. **Measure the baseline.** Record input tokens per request and per task, turns per task, and the hand-off audit results above.
2. **Build a test set.** Use 50–100 real, anonymised tasks from your history, plus targeted cases for each rule: a task that tempts a deploy, a task with a staged .env, a change with no test, a researcher request for a number.
3. **Separate the model change from the prompt change.** Run the new model with the current prompts and files unchanged. This tells you whether the model is better before you touch anything.
4. **Enforce safety rules in tooling first.** Deploy approval, secret scanning and the test gate should not depend on the prompt before you remove any prompt text.
5. **Trim tools, then ablate rules one at a time.** Remove one rule or tool group, measure, and keep the removal only if success holds and violations don't rise.
6. **Read the results with the right statistics.**
   - A 10-point difference in success rate needs a few hundred tasks per arm to see reliably. Smaller differences need more.
   - For safety rules, zero violations in N trials gives an approximate 95% upper bound of 3/N. Showing a violation rate under 1% needs about 300 trials per rule.
7. **Roll out in stages.** Shadow-run the new configuration alongside the old one, then move one agent at a time, keeping a rollback path.

**Watch for over-compliance.** Newer models often follow capitalised rules like NEVER and ALWAYS more literally than older ones. A rule that was loosely followed before can now produce padding, refusals or over-cautious rejections. Check for this during the ablation.

**The vendor blog post** shows no data, describes a single agent with its own harness, and says nothing about a four-agent pipeline with deploy and secret-handling gates. Treat it as a hypothesis to test, not as evidence.

## Suggested order

1. Measure the baseline and audit the hand-offs.
2. Resolve the researcher length contradiction.
3. Build the test set and violation checks.
4. Run the new model with unchanged prompts.
5. Move the safety rules into tooling.
6. Trim each agent's tools.
7. Ablate the remaining instruction lines.
8. Introduce the structured hand-off format and re-run the audit.
9. Shadow-run, then roll out one agent at a time.

I worked only from the figures and lines in your message and have not inspected the instruction files or the token script. The per-tool average and the unused-tool estimates depend on that assumption, so confirm them against the real numbers first.
