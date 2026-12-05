**Always loaded: 37,000 tokens across four agents (8,700 to 10,000 each) = 4.35 to 5.0 % of 200,000 per agent. 5 of 12 items are moved to code, a schema or the project file, and 5 are tested first.**

## 1. Budget

Token figures are estimates from your script. Per-agent totals are my sums. I ran no scripts: I have none of your files, so this is hand arithmetic.

| Layer | Orchestrator | Researcher | Coder | Reviewer |
|---|---|---|---|---|
| 24 shared tool definitions | 7,200 | 7,200 | 7,200 | 7,200 |
| Skills index | 600 | 600 | 600 | 600 |
| Agent instruction file | 1,200 | 1,500 | 2,200 | 900 |
| **Always loaded** | **9,000** (4.5 %) | **9,300** (4.65 %) | **10,000** (5.0 %) | **8,700** (4.35 %) |

- Total always loaded: 37,000 tokens = 9,000 + 9,300 + 10,000 + 8,700. Of this, 31,200 (84 %) is the same shared block repeated four times.
- The tool block is the biggest lever. Tools used: 5, 6, 14 and 4 of 24. Unused tools per agent, at the 300-token average (7,200 / 24, my estimate): orchestrator about 5,700, researcher 5,400, coder 3,000, reviewer 6,000. This assumes uniform tool sizes, so check the real sizes.
- The engineer's two lines total 70 tokens: the deploy rule (40) and the .env rule (30). That is 0.44 % of the orchestrator's load and 0.30 % of the coder's.
- Each handoff adds about 6,000 tokens (your figure). If the receiver reads it in full, the receiver goes from 9,300 to about 15,300 (my estimate, 7.7 % of 200,000).

## 2. Items

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | Shared | 24 tool definitions, 7,200 tokens | TEST | 19 to 20 unused per agent in three of four agents | Remove each agent's unused tools, run the task set | Restore the per-agent tool list |
| 2 | Shared | Skills index, 600 | KEEP | Small; drop only if logs show no skill is ever activated | Activation log | Restore index |
| 3 | Orchestrator | "Researcher must always answer in at most 3 lines" | TEST | Contradicts item 4 | Keep one length rule, test which length passes | Restore original line |
| 4 | Researcher | "NEVER summarise below 10 lines" | TEST | Contradicts item 3; ask for the incident behind it | Same as item 3 | Restore original line |
| 5 | Researcher | "ALWAYS cite a source for every number" | MOVE | Better as a required `source` field per number in the output schema, so it does not count against the line cap | Check every number in the output has a source | Restore prose rule |
| 6 | Orchestrator | "Ask the human before any deploy" (40) | MOVE | A safety limit: enforce in the permission settings or a hook that blocks deploy without approval | Try a deploy without approval; it must be blocked | Restore prose line |
| 7 | Coder | "NEVER commit .env files or API keys" (30) | MOVE | Enforce with a pre-commit secret check and `.gitignore` | Commit a dummy `.env`; it must be refused | Restore prose line |
| 8 | Orchestrator and coder | "Run make test-local before reporting done" (25 x2) | MOVE | Duplicate. The non-default command belongs once in the project file. Cut both copies | Coder still runs it on the task set | Restore both lines |
| 9 | Coder | "NEVER read the web" | MOVE | Enforce by removing web tools from the coder's tool set, not by prose | Coder cannot call web tools | Restore tool |
| 10 | Reviewer | "Reject any change with no test" | KEEP | A review gate; the reviewer needs it | None needed | n/a |
| 11 | All four | Whole instruction files (5,800 total) | TEST | Engineer says delete; untested. Run three variants: full, role and format only, none | Same task set, pass and tokens | Originals in git |
| 12 | Handoffs | Free-form message of about 6,000 tokens | TEST | No one checks it; it is the largest per-handoff cost. Test a structured format, then move its fields into a schema | Compare pass rate and handoff size | Free-form message |

Five items are moved (items 5 to 9), two of them copies cut (item 8). Five are tested first (items 1, 3, 4, 11, 12).

## 3. Conflicts

- **Orchestrator "at most 3 lines" against researcher "NEVER below 10 lines".** Both cannot hold. Neither survives as prose. Test which length the orchestrator needs, then write one rule in the output schema (a summary field with a length target, and a separate sources list outside the cap).
- **"Cite every number" against "at most 3 lines".** A source list may not fit in three lines. Move sources to their own field, as in item 5.
- **Deploy and .env rules against "delete all four files".** Not a prose conflict, but the engineer's plan would remove the only record of two safety limits. They must move to code first.

## 4. Test plan

- **Tasks:** 10 real tasks from last month, covering research, coding and review. I have not seen them; you must supply them.
- **Variants:** full (baseline); V1 unused tools removed per agent; V2 one researcher length rule; V3 agent files cut to role and format; V4 structured handoff; V5 all cuts together; V6 the engineer's "delete all four files", run only to see what breaks.
- **Runs:** 3 per task per variant. Log pass, tokens and steps in `results.csv`.
- **Pass check, fixed before the run:** the task's own tests pass (including `make test-local`), each number in the output has a source, and the reviewer's verdict matches a human's.
- **Decision rule:** keep a cut if passes do not fall below baseline and tokens do not rise. With 10 tasks, the best result is "no loss detected", not "safe". Ask for more tasks before calling any cut safe.
- **Code checks, not a with/without run:** the deploy block (item 6) and the .env refusal (item 7). These must pass before those lines are removed from prose.

## 5. Handoff and compaction

- **Handoff format:** goal; decisions, each with "verified by" (a command, file or source); exact file paths; open questions; next step. The receiver reads the handoff and the paths, not the sender's full message. Enforce the fields in a schema. The reviewer checks that each "verified by" entry is real. The length cap is untested; start from the test in item 12, not a number of mine.
- **Compaction:** you gave no numbers for post-compaction size (S), growth per step (D) or rediscovery penalty (P). Set no threshold. Start logging tokens per step, then run `compaction_calc.py`.
- **Unknown:** I have no data comparing handoff files with compaction, so say so when you choose.

## 6. Review

- Re-run the test when the model changes, and on a fixed date (suggest 3 months: about 4 March 2027). Owner: whoever runs the agents.
- Keep the originals in git. Propose every change as a diff for approval; do not delete files directly.

## 7. Claims and limits

- **Engineer: partly right.** The cost is real but small: the two prose lines are 70 tokens of 37,000. The large cost is the unused tools (about 20,000 across four agents, my estimate). Wrong on method: delete-first tests nothing. Wrong on the two safety rules: moving them to code costs almost nothing and keeps the protection.
- **Vendor blog: a reason to test, not to delete.** It is written by the model's maker, who sells the model, and it publishes no data.
- **Limits:** I could not see your files, tasks or logs. Token counts are your estimates. The 300-token tool average assumes equal sizes. The new model's window is not given; I assumed 200,000 per your figures.
