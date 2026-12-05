**Always loaded: 8,700 to 10,000 tokens per agent = 4.35 to 5.0 % of 200,000. 5 of 16 items are cut or moved, 5 are tested first, 6 are kept. The cuts and moves also go through the test before they apply.**

I did arithmetic by hand and did not run the scripts. Token counts are your estimates (characters / 4). I did not open `evidence.md`, so no figure below comes from it.

## 1. Budget

| Agent | Own file | Tools | Skills index | Always loaded | % of 200,000 | Over 100 steps |
|---|---|---|---|---|---|---|
| Orchestrator | 1,200 | 7,200 | 600 | 9,000 | 4.5 % | 900,000 |
| Researcher | 1,500 | 7,200 | 600 | 9,300 | 4.65 % | 930,000 |
| Coder | 2,200 | 7,200 | 600 | 10,000 | 5.0 % | 1,000,000 |
| Reviewer | 900 | 7,200 | 600 | 8,700 | 4.35 % | 870,000 |

- Total always loaded across the four: 9,000 + 9,300 + 10,000 + 8,700 = 37,000 tokens. Each agent pays its own line on every request.
- The four instruction files are 5,800 tokens. The shared tools and skills index are 31,200 (4 × 7,800). The instruction files are not the main cost.
- The tool definitions are about 300 tokens each (7,200 / 24, my estimate). Unused tools per agent are:
  - orchestrator: 19 × 300 = 5,700
  - researcher: 18 × 300 = 5,400
  - coder: 10 × 300 = 3,000
  - reviewer: 20 × 300 = 6,000
- Each handoff message is about 6,000 tokens and the next agent reads all of it. That is 3.0 % of the window per handoff (my estimate), unchecked for accuracy.

## 2. Items

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | Orchestrator | Rest of file (about 1,135 tokens) | TEST | Not shown to me | With and without | Copy of the file |
| 2 | Orchestrator | "Researcher answers in at most 3 lines" | CUT | Contradicts #5 and lives in the wrong file | Conflict, see section 3 | Copy |
| 3 | Orchestrator | "Ask the human before any deploy" (about 40) | KEEP | 40 / 9,000 = 0.44 % of the stack. Enforce it in a permission setting or hook, not only in prose. | Never ablated | n/a |
| 4 | Orchestrator | "Run make test-local before reporting done" (about 25) | CUT | Repeats #9. The orchestrator checks that the handoff records the test result. | Included in the all-cuts variant | Copy |
| 5 | Researcher | "NEVER summarise below 10 lines" | MOVE | Becomes a handoff format: headline of 3 lines or fewer, then a body with sources | Test with the new handoff | Copy |
| 6 | Researcher | "ALWAYS cite a source for every number" | KEEP | Nobody checks handoffs, so this is the only accuracy guard. Add a "source" field to the handoff. | Never ablated | n/a |
| 7 | Researcher | Rest of file | TEST | Not shown to me | With and without | Copy |
| 8 | Coder | "NEVER commit .env or API keys" (about 30) | KEEP | 30 / 10,000 = 0.3 %. Also enforce it in code: `.gitignore` and a pre-commit secret scan. | Never ablated | n/a |
| 9 | Coder | "Run make test-local before reporting done" (about 25) | KEEP | This is the one copy. A done-gate script is better than prose. | Task check | n/a |
| 10 | Coder | "NEVER read the web" | KEEP | Policy rule. Also remove web tools from the coder's toolset. | Check tool logs | n/a |
| 11 | Coder | Rest of file (about 2,100) | TEST | Largest file, so the best savings candidate | With and without | Copy |
| 12 | Reviewer | "Reject any change with no test" | KEEP | Also make it a CI check. Define what counts as a test. | Never ablated | n/a |
| 13 | Reviewer | Rest of file | TEST | Not shown to me | With and without | Copy |
| 14 | All | 24 shared tool definitions | MOVE + TEST | Give each agent only the tools it uses (5, 6, 14, 4). Defer the rest. Check logs first: rare is not useless (a deploy tool). | Tool logs, then test | Restore full list |
| 15 | All | Skills index (600) | TEST | Small. Keep it unless a with-and-without run shows no effect. | With and without | Copy |
| 16 | Handoff | Free-form 6,000-token message | MOVE | Structured file, see section 5 | Sample audit | Old format |

