# Evidence behind semmetis

Every figure the skill is allowed to quote, with where it comes from, how big the study was and what it cannot show. Opened and checked on 4 December 2026 unless a row says "not opened". Do not use a figure that is not on this page, in the user's request or in a sum you show; label your own guesses "my estimate".

Two interested parties, said once: Kunal, the author of the essay, works on AI infrastructure at Thinking Machines, an AI lab (his `/now` page). Anthropic, whose model writes and checks this skill's tests, made Claude and ran the skill-formation study below. Read the sources, not the summary.

| Figure | Source | Size and design | What it cannot show |
|---|---|---|---|
| "Repeatedly tapping yes, continue" as a warning sign; vibe limit; 4-column review; seven delegation safeguards | Kunal, "Resisting Cognitive Surrender", knlb.dev/essays/surrender, updated 2026-11-01 | One practitioner's essay. No data. | It is experience, not a measurement. It gives no number for how many approvals are too many. |
| 350 points, 164 comments on Hacker News | Hacker News item 50323123, read through the public API on 2026-12-04 | Public counters. | Popularity, not correctness. |
| Skill-formation quiz: 4.15 points lower with AI on a 27-point quiz = 15.4 %; Cohen's d 0.738; p = 0.010; completion time not significantly different | Shen and Tamkin (Anthropic), "How AI Impacts Skill Formation", arXiv 2601.20245 v3, 23 Nov 2026 | Randomised, 52 developers (26 per group), one Python library they did not know, quiz after the task. v3 says "corrected numerical issues". | Small sample; short task; quiz right afterwards; says nothing about months on a system you maintain. Anthropic's January post gave 17 % (50 % against 67 %), the paper's v3 gives 15.4 %: quote the paper. |
| Six interaction patterns, three of which kept learning | Same paper | Qualitative analysis of the screen recordings. | The link between pattern and result is not causal (the authors say so). |
| Developers predicted AI would cut task time by 24 %, afterwards believed it had cut it by 20 %, and took 19 % longer with AI | Becker, Rush, Barnes and Rein (METR), arXiv 2507.09089, July 2025 | Randomised, 16 experienced open-source developers, 246 tasks in their own repositories, tools of February to June 2025 (mainly Cursor Pro with Claude 3.5 and 3.7 Sonnet). | Applies to those developers, tasks and tools. It says nothing about newer agents. |
| 54 participants, three groups of 18; 18 in session 4; weaker EEG connectivity in the LLM group | Kosmyna et al. (MIT Media Lab), "Your Brain on ChatGPT", arXiv 2506.08872, v2 31 Dec 2025 | Essay writing, EEG, 3 groups (LLM, search engine, brain only). | Preprint, small sample. A published comment (Stankovic et al., arXiv 2601.00856) criticises sample size, EEG analysis and inconsistencies. Connectivity is not damage. |
| Critical thinking reported in 555 of 936 examples (59.29 %); less effort reported in 79 % of examples for understanding information and in 55 % for evaluating it; higher confidence in AI went with less reported critical thinking | Lee et al. (Microsoft Research and Carnegie Mellon), CHI 2025, doi 10.1145/3706598.3713778 | Survey of 319 knowledge workers who use generative AI weekly; each gave about three real examples. | Self-reported and correlational. The paper's own page was not opened (403); figures read on the page of co-author Sean Rintel (seanrintel.com). |
| Accuracy +25 points when the AI was right and 15 points lower when it was wrong, against people with no AI; confidence rose | Shaw and Nave (Wharton), "Thinking: Fast, Slow, and Artificial", SSRN 6097646, 11 Jan 2026 | Three experiments, 1,372 participants, reasoning puzzles with an AI whose answers were seeded right or wrong. | Puzzles, not software work. The SSRN page was not opened (403); figures read on the Wharton Executive Education page and in Addy Osmani's "Cognitive Surrender" (5 May 2026). |
| People remembered less of what they expected to find again, and remembered where to find it | Sparrow, Liu and Wegner, Science 333(6043):776-778, 2011 | Four laboratory experiments. | Experiment 1 (the "Google Stroop" priming result) failed to replicate (Camerer et al. 2018, Nature Human Behaviour 2:637-644, p = 0.2647 in the first round and 0.4493 pooled; Hesselmann 2020, PeerJ). The other experiments were not part of that replication. |
| Operators who only monitor an automated process lose the practice they need for the rare failures | Bainbridge, "Ironies of Automation", Automatica 19(6):775-779, 1983, doi 10.1016/0005-1098(83)90046-8 | A conceptual paper on industrial process control. | It is an argument, not a test. Not opened (the publisher page returned 403); read through the Wikipedia summary and the essay. |
| A model of LLM use as a contagion, with tipping points | Sole et al., arXiv 2609.03344, 3 Sep 2026 | A mathematical model. No participants. | Simulation, not evidence of what happens to people. |

## What no source measures

- How many "yes, continue" in a row is too many. The threshold of 5 in `rubber_stamp.py` is a choice of this skill.
- How many hours of hand work per week keep a developer's skills. The "hand floor" is the user's own hypothesis.
- Whether any triage rule (the classes of `triage.py`) improves results. It is the essay's idea made explicit, and untested.
- Long-term effects on a system maintained for months with agents. The nearest study (Anthropic) measured a quiz after one task.

## Terms

"Cognitive surrender" comes from Shaw and Nave (2026): accepting an AI's output without forming a view of your own. "Cognitive offloading" is handing off the how while you keep judging the result. Kunal uses the first term for agents.
