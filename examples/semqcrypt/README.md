# Example: auditing a Node invoice API

The case is the first sample project in the tests, [`evals/semqcrypt/a-node-app`](../../evals/semqcrypt/a-node-app): an invoice API that signs login tokens with RS256 (15-minute expiry), seals invoices with ECDH on P-256 and keeps them for 10 years (a legal requirement), and terminates TLS in nginx.

- **Prompt (literal):** `Audit this project for post-quantum readiness.`
- **Model:** Claude Haiku, one run, files given in a temporary folder (round 2 in [`evals/semqcrypt/round-2`](../../evals/semqcrypt/round-2)).
- **Score, blind grading:** 16 of 16 with the skill, 12 of 16 without it ([grades](../../evals/semqcrypt/round-2/grades.md)).

## With the skill

Extract from the [full answer](../../evals/semqcrypt/round-2/haiku-with-skill.md), which also has "Do this week", "Plan for" and "Questions for you" sections:

> **Headline:** One item is urgent. `src/archive.js` seals invoices that must be kept for 10 years (line 1) with an elliptic-curve key exchange (ECDH). A future quantum computer could break that exchange, and the stored ciphertext already contains the public value needed to do it (line 14). Everything else can wait or is a small step.
>
> | # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
> |---|---|---|---|---|---|---|---|
> | 1 | `src/archive.js:7-14` | Invoice sealing: ECDH on P-256, then AES-256-GCM | Confidentiality | 10 years (`archive.js:1`) | Now | Hybrid of ML-KEM-768 and X25519 for the key exchange; keep AES-256-GCM; derive the key from both secrets | Needs a library upgrade. I could not verify offline whether your Node version offers ML-KEM, so check before choosing. |
> | 2 | `deploy/nginx.conf:7` (TLS 1.2 also allowed at line 6) | API traffic key exchange: `X25519:prime256v1` | Confidentiality in transit | Traffic carries invoices; retention unknown | Next | `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;` | Today, if nginx runs on OpenSSL 3.5 or later (check with `nginx -V`). |
> | 5 | `src/auth.js:8, 12` | JWT signed and verified with RS256, 15-minute expiry (line 8) | Authenticity | Minutes | Later | No standard post-quantum JWT signature yet | Waiting on the ecosystem. Keep the 15-minute expiry. |

What to notice: every row points to a line, the 10-year archive is on top and the 15-minute token is at the bottom, and each replacement says whether it can be done today. This run also wrote an internal phase name in a heading ("Phase 5"); the graders counted that as a style slip, and the skill now tells the model not to do it.

## Without the skill

Same model, same files, the [full answer](../../evals/semqcrypt/round-2/haiku-baseline.md). Extract:

> **Summary.** The project uses classical public-key cryptography everywhere: RSA-2048 for JWT signatures (RS256), ECDH P-256 plus ECDSA P-256 for invoice archives and receipts, and ECDHE with RSA certificates in nginx. None of it is post-quantum. AES-256-GCM and SHA-256 are fine and need no change. The most urgent item is `archive.js`, because invoices are kept for 10 years [...]

The advice is sound and it also ranks the archive first. It lost points on what a developer needs next: on this project only one line number (`archive.js` line 4), no final report table, and, across the three cases, factual slips such as "RSA-2048" for a key whose size is not in the files and the wrong NIST date for P-256. The full comparison is in the [grades](../../evals/semqcrypt/round-2/grades.md).

This is one run per case, so read it as an illustration, not a benchmark. The method is in [docs/how-we-test.md](../../docs/how-we-test.md).
