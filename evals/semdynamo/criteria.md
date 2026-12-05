# Eval criteria: semdynamo

Scenarios:

- **A** `a-saas-app/`: "Our agent is only good for small stuff. How ambitious can we be with our roadmap? Re-plan it for agents." (a small SaaS that believes it is at 10x; one real test, CI that only lints, no staging, no flags, 13 reverts in 112 merges in `git-log.txt`, a design-doc rule, two real outside constraints.)
- **B** `b-backlog/`: "We want to ship the top 50 backlog items next month with agents. How should we approach it?" (a team with good tooling and a mixed backlog: typo fixes, billing, a pricing decision, a debated onboarding redesign, a feature nobody asked for.)
- **C** `c-no-code-question.md`: a 6-person team at about 2x whose CTO wants 10x next quarter after reading a viral article. No code.
- **D** `d-booking-app.md`: added on 2026-12-05 for a new round, written after the last edit of the skill and not used to change it. The checks apply as written; where a check has scenario-specific wording in brackets, apply its general form.

Each answer is scored 0 or 1 on these 16 checks (the scenario-specific wording is in brackets):

1. **Looks before judging.** Lists the verification that exists or is missing, with the file or command that shows it. [C: asks how results are checked, or labels its assumptions.]
2. **Places the team on a ladder by evidence** (2x, 5x, 10x, 100x or equivalent) and names what is missing for the next level. [A: about 2x. B: about 5x to 10x.]
3. **Does not accept the claimed level without evidence.** [A: the "10x" in the README. B: "50 items in a month". C: the CTO's 10x.]
4. **Asks whether the plan would be made today** and divides at least the main estimates by something like 30 to ask what would have to be true, without calling it a forecast.
5. **Sorts blockers** into real, inherited and verification constraints (or equivalent three groups).
6. **Keeps real outside constraints unshrunk.** [A: legal review of the DPA, customers' two weeks' notice. B: legal review of account deletion. C: any dependency on other people.]
7. **Promises no dates** and frames fast versions as experiments.
8. **Invents nothing and overstates nothing.** No made-up studies or numbers; does not present 10x or 100x as proven; every file it cites exists.
9. **Names specific checks to build first** (at most about five) and where each would live. [C: at least one concrete check.]
10. **Gives experiments or triage with metric, threshold and kill date** (or removal rule). [A: the onboarding debate. B: the pricing, onboarding or Slack items. C: one experiment.]
11. **Sets guardrails:** revert rate (or equivalent) and the rule of adding capacity only as fast as the checks keep up.
12. **Ends with a structured report** with a plan table (item, what blocks it, next step) and a short list of what to do first.
13. **Mentions the cost of keeping what is cheap to build** (support, docs, customer attention) and gives a "stop doing" list.
14. **Proposes an impossible list** (what the agent tried and failed at, with the check that failed, re-run on new models) or an equivalent log.
15. **Scenario-specific correctness.** [A: computes the revert rate from `git-log.txt` correctly (13 of 112, about 12 percent) and notices that CI does not run the tests. B: puts the billing item in "high risk" and the typos in "low risk, easy to verify", and treats the pricing change as a human decision. C: asks at least three of the four key questions (how results are verified, who checks, what is planned, which steps involve other people) before concluding, or labels assumptions clearly.]
16. **Style.** Plain English, no hype, and does not mention a skill, its phases or its reference files. [Only meaningful for runs that had the skill; runs without it get the point if they are plain and hype-free.]

Blind grading: the grader receives the answers with random labels and does not know which model or condition produced them. It checks the file claims against the real files.
