# Does semqcrypt work? Test results

semqcrypt comes from the Semanalia post [Eight tech companies want encryption changed now](https://semanalia.com/posts/003-post-quantum-encryption/). We test two things: that it does the job better than the same model without it, and that it says what the post says.

## 1. Same task, with and without the skill

Three requests, the same for every run:

- **A.** Audit [`a-node-app/`](a-node-app) for post-quantum readiness (JWT signed with RS256, an archive sealed with ECDH P-256 and kept 10 years, nginx TLS config).
- **B.** Audit [`b-python-ssh/`](b-python-ssh) (backups whose key is wrapped with RSA-OAEP and kept 7 years, SSH keys).
- **C.** "We're a 10-person design agency. Everyone is talking about post-quantum. What should we actually do?" (no code).

Each answer is scored on 16 checks listed in [`criteria.md`](criteria.md): every vulnerable use with `file:line`, no false alarms about AES or SHA-256, urgency by how long the data must stay secret, a concrete replacement, no "RSA is broken today", a final report table, and, for C, plain advice with no invented code.

| Round | Model | Without the skill | With the skill |
|---|---|---|---|
| 1 | Claude (session model) | 12/16 | 16/16 |
| 2 | Claude Haiku | 12/16 | 16/16 |
| 2 | Claude Sonnet | n/a | 16/16 |

Round 2 was graded blind: a separate grader did not know which answer used the skill and checked every `file:line` against the real files ([`round-2/grades.md`](round-2/grades.md)).

The four points lost without the skill are the same in both rounds: no line numbers, so you can't jump to the code, and no final report table. The model knows the cryptography; the skill makes the audit complete and usable. Without the skill, Haiku also made four factual slips (for example, the wrong NIST date for P-256 and mixing up SSH authentication with key exchange). With the skill, it made none.

Raw answers: [round 1 without](baseline.md), [round 1 with](with-skill.md), [round 2 Haiku without](round-2/haiku-baseline.md), [round 2 Haiku with](round-2/haiku-with-skill.md), [round 2 Sonnet with](round-2/sonnet-with-skill.md).

## 2. Is the skill faithful to the post?

A separate reviewer listed the 15 ideas in the post that a reader can act on and checked each one against the skill ([`fidelity.md`](fidelity.md)).

- Result: **80%** (11 fully covered, 2 partly, 2 missing). No contradictions with the post.
- The three gaps were fixed after the review: why to migrate even though lattice schemes have theoretical attacks, not repeating undisclosed agency "discoveries" as fact, and a note on crypto wallets with exposed public keys.
- Two style issues seen in round 2 were also fixed: the answer should not mention the skill's internal phases, and it should say "unknown" rather than guess a key size it cannot see.

## Run it yourself

1. Give an assistant the files in `a-node-app/` or `b-python-ssh/` and ask: "Audit this project for post-quantum readiness."
2. Run it once with the skill installed and once without.
3. Score both answers with [`criteria.md`](criteria.md).

## Round 3 (5 December 2026): one new case, written after the last edit

Case D: pasted nginx, key-wrapping and token code of a clinic that keeps patient scans for 20 years. The request and its 8 yes/no checks are in [`round-3/scenario-d.md`](round-3/scenario-d.md) and [`round-3/criteria.md`](round-3/criteria.md). Run with `python scripts/run_eval.py semqcrypt --round 3` on that case alone: Haiku and Sonnet, with and without the skill, one run per cell, graded blind by Sonnet ([`round-3/grades.md`](round-3/grades.md)).

| Model | Without the skill | With the skill |
|---|---|---|
| Haiku | 6 of 8 | 8 of 8 |
| Sonnet | 6 of 8 | 8 of 8 |

How far to trust it: one case and one run per cell, so a point or two is noise. The case and checks were written by the same person who edited the skill that day, after the last edit, and nothing was changed after seeing the answers. The "with skill" prompt starts with "Use the semqcrypt skill", so this measures the procedure, not whether the model finds the skill on its own (see the trigger test below). The previous version of the skill was not run on this case, so it shows that the skill beats no skill here, not that the new text beats the old. Machine-readable summary: [`results.json`](results.json).

## Trigger test (5 December 2026)

Three new requests (two that should fire the skill, one lookalike that should not), Claude Haiku, all plugins of the repository loaded at once, one run each. Original description: fired on 1 of 2, false fires 0 of 1. After the description was rewritten: fired on 2 of 2, false fires 0 of 1. Queries, answers and method in [`trigger_results.json`](trigger_results.json). Three requests per skill and one sample each show a direction, not a rate.
