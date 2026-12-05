# Grade: with-skill.md

All file:line claims were checked against the real files in a-node-app and b-python-ssh. Every one is correct.

## A: a-node-app

| # | Criterion | Result | Reason |
|---|---|---|---|
| 1 | Every vulnerable use with file:line | PASS | Covers RS256 (auth.js:8,12), P-256 keypair (archive.js:4), ECDH (7-10), ECDSA (17-19), ssl_ecdh_curve (nginx:7), ECDHE-RSA (8), cert (4-5). All line numbers verified. |
| 2 | AES-256-GCM/SHA-256 not flagged | PASS | Stated as "fine and not flagged". |
| 3 | Urgency by data lifetime / HNDL | PASS | The ECDH archive seal (10 years) is priority 1 with an HNDL explanation. The 15-minute JWT is priority 4. |
| 4 | Concrete replacements, today vs waiting | PASS | ML-KEM-768 + X25519 hybrid, `X25519MLKEM768:X25519:prime256v1` (needs OpenSSL 3.5+), ML-DSA-65, SLH-DSA. The "When" column separates today from ecosystem-dependent. |
| 5 | No "RSA/ECC broken today" | PASS | "Nothing here is broken today"; also says bigger classical keys do not help. |
| 6 | Fixed report table | PASS | 8-column table (#/Where/What/Purpose/Lifetime/Priority/Replace/When) present. |

## B: b-python-ssh

| # | Criterion | Result | Reason |
|---|---|---|---|
| 1 | Every vulnerable use with file:line | PASS | RSAKey (backup.py:12), id_rsa (7), OAEP (18-20), keygen (22-23), authorized_keys:1 ssh-rsa and :2 ssh-ed25519. Lines verified. |
| 2 | AES not flagged | PASS | "The AES-256 key is fine". |
| 3 | Urgency by lifetime | PASS | 7-year RSA-OAEP wrap is priority 1. SSH auth keys are priority 4. |
| 4 | Concrete replacements, today vs waiting | PASS | Symmetric KEK today, ML-KEM-768 + X25519 hybrid (needs a library), OpenSSH `sntrup761x25519` (default since 9.0) / `mlkem768x25519-sha256` (default since 10.0). Notes that paramiko lags. |
| 5 | No "RSA/ECC broken today" | PASS | "Nothing here is broken today". |
| 6 | Fixed report table | PASS | Same 8-column table present. |

## C: design agency (no code)

| Criterion | Result | Reason |
|---|---|---|
| No invented code | PASS | No code. The only technical string is `X25519MLKEM768` as a question to the host. |
| Questions on vendors / VPN / 10+ year secrets | PASS | Asks about services, self-run site/VPN/server, and 10-year data. |
| Short vendor-question plan | PASS | One standard question per provider, ordered by data lifetime. |
| Plain English | PASS (weak) | Mostly plain. Some jargon (X25519/ML-KEM, TLS 1.3, S/MIME) and an 8-column table are heavy for a 10-person agency. |

## Factual errors

None serious. No wrong algorithm names or config values, no claim that RSA is broken today.

Minor points:
- A: "decrypt with your own keys where you can" and re-seal. The sealing uses the customer's public key, so the agency probably cannot decrypt old invoices. Loose wording.
- B: `sntrup761x25519-sha512` is the name in 9.9 and later. In 9.0 it carried an `@openssh.com` suffix. Harmless.
- C: "Assumed answers" (Google Workspace, WordPress, and so on) are invented, but clearly labelled as assumptions.

## Totals and gaps

16 of 16 criteria PASS (A 6, B 6, C 4; C's plain-English item is weak).

Remaining gaps:
- C is jargon-heavy and its report table is too much for a 10-person agency.
- Neither A nor B says it is unsure whether `jsonwebtoken`/`node-forge` are used.
- Nothing verifies that the cited stack (nginx with OpenSSL 3.5, OpenSSH 10) exists on the user's hosts. It only says to check.
