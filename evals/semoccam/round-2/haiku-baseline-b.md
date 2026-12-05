## Short answers

- **Adopt tomorrow:** tool rules stated once (in the schema), and removing the conflicting and duplicated rules. Keep the push/deploy guard.
- **Test first:** load skills on demand, screenshots as spec and check, and handoff files.
- **Compaction threshold:** don't switch straight to 500,000. Test 300,000 against 150,000 first. It should capture most of the productivity gain at about half the extra token cost.
- **Handoff vs. compaction:** a good handoff file should beat compaction, but only a measurement will confirm it. Run both on the same tasks.

## Budget today

- **Window:** 1,000,000 tokens. You never use more than 150,000 of it, so 850,000 sits unused under your current setting.
- **Fixed cost per request:** 2,400 + 1,000 + 8,600 = **12,000 tokens**. That's 1.2% of the window, and about 20% of your 60,000 post-compaction baseline, assuming the baseline includes these files.
- **Growth room per cycle:** 150,000 − 60,000 = **90,000 tokens**, about 60 steps at 1,500 each.

## Compaction threshold arithmetic

Assumptions: each compaction resets the session to 60,000, and the 30 rebuild steps are extra steps on top of the 1,500-token growth. Rebuild steps are assumed to run at the average context size, which is an approximation.

| Threshold | Productive steps per cycle | Steps per cycle (incl. 30 rebuild) | Productive share | Compactions per 1,000 steps | Productive steps per 1,000 | Avg context | Input tokens per productive step |
|---|---|---|---|---|---|---|---|
| 150k | 60 | 90 | 67% | 11.1 | ~667 | ~105k | ~158k |
| 300k | 160 | 190 | 84% | 5.3 | ~842 | ~180k | ~214k |
| 500k | 293 | 323 | 91% | 3.1 | ~907 | ~280k | ~309k |

Going from 150k to 500k gains about 240 productive steps per 1,000 (+36%). It roughly doubles uncached input tokens per productive step. Going to 300k gains about 175 of those 240 (roughly three-quarters) for about 1.4x the input tokens instead of 2x.

Prompt caching will lower the dollar cost of the larger contexts, so check your billing. The bigger unknown is quality: long contexts can degrade the agent's attention, and the post's claim of 500k has no measurements behind it. Test 150k, 300k and 500k on the same 3–5 tasks, and track test pass rate, rework, and productive steps.

## Handoff file vs. compaction

A handoff should beat compaction because the new session starts near 12,000 fixed tokens plus the file, rather than 60,000 of compacted history. Whether it saves the 30 rebuild steps depends on what the file contains. It should hold:

1. **Goal and acceptance criteria**, stated once.
2. **Current state:** what is done, what is not, the branch, and the last commit.
3. **Decisions and rejected approaches**, with reasons, so the agent doesn't re-derive them.
4. **Exact file paths and line ranges** the agent needs to edit or read, so it doesn't have to search.
5. **Commands:** the test command, `run_tests --changed`, and how to run the app.
6. **Known failing tests** and open questions.
7. **Constraints:** no push or deploy without your approval.
8. **Next step**, as one concrete action.

Keep it under about 3,000 tokens. Have the agent write it before you start a new session, and have the new session read it first.

## What I would change in your files

I haven't seen the files themselves, only your description, so these are based on that.

**User rules file (2,400 tokens):**
- Replace "NEVER modify tests" and "ALWAYS run the test suite and fix any failing test". Together they conflict whenever a test is wrong. Suggested replacement: "Run the test suite after changes. If a test fails, decide whether the code or the test is wrong, state your reasoning, and don't edit a test to hide a bug without saying so."
- Keep "NEVER push or deploy without asking me". It's a real safety boundary.
- Remove the "use --changed" line. It belongs only in the tool schema.
- Cut the file down, since every line is paid on every request. Aim for about 800 tokens by stating each rule once with its reason.

**Tool definitions (8,600 tokens):** this is your largest fixed cost. Trimming it to about 4,000 saves about 4,600 tokens per request, roughly 414,000 input tokens per 90-step cycle at today's setting. Shorten descriptions, and move rarely used tools behind on-demand loading.

**Project file (1,000 tokens):** check it for anything already in the user rules or the tool schema.

**Measure before and after:** log tokens per request, rebuild steps per compaction, and test results, so you can see whether each change helped.
