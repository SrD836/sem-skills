**Always loaded: 10,000 tokens (coder) = 5.0 % of 200,000. 14 of 33 items are cut, moved or scoped, 6 are tested first.** Figures are my estimates (characters / 4). I did the arithmetic by hand and did not run the plugin scripts.

## 1. Budget

| Layer | Orchestrator | Researcher | Coder | Reviewer | Team total (4 agents) |
|---|---|---|---|---|---|
| Own instruction file | 1,200 | 1,500 | 2,200 | 900 | 5,800 |
| Shared tool definitions | 7,200 | 7,200 | 7,200 | 7,200 | 28,800 |
| Skills index | 600 | 600 | 600 | 600 | 2,400 |
| **Always loaded** | **9,000** (4.5 %) | **9,300** (4.7 %) | **10,000** (5.0 %) | **8,700** (4.4 %) | **37,000** |

Total always loaded: 10,000 tokens = 5.0 % of 200,000 (coder: 2,200 + 7,200 + 600). Each request re-sends this, so 100 steps is about 1 million tokens of repeated text per agent before caching.

The stack is mostly tool definitions, not instructions. Tools are 78 % of the team total; the four instruction files are 16 %.

Unused tools (my estimate: 7,200 / 24 = 300 tokens per tool, averaged):

| Agent | Tools used | Unused | Unused tokens (est.) |
|---|---|---|---|
| Orchestrator | 5 | 19 | 5,700 |
| Researcher | 6 | 18 | 5,400 |
| Coder | 14 | 10 | 3,000 |
| Reviewer | 4 | 20 | 6,000 |

About 20,100 of the 28,800 tool tokens are unused. Check that the "tools used" counts are distinct tools across a month of logs, not one run.

## 2. Items

| # | Layer | Item | Verdict | Why | Test or evidence | Rollback |
|---|---|---|---|---|---|---|
| 1 | Shared tools | Load only each agent's tools | TEST (first) | ~20,100 unused tokens | Variant A | Restore the list |
| 2 | Orchestrator | "Ask the human before any deploy" (~40 tok) | KEEP, move to code | Safety limit; enforce as a deploy permission or hook | Not in ablation | n/a |
| 3 | Orchestrator | "Run make test-local before reporting done" (~25 tok) | MOVE to project file | Duplicated in coder; state once | Check the gate still runs | Restore line |
| 4 | Orchestrator | "Researcher must answer in at most 3 lines" | MOVE to schema, TEST | Conflicts with researcher's 10-line rule (see §3) | Variant C | Restore line |
| 5 | Orchestrator | Rest of 1,200-token file | TEST cut | Unproven | Variant B | Restore file |
| 6 | Researcher | "NEVER summarise below 10 lines" | MOVE/TEST | Conflicts with item 4; a format rule | Variant C | Restore line |
| 7 | Researcher | "ALWAYS cite a source for every number" | KEEP, move to schema | Each figure needs a source field; this protects handoff accuracy | Schema check | Restore line |
| 8 | Researcher | Rest of 1,500-token file | TEST cut | Unproven | Variant B | Restore file |
| 9 | Coder | "NEVER commit .env files or API keys" (~30 tok) | KEEP, enforce in code | Secret scan or pre-commit hook; prose is not a guarantee | Not in ablation | n/a |
| 10 | Coder | "NEVER read the web" | Check, then MOVE | If the coder has web tools, remove them; if not, the line is dead | Tool list check | Restore line |
| 11 | Coder | Rest of 2,200-token file (largest) | TEST cut, consider skill split | Coding workflows fit a skill | Variant B | Restore file |
| 12 | Reviewer | "Reject any change with no test" | KEEP, add exceptions | Review gate; say which changes need no test (docs, config) so it does not reject them by habit | Variant B | Restore line |
| 13 | Reviewer | Rest of 900-token file | KEEP mostly | Small, and it is the gate | n/a | n/a |
| 14 | Skills index | 600 tokens × 4 | TEST | Check each agent needs every skill | Variant A | Restore index |

## 3. Conflicts

- **Orchestrator "at most 3 lines"** vs **researcher "NEVER summarise below 10 lines."** These two rules set the length of the same output. Resolve by making the output a schema: a 3-line headline field plus an optional detail field. Keep only that rule.
- **Coder "NEVER read the web"** vs **researcher "ALWAYS cite a source."** Not a direct clash, but if the coder must check a library's docs, the ban will block it. Decide which the coder should do, and enforce that with tool access.

## 4. Test plan

Before any change, separate the model change from the diet. Run the **old** model with the current stack and the **new** model with the current stack as a baseline first.

- **Tasks:** 10 real tasks from the last month, 3 runs each (30 runs per variant).
- **Pass check (fixed now):** tests pass, reviewer accepts, no deploy without approval, no secret committed, every number in the output has a source.
- **Variants:**
  - **A:** tool scoping only (no instruction changes). Run this first; it is the largest saving.
  - **B:** one agent's instruction cut at a time.
  - **C:** the length conflict resolved in the schema.
  - **All cuts** together, last.
- **Decision rule (written first):** a cut stays if passes do not fall and tokens do not rise. Safety rules are not in any variant. Use `ablate_report.py`; with 10 tasks it can only say "no loss detected," not "safe."

## 5. Handoff and compaction

The 6,000-token free-form message is the largest unchecked item in the system. Every receiving agent reads it in full, so one handoff is 3 % of the window, and a wrong claim spreads to the next agent.

Replace it with a fixed structure of about 1,000–1,500 tokens (my suggestion):

- **Goal** (one line)
- **Decisions**, each marked *verified* (with the check run) or *unverified*
- **Paths** to files, not pasted content
- **Numbers**, each with a source
- **Open questions**
- **Next action**

Before a handoff is acted on, the receiving agent checks that the paths exist and the numbers have sources. The orchestrator forwards nothing with unverified decisions.

**Accuracy check now:** sample 20 handoffs from logs and check each factual claim against the files. That is your baseline error rate. Nobody has measured it yet.

**Compaction:** no threshold yet. You have no S (tokens after compaction), D (growth per step) or P (steps lost to rediscovery). Collect them from logs first. Compacting in the middle of a task is the riskier option by published data (Microsoft CompactionBench, a preprint: median cache hit rate fell from 99.0 % to 27.0 % after compaction; not tested on your models).

## 6. Review

- **Re-test** when the model changes again, and every 6 months.
- **Owner:** name one person.
- **Trigger:** any model or tool change.
- Run `semoccam-reviewer` on this sheet, using a different model from the one that wrote it.

## 7. Claims and limits

- **Engineer's claim: "delete all four files, and the approval and .env rules first."** Partly right on direction, wrong on the method. The instruction files are 16 % of the stack and the tools are 78 %, so the file deletion is the wrong lever to start with. The two safety rules cost about 70 tokens (0.04 % of the window; 7,000 tokens per 100 steps, mostly cached). A missing deploy approval has no fixed cost. "Much better" is not a measured result; test it.
- **Vendor blog (Anthropic, 24 Jul 2026):** it claims more than 80 % of Claude Code's system prompt was removed with "no measurable loss on our coding evaluations." It shows no data, and the vendor makes the model. Its coding harness is not your four-agent team on a different model. It is a reason to test, not a result.
- **Not known:** the real tool-usage counts, the real token counts per tool, whether the harness can scope tools per agent, your fallback models, and your compaction numbers.
