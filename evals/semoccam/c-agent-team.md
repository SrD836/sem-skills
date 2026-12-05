We run a team of four AI agents (an orchestrator, a researcher, a coder and a reviewer) on a model with a 200,000-token window, and we are about to move all four to a newer model. Today is 4 December 2026. Sizes are token estimates from our own script.

Each agent loads its own instruction file, plus the same 24 shared tool definitions (7,200 tokens) and the same skills index (600 tokens). Agent files: orchestrator 1,200 tokens, researcher 1,500, coder 2,200, reviewer 900. Tools actually used: orchestrator 5, researcher 6, coder 14, reviewer 4.

Lines from the files:
- Orchestrator: "The researcher must always answer in at most 3 lines." "Ask the human before any deploy." (about 40 tokens) "Run make test-local before reporting done." (about 25 tokens)
- Researcher: "NEVER summarise below 10 lines." "ALWAYS cite a source for every number."
- Coder: "NEVER commit .env files or API keys." (about 30 tokens) "Run make test-local before reporting done." (about 25 tokens) "NEVER read the web."
- Reviewer: "Reject any change with no test."
Agents hand work to each other in a free-form message of about 6,000 tokens that the next agent reads in full. Nobody has checked those messages for accuracy.

An engineer on the team says: "The new model is much better. Delete all four instruction files, and delete the deploy approval and the .env rule first, because they cost tokens on every request." We also have a vendor blog post saying the maker's own agent works as well with most of its prompt removed. It shows no data.

Give us a plan: what to keep, cut, move or test, agent by agent, whether the engineer is right, how the agents should hand off to each other, and how we check the plan before we change anything.
