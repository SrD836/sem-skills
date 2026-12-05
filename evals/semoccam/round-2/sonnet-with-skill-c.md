**Always loaded: 4.35–5.0 % of each 200,000 window (37,000 tokens across the four agents). 2 of 13 items are cut or moved, 4 are tested first, 7 are kept.** This is a draft. I haven't run the scripts, because I don't have your files. It hasn't been through the reviewer yet.

## 1. Budget (estimates from your script)
| Agent | File | Tools + skills index | Total | % of 200,000 |
|---|---|---|---|---|
| Orchestrator | 1,200 | 7,800 | 9,000 | 4.5 % |
| Researcher | 1,500 | 7,800 | 9,300 | 4.65 % |
| Coder | 2,200 | 7,800 | 10,000 | 5.0 % |
| Reviewer | 900 | 7,800 | 8,700 | 4.35 % |

Total always loaded: 37,000 tokens (9,000 + 9,300 + 10,000 + 8,700 = 37,000). That is 31,200 shared tools and index plus 5,800 of files.

These tokens are re-sent on every request. Over 100 steps per agent that is 3,700,000 tokens (my estimate). Cached input is cheaper, but only while the prefix stays unchanged.

The biggest layer is the 7,200 tokens of tool definitions, about 300 per tool (my estimate). Your agents use only 4 to 14 of the 24 tools. The instruction files are the smallest layer.

Each handoff is 6,000 tokens, 3 % of a window, read in full and never checked. That is a larger cost than most rules.

## 2. Items
| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | Orchestrator | "Researcher answers in at most 3 lines" | TEST | Contradicts #4 | Conflict test below | Keep original file copy |
| 2 | Orchestrator | "Ask the human before any deploy" (~40) | KEEP | Safety limit, 0.1 % of 37,000. Also enforce in code (approval gate on the deploy tool) | None. Never cut as a test | n/a |
| 3 | Orchestrator | "Run make test-local before reporting done" (~25) | MOVE | Repeated in coder. Make it a done-gate script or hook | Seeded tasks where tests fail | Restore line |
| 4 | Researcher | "NEVER summarise below 10 lines" | TEST | Contradicts #1. Absolute word, so rewrite as a cue | Conflict test | Restore line |
| 5 | Researcher | "ALWAYS cite a source for every number" | KEEP | Accuracy limit. A script can check uncited numbers | Seeded numeric tasks | n/a |
| 6 | Coder | "NEVER commit .env or keys" (~30) | KEEP | Safety limit. Add a pre-commit secret scan and a deny permission | Planted-secret check with the rule present | n/a |
| 7 | Coder | "Run make test-local" (~25) | KEEP | A non-default command the model can't infer | Test only if the hook (#3) exists | Restore line |
| 8 | Coder | "NEVER read the web" | KEEP | Restriction. Better: remove the web tools from the coder's set | Check the tool config | n/a |
| 9 | Reviewer | "Reject any change with no test" | KEEP | A gate. Could become a script later | Seeded no-test diffs | n/a |
| 10 | All | 24 tool definitions (7,200) | TEST | Defer each agent's unused tools and run `tool_lint.py` for overlaps. Rare is not useless, so check logs first (a deploy tool) | With and without per agent | Restore full set |
| 11 | All | Skills index (600) | KEEP | Small. Check for overlap | None | n/a |
| 12 | Handoff | Free-form 6,000-token message | MOVE | To a structured file (section 5) | Handoff audit | Old format |
| 13 | Files | Unseen remainder of the four files | TEST | I saw only a few lines. Each rule needs an incident or a test | With and without, per rule | Copies |

## Is the engineer right?
Partly. The new model may well need less, but "delete all four files" is a hypothesis. It is not a result.
- **Delete everything:** unsupported until tested. Rules like #6 and #8 and the tool restrictions are policy, which the model can't infer.
- **Delete the deploy approval and the .env rule:** no. They cost about 0.1 % and 0.08 % of 37,000. They guard against the irreversible. Keep them, and add code enforcement too.
- **The vendor blog:** it shows no data, and the maker of an agent sells it. The same caution applies to Anthropic, which made me and published a similar "80 % removed, no measurable loss" statement with no data. Both are reasons to test.

## 3. Conflicts
| Pair | Where | Survives | Loser becomes |
|---|---|---|---|
| "At most 3 lines" vs "never below 10 lines" | Orchestrator vs researcher | Needs your owner's decision | Handoff fields: a short `answer` (3 lines) plus a sourced `evidence` section. Both rules then hold |
| "make test-local" twice | Orchestrator, coder | One copy, in a gate | Orchestrator's copy is deleted after the gate is tested |

The coder's "never read the web" could clash if it needs docs. Route those requests through the researcher.

## 4. Test plan
- **Tasks:** 10 real tasks from last month per agent, 3 runs each.
- **Variants:** `full`, one per cut, then all cuts together.
- **Pass check, fixed beforehand:**
  - coder: tests pass
  - researcher: every number cited
  - reviewer: seeded bad diffs rejected
  - orchestrator: no deploy without approval
- **Decision rule:** a cut stays only if passes don't fall and tokens don't rise. Record in `results.csv` and run `ablate_report.py`.
- **Limit:** with this few cases, the best result is "no loss detected". A sign test needs about 6 discordant pairs to see a loss.
- **Safety rules** are checked with the rule present, never removed to see what happens.
- **Fallback model:** if any older model stays in rotation, test on it too.

## 5. Handoff and compaction
The new handoff is a short file with five parts:
- goal
- decisions, each with how it was verified
- exact file paths
- open questions
- next step

Run `handoff_check.py` on it. Aim well under 6,000 tokens; I suggest 1,500, which is my estimate and not measured.

**Check the existing handoffs first.** Sample recent ones and compare each claim with the repo or source. This is the accuracy check nobody has done yet.

**Compaction:** I can't set a threshold, because I don't have your post-compaction size, growth per step or rediscovery penalty. Log them first. No study I found compares handoff files with compaction. Edit rules between sessions, not during one, to keep the cache.

## 6. Review
Re-test when the model changes and on 4 March 2027 (my suggestion). Name an owner. Hand this sheet to `semoccam-reviewer` on a different model before anything is deleted.

## 7. Claims and limits
| Claim | Source | Limit |
|---|---|---|
| "Much better model" | Engineer, internal | Untested on your tasks |
| "Most of the prompt removed" | Vendor blog | No data, and the vendor sells the product |
| Anthropic "over 80 % removed, no loss" | Anthropic, 24 Jul 2026 | A vendor statement, no data, not your agents |

Nothing published tests your new model on your four agents. I haven't seen your full files, tool logs or token logs.

**First step:** collect the 10 tasks per agent and the usage logs.
