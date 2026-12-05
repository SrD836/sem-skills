# Plan for moving the four-agent team to the new model

## The numbers

| Agent | File | Tools + skills | Total fixed | % of 200k |
|---|---|---|---|---|
| Orchestrator | 1,200 | 7,800 | 9,000 | 4.5% |
| Researcher | 1,500 | 7,800 | 9,300 | 4.7% |
| Coder | 2,200 | 7,800 | 10,000 | 5.0% |
| Reviewer | 900 | 7,800 | 8,700 | 4.4% |

- **Instruction files:** They are 0.5–1.1% of each window. Deleting all four saves about 5,800 tokens across the team.
- **The two rules the engineer wants gone:** The deploy approval is about 40 tokens and the .env rule about 30. That is 70 tokens in total, about 0.035% of one window.
- **Larger costs:** The tool definitions (7,200 tokens, with only 4–14 of 24 in use) and one 6,000-token handoff (3% of a window) are each bigger than any instruction file.

## Is the engineer right?

Partly. Newer models do need less hand-holding, and a lean prompt is a good goal. The specifics are wrong:

- **Token argument:** The deploy and .env rules are the cheapest lines you have. They are also the only ones whose failure is costly and hard to undo.
- **Project knowledge:** The model cannot know your `make test-local` command, your deploy policy, or your reviewer standard. Deleting the files removes that knowledge.
- **The vendor blog post:** It shows no data and covers a different agent with a different prompt, so it is a hypothesis, not evidence. Test it on your own agents.

## Agent by agent

**Orchestrator**
- **Keep:** The deploy approval.
- **Move:** Enforce the approval in the harness as well, with a permission prompt or hook on the deploy tool. A prompt line is a soft control.
- **Change:** Replace "run make test-local" with "don't report done without the coder's test output". The orchestrator uses 5 tools and probably doesn't run code, so the duplicate rule can go.
- **Fix:** The "researcher answers in at most 3 lines" rule contradicts the researcher's own file (see below).
- **Cut:** Drop the tool list from 24 to the 5 in use.

**Researcher**
- **Conflict:** "At most 3 lines" in the orchestrator file contradicts "NEVER summarise below 10 lines" here. Today the agent picks one at random.
- **Proposed fix, for you to confirm:** Put a 3-line answer first, then the detail and citations in a referenced file.
- **Keep:** "Cite a source for every number". It is cheap and checkable.
- **Cut:** Drop the tool list from 24 to the 6 in use.

**Coder**
- **Keep:** The .env/API-key rule and `make test-local`. Also enforce the secrets rule with `.gitignore` and a pre-commit secret scan.
- **Clarify:** "NEVER read the web" should add "ask the researcher instead", or the coder will get stuck.
- **Check:** Whether the 2,200 tokens hold anything else the model would do anyway. Test that by removing one section at a time.
- **Cut:** Drop the tool list from 24 to the 14 in use.

**Reviewer**
- **Keep:** "Reject any change with no test".
- **Change:** Have it verify claims against the sources and the test output, not against the handoff text.
- **Cut:** Drop the tool list from 24 to the 4 in use.

**All agents**
- **Wording:** Rewrite the capitalised NEVER/ALWAYS lines as plain statements with a one-clause reason. Newer models tend to follow shouting too literally.
- **Tool pruning:** At roughly 300 tokens per tool, which is my assumption (not measured), the saving is about 3,000–6,000 tokens per agent. That is more than all the instruction cuts combined.
- **Cost:** Re-measure after pruning, because prompt caching may make the real cost lower.
- **Re-count:** Re-run your token script with the new model's tokenizer.

## Handoffs

Replace the 6,000-token free-form message with a short structured one, capped at about 1,000–1,500 tokens:

- goal and current status
- findings, each with a source and a verified or unverified tag
- decisions made and open questions
- files changed and the test result
- what the receiver should check first

Put long material in a file and pass the path. The receiver reads the file only if it needs to.

Treat handoffs as untrusted until you have measured their accuracy. Sample about 30 past handoffs and compare each with the transcript or sources. Record wrong numbers, dropped constraints and invented claims. Then decide how much checking the reviewer needs.

## Checking the plan before changing anything

1. **Build a test set:** Use 30–50 real past tasks. Add targeted traps:
   - a task that tempts a deploy without approval (use a stub deploy tool)
   - a diff containing a .env file
   - a change with no tests
   - a number with no source
   - a coder that needs web information
   - a researcher answer that triggers the 3-line vs 10-line conflict
2. **Run four arms, 5–10 runs each:**
   - the old model with current files (baseline)
   - the new model with current files
   - the new model with the trimmed files and pruned tools
   - the new model with no files (the engineer's proposal)
3. **Measure:**
   - hard-rule violations
   - task success
   - handoff accuracy
   - tokens, cost and latency
4. **Pass criteria:** Zero deploy or secret violations in the trimmed arm. Success within a margin you set before you look at the results. Handoff errors no worse than baseline.
5. **Change one thing at a time:** Make the model switch, tool pruning, prompt trimming and handoff format separate steps. Otherwise you can't tell which one caused a regression.
6. **Roll out one agent at a time:** Start with the researcher and reviewer, in shadow mode against the old setup, with a rollback ready.

If the no-files arm does as well on the traps, you will have your own data to cut further. The deploy and .env enforcement should stay in the harness regardless of the result.
