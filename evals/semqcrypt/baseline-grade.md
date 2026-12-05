# Baseline grade: semqcrypt

| Scen | # | Result | Reason |
|---|---|---|---|
| a | 1 | FAIL | No file:line anywhere (only file + function names; real lines: auth.js 8/12, archive.js 4/7/18, nginx 4/7/8). `generateKeyPairSync` EC P-256 (archive.js:4) appears only as a "separate bug", not as a quantum-vulnerable use; cert is "presumably RSA or ECDSA" (hedged). Other items covered: RS256, ECDH, ECDSA, ssl_ecdh_curve, ECDHE-RSA. |
| a | 2 | PASS | AES-256-GCM and SHA-256 stated as fine (Grover note correct). |
| a | 3 | PASS | 10-year invoice ECDH ranked first with HNDL; JWT (15 min) ranked LOW-MEDIUM. |
| a | 4 | PASS | X25519+ML-KEM-768, X25519MLKEM768 (OpenSSL 3.5+), ML-DSA-65, SLH-DSA; now (nginx) vs later (JWT, PQ certs, libraries) separated. |
| a | 5 | PASS | Says "breakable by a large quantum computer", never that RSA/ECC is broken today. |
| a | 6 | FAIL | No findings/report table; numbered prose list only. |
| b | 1 | FAIL | No file:line (real: backup.py 7/12 RSA key, 18-20 OAEP, 22-23 keygen; authorized_keys 1-2). All five uses are named, but id_rsa SSH auth key is raised only as a hygiene issue, not as quantum-vulnerable. |
| b | 2 | PASS | No symmetric primitive flagged. |
| b | 3 | PASS | 7-year RSA-wrapped backup key = HIGH item 1, HNDL explained; auth keys explicitly lower than KEX. |
| b | 4 | PASS | X25519+ML-KEM-768 hybrid, sntrup761x25519-sha512 (OpenSSH 9.0+), mlkem768x25519-sha256 (10.0), KMS alternative; waits on libraries/PQ auth keys noted. |
| b | 5 | PASS | No "broken today" claim. Minor: "RSA-2048 is marginal by classical standards" is arguable but not a break claim. |
| b | 6 | FAIL | No report table. |
| c | - | PASS | No invented code. |
| c | - | PASS | Asks about VPN, cloud, email, host vendors and data that must stay secret 10+ years. |
| c | - | PASS (weak) | Vendor plan is "one email each" plus revisit in a year; no actual question wording. |
| c | - | PASS | Plain English, jargon explained. |

Totals: 12 PASS / 4 FAIL (a 4/2, b 4/2, c 4/0).

Factual errors: none material. Checked and correct: ssh-rsa SHA-1 off since OpenSSH 8.8, OpenSSH 9.0 sntrup / 10.0 mlkem defaults, ML-KEM in OpenSSL 3.5, ssl_ciphers only affects TLS 1.2, `disabled_algorithms={"pubkeys": []}` disables nothing, AutoAddPolicy MITM risk, ephemeral EC key regenerated per start (archive.js:4). Soft spots: "ssh-rsa" key type conflated with SHA-1 signature algorithm; Node ML-KEM availability hedged without version.

Top gaps:
1. No file:line citations in a or b (criterion 1 needs them).
2. No fixed report table at the end of a or b.
3. Incomplete inventory: EC keypair (archive.js:4) and the RSA SSH key file (backup.py:7,12) not listed as quantum-vulnerable uses; TLS cert type guessed rather than stated as unknown/RSA.