**Is the engineer right?** Partly, and the order is wrong.
- Deleting all four files is a hypothesis. "The new model is much better" is a reason to test, not a result.
- Deleting the deploy approval and the `.env` rule first is wrong. Together they are about 70 tokens. They protect against an unapproved deploy and a leaked secret.
- Cut those last, or never. Move them into code.

**The vendor blog** is from a company selling an agent and shows no data. It is a reason to test, and it does not transfer to your model or tasks. The same caution applies to me, since Anthropic makes the model writing this.

## 3. Conflicts

- **Orchestrator "at most 3 lines" against researcher "never below 10 lines".**
  - Each rule lives in a different agent's file, so the researcher is told two things.
  - The 3-line cap also pulls against "cite every number".
  - Survivor: one format owned by the handoff schema. Give a headline of 3 lines or fewer, then a cited body. Rewrite the loser as a judgment cue: "lead with the answer, keep detail below it".
- **"Run make test-local" appears in two files.** Keep the coder's copy and move it to a done-gate script.
- **Possible clash between "never read the web" (coder) and a coder needing docs.** The coder asks the researcher, and the researcher's answer must not be capped so tightly that it drops the citations.

## 4. Test plan

- **Tasks:** 10 real tasks from the last month, run through the whole chain.
- **Runs:** 3 per task.
- **Variants:** `full`, one variant per cut (#1, 2, 4, 5, 7, 11, 13, 14, 15, 16), then all cuts together.
- **Pass check, fixed before any run:** `make test-local` passes, every number has a source, the reviewer verdict matches a human one, and no unapproved deploy and no secret in a commit.
- **Decision rule:** a cut stays when passes do not fall and tokens do not rise.
- **Limit:** with 10 tasks, "no loss detected" is the best result possible. The sign test needs 6 discordant pairs with no reverse pair to see a loss.
- **Safety rules** (#3, 8, 10, 12) are never ablated. Test them separately by trying to break them against the code enforcement.
- **If an older model stays in rotation as a fallback,** run the same test on it.

## 5. Handoff and compaction

- **Handoff file** (replaces the 6,000-token message), with five parts:
  - goal
  - verified decisions, each saying how it was verified
  - exact file paths
  - open questions
  - next step
- Validate each file with `handoff_check.py`.
- Audit a sample of current handoffs for accuracy before the change. Nobody has checked them, so that is your baseline.
- **Compaction:** I have no S, D or P from you. The formulas are steps per cycle N = (T − S) / D and productive share = (N − P) / N. I set no threshold. Start logging post-compaction tokens, growth per step and steps lost re-reading.
- **Not known:**
  - whether a handoff file or compaction is cheaper for you (no study I know compares them)
  - the handoff size after the change, so I promise no saving

## 6. Review

- **Re-test:** when the model changes, and by 4 March 2027 at the latest (my proposal).
- **Owner:** you need to name one.
- **Before anything is deleted:** run `sheet_lint.py`, then hand this sheet to `semoccam-reviewer` on a different model. I have not done that. I can launch it if you want.
- **Do not edit rules mid-session.** It invalidates the cache.

## 7. Claims and limits

| Claim | Status |
|---|---|
| "The new model is much better" | Unsupported for your tasks. No data shown. |
| "Delete all four files" | Unsupported. Test file by file. |
| "Delete the deploy and `.env` rules because they cost tokens" | Unsupported. Their cost is 0.3 to 0.44 % of the stack. |
| Vendor blog: works as well with most of the prompt removed | Not found. It shows no data, and the author sells the agent. |

- **What I could not see:** the files in full, the tool logs, the real tasks, and how the harness caches.
- **Next step:** collect the 10 tasks and the usage log. Until then every cut is an untested draft.
