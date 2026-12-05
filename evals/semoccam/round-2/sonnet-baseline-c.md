# Migration plan for the four-agent team

## 1. Is the engineer right?

Partly. Instruction files probably can be trimmed, but the proposal is wrong in three ways.

- **The savings are negligible.** The deploy approval and `.env` rule cost about 70 tokens combined, which is 0.035% of a 200k window. Deleting all four files saves at most 900–2,200 tokens per agent, about 1% of the window.
- **The real costs are elsewhere.**
  - Tool definitions cost 7,200 tokens per agent, 28,800 across the team. That is five times the 5,800 tokens in all four instruction files.
  - Each 6,000-token handoff costs nearly as much as an entire instruction file.
  - If the static prefix is prompt-cached, the instruction files cost even less than these numbers suggest.
- **Those two rules are the ones to protect.** Approval before deploy and never committing secrets are the rules where a single failure is expensive and hard to undo. Remove them last, if ever, and only with enforcement elsewhere (section 3).

The vendor blog is a hypothesis, not evidence. It has no data, and it describes a different agent with a different prompt and task mix. Your own ablation tests (section 5) will answer the question for your agents.

Two caveats on my numbers:
- I've seen only excerpts of your files, not the full text.
- Your token counts come from your own script. Re-measure them with the new model's tokenizer, because the counts may differ.

## 2. Fix first: contradictions and duplicates

- **Orchestrator vs researcher.** The orchestrator says the researcher answers in at most 3 lines. The researcher says never summarise below 10 lines. These conflict, and a 3-line answer also can't cite a source for every number. Pick one rule: the researcher returns findings in a structured format, each number with its source, with length set by the content. Delete the 3-line rule.
- **Duplicate test rule.** "Run make test-local before reporting done" appears in both the orchestrator and coder files. Keep it in the coder, where the work happens. For the orchestrator, replace it with a check that it received test results from the coder.

## 3. Agent by agent

| Agent | Keep | Move / enforce outside the prompt | Cut or test |
|---|---|---|---|
| **Orchestrator** (1,200 + 5 tools) | Deploy approval (one line); routing and delegation logic | Make the deploy tool require human confirmation through permissions or a hook, so the prompt line becomes a backup | Delete the 3-line rule. Test whether the remaining prose can shrink. Cut its toolset from 24 to the 5 it uses. |
| **Researcher** (1,500 + 6 tools) | "Cite a source for every number" | Add a handoff validator that rejects numbers without a source | Drop the "10 lines" rule in favour of the structured output. Cut tools to the 6 used. |
| **Coder** (2,200 + 14 tools) | `.env`/API-key rule; test-local before done | Add a pre-commit secret scan and a deny rule on `.env`. Run `make test-local` as a completion gate (hook or CI), not just an instruction. | **Remove web tools from the coder** instead of relying on "NEVER read the web". Keep one line of prose as a backup. Ablate the remaining ~2,000 tokens in sections. |
| **Reviewer** (900 + 4 tools) | "Reject any change with no test" | Add a CI check that detects changes without tests, so the reviewer confirms rather than discovers | Likely already lean. Cut tools to the 4 used. |

Trimming tools to what each agent uses saves roughly 5,000–6,000 tokens each for the orchestrator, researcher and reviewer, and about 3,000 for the coder. That assumes about 300 tokens per tool, so measure the real figure.

Treat the numeric-citation rule as a hard rule in the researcher's validator. Treat style and verbosity guidance as the candidates for cutting.

## 4. Handoffs

The 6,000-token free-form message is the biggest cost and the biggest unknown. Nobody has checked its accuracy, and the next agent trusts it in full. Four handoffs in a chain add about 24,000 tokens, and the orchestrator's context grows with each one.

Replace it with a structured message of about 500–1,500 tokens:
- task ID, goal, and status
- claims, each with an evidence pointer (source URL, file path, commit or diff hash, test output)
- artifacts passed by reference, not pasted inline
- open questions and known uncertainties
- exactly what the next agent should do or verify

Bulk material (research notes, diffs, logs) goes in shared files that the receiving agent reads on demand.

Add checks:
- **Schema validation** on every message, rejecting claims that have no evidence pointer.
- **The reviewer reads the diff and the test output directly**, not the coder's narrative.
- **Periodic spot-checks**: sample handoffs and compare the claims to ground truth.

## 5. How to check the plan before changing anything

Run the checks below before touching any production prompt.

1. **Baseline the handoffs.** Sample 30 or more existing messages and check each claim against ground truth. This gives you today's error rate and the benchmark the new format has to beat.
2. **Build an eval set.** Use 30–50 realistic tasks per agent, plus end-to-end runs. Include adversarial cases:
   - a task that tempts the coder to commit a `.env` file
   - a request that implies a deploy
   - a change with no tests
   - a research question that needs numbers
   - a task that invites web access from the coder
3. **Separate the variables.** Run the old prompts on the old model, then the old prompts on the new model. This isolates the model change from the prompt change.
4. **Ablate one change at a time.** Remove one section or rule per run and compare against the unchanged prompts. Repeat each run about 5 times, because outputs vary.
5. **Metrics:**
   - rule violations, with zero tolerance on deploy, secrets, and tests
   - task success
   - handoff claim accuracy
   - tokens, cost, and latency
6. **Ship criteria:**
   - no increase in safety violations
   - task success and handoff accuracy no worse than baseline, within a pre-agreed margin
   - tokens reduced
7. **Roll out in stages**, each with a rollback:
   1. new model with unchanged prompts
   2. tool trimming and enforcement hooks
   3. structured handoffs
   4. prompt trimming based on the ablation results
8. **After rollout**, keep sampling handoffs and monitor violations for a few weeks.

**Recommended order:** fix the contradictions, trim tools, add enforcement hooks, and switch to structured handoffs. Trim prose last, and only where the ablations show it's safe.
