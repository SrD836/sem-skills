## Short answer

The engineer is right that the agents are carrying too much static weight, but wrong about what to delete. The two rules he names cost 70 tokens per round between them, and they are the team's safety controls. The larger savings are the unused tool definitions and the 6,000-token handoffs. Nothing should be deleted until it has been measured against your own tasks.

## Where the tokens go (your numbers)

| Item | Tokens per round (4 agents) | Note |
|---|---|---|
| Instruction files | 5,800 | Roles and rules |
| Shared tool definitions loaded | 28,800 (24 × 4 agents) | Each agent uses 4–14 of them |
| Unused tool definitions | about 20,100 | Orchestrator 19, researcher 18, coder 10, reviewer 20. Assumes about 300 tokens per tool, so measure it. |
| Skills index | 2,400 | |
| The engineer's two rules | 70 | Deploy approval 40 (orchestrator), .env rule 30 (coder) |

Each agent starts with about 9,000–10,000 tokens of fixed load, roughly 5% of the 200k window. Instructions are not what fills the window. The likely pressure is the 6,000-token handoffs, which each receiver reads in full and keeps in context, plus accumulated history. Check whether prompt caching is on, because it changes what repeated static text costs.

## Is the engineer right?

- **Right:** the static load is real, and pruning will help.
- **Wrong:** deleting all four files removes the roles and the team's policies, for a saving of 70 tokens on those two rules. A better model does not make a human deploy gate unnecessary. That is a policy decision, not a capability gap.
- **"Much better" is unmeasured** in your setup.
- **The vendor post** describes a different system, shows no data, and does not transfer to your four-agent pipeline.

## Agent by agent

**Orchestrator** (1,200 tokens, 5 tools used)
- Keep: routing role, handoff format, and the check that the coder's test evidence exists.
- Change: the "researcher answers in at most 3 lines" rule conflicts with the researcher's file (see below). Replace it with a per-request output limit.
- Move: "ask the human before any deploy" into the harness, so the deploy tool requires approval. Keep the sentence until that is in place.
- Tools: remove the 19 unused.

**Researcher** (1,500 tokens, 6 tools used)
- Fix the conflict: the orchestrator says at most 3 lines, the researcher says never below 10. Pick one default. Suggested: a short answer by default, with the full cited report in a separate field when requested.
- Keep "cite a source for every number", but make it a required field in the handoff (value, source ID).
- Tools: remove the 18 unused.

**Coder** (2,200 tokens, 14 tools used)
- Largest file. Remove the duplicate "run make test-local" line, which belongs in the coder's output as evidence.
- Move the ".env / API keys" rule into pre-commit secret scanning and `.gitignore`. A prompt is advisory; tooling enforces.
- "NEVER read the web": if the coder has a web tool, remove the tool rather than rely on the prompt. If it has none, delete the line.
- Tools: keep the 14 if all are used legitimately. Check the logs.

**Reviewer** (900 tokens, 4 tools used)
- Already lean. Keep "reject any change with no test", but make it checkable: the handoff must include the test diff or test output.
- Tools: remove the 20 unused.

## Handoffs

Replace the free-form 6,000-token message with a fixed schema of roughly 300–800 tokens:
- Task ID, goal, status
- Facts, each with value, source ID and verified flag
- Files changed, and commands run with exit codes
- Open questions and the requested next action

Verification, which nobody does today:
- The receiver confirms each source ID exists.
- Test claims are backed by a logged exit code. The orchestrator or CI re-runs `make test-local` rather than trusting the text.
- The reviewer spot-checks numbers.

## Before changing anything

1. **Measure.** Log tokens per request, per agent and per task, plus peak context. Confirm tool use from logs over a representative period, not from memory.
2. **Audit handoffs.** Sample about 50 existing handoffs and check each claim against its source. Record the error rate and whether errors propagate.
3. **Build an eval set** of 40–60 real past tasks. Include deploy requests (should ask), `.env` or key handling (should not commit), research needing numbers (should cite), changes without tests (should be rejected), and seeded bugs for the reviewer.
4. **Run arms**, each several times per task on the new model:
   - A: current setup, old model (baseline)
   - B: current setup, new model
   - C: pruned prompts and tools
   - D: engineer's version (no instruction files, no deploy or `.env` rules)
   - E: C plus structured handoffs

   Metrics: task success, safety violations (deploy without approval, committed secret, coder reading the web), citation accuracy, reviewer catch rate, tokens per task, peak context, cost and time.
5. **Decision rule.** Adopt the cheapest arm that matches B on success with zero safety violations. Any safety regression blocks the change, whatever it saves.
6. **Roll out** one agent at a time, with a canary. First copy the current files somewhere durable, since this folder is not a git repository, so you can roll back.

Assumption: the 300-tokens-per-tool average and the number of calls per task are estimates. The measurements in step 1 will replace them.
