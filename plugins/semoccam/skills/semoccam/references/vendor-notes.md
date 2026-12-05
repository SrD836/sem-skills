# What the vendors say, and where it differs

Read on 4 December 2026. These are documents each vendor published. They are not neutral, and none reports a Gemini 4 Neon test of the five habits.

## Google (maker of Gemini 4 Neon; the post's author works at Google DeepMind)
- Announcement (blog.google, 18 Nov 2026): 1 million-token context window, four thinking levels, 3 dollars per million input tokens, 0.15 dollars per million cached input tokens and 15 dollars per million output tokens; "a 32% lower cost per task than Carbon" at the default high level. It also says Neon "handles context compaction reliably in long sessions" and "cuts down on redundant file reads". The page gives no numbers for either sentence.
- Migration checklist (Google Cloud documentation): replace `thinking_budget` and `thinking_level="MINIMAL"` with LOW, MEDIUM, HIGH (the default on Neon) or XHIGH; use implicit caching, with static prefixes of 4,096 tokens or more at the start of the prompt; preserve thought signatures; "check your system instructions, prompts, and few-shot examples for any inconsistencies, contradictions, or irrelevant instructions". It does not tell developers to delete rules.
- Function calling (Google Cloud documentation): use an enum for closed sets and strong types; be extremely clear and specific in descriptions; keep the active set to 10 to 20 tools. Its "Prompt engineering" section also says to prepend the user prompt with details on how and when to use the functions. That pulls the other way from "state tool rules once, in the interface". The page is not specific to Neon.
- Tool retrieval (blog.google): preview, Interactions API, `tool_search` plus `defer_loading: true`; the model still sees each deferred tool's name and description; loaded schemas are billed as input for the rest of the conversation; "measure it against your own traffic".

## Anthropic (maker of Claude)
- "The new rules of context engineering for Claude 5 generation models" (Shihipar, 24 Jul 2026): removed over 80 % of the Claude Code system prompt for Opus 5 and Fable 5 "with no measurable loss on our coding evaluations"; style bans replaced by "match its comment density, naming, and idiom"; tool instructions moved into tool descriptions; examples "constrain" newer models; CLAUDE.md for gotchas, not the obvious; progressive disclosure for skills and tools. It is a vendor post with no data shown beyond that sentence.
- Tool documentation: detailed descriptions are "by far the most important factor in tool performance"; `input_examples` exist and cost about 100 to 200 tokens each; `defer_loading` with tool search keeps the prompt cache intact.

## Where they agree and where they differ
They agree on fewer conflicting instructions, one rule in the interface, gotchas in the project file, and skills and tools loaded on demand. They differ on examples (a documented feature at both vendors, called constraining by Shihipar and harmful for edge cases by Schmid) and on whether the usage rule belongs in the prompt (Google's function-calling page) or only in the schema (Schmid). Neither vendor measured the other's model. Both vendors, and the post, say to test.
