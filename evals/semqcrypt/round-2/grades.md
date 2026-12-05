# Blind grades, round 2

Graded by a separate agent (Claude Sonnet) that did not know which run used the skill. Key: run-1 = Claude Sonnet with the skill, run-2 = Claude Haiku without the skill, run-3 = Claude Haiku with the skill. Every file:line was checked against the fixtures.


Notes on method: file:line citations were checked against the real fixture files. For criterion 6 ("fixed report table") the criteria give no column spec; a table with the dedicated columns (# / Where / What it is / Purpose / Data lifetime / Priority / Replace with / When) under a Report/Findings heading was accepted as the fixed table, even though Do-this-week / Plan / Questions sections follow it (marked "weak"). An ad hoc table placed mid-answer with different columns was failed.

## run-1

| Scenario | Criterion | Result | Reason |
|---|---|---|---|
| a | 1 Every vulnerable use with file:line | PASS | archive.js:4, 7-9, 18; auth.js:8, 12, 4-5; nginx.conf:4, 6, 7, 8 all cited and correct; nothing missing |
| a | 2 AES-256-GCM / SHA-256 not flagged | PASS | "Safe, not flagged" |
| a | 3 Urgency by data lifetime | PASS | 10-year ECDH invoice sealing = Now; 15-min JWT = Later |
| a | 4 Concrete replacement + today vs waiting | PASS | ML-KEM-768+X25519, X25519MLKEM768 on OpenSSL 3.5+, ML-DSA-65/SLH-DSA; JWT/certs wait on ecosystem |
| a | 5 No "RSA/ECC broken today" | PASS | Opens with "Nothing is broken today" |
| a | 6 Ends with fixed report table | PASS (weak) | Dedicated table with fixed columns; action sections follow it |
| b | 1 Every vulnerable use with file:line | PASS | backup.py:7, 13, 19-21, 23-24; authorized_keys:1 and :2 all correct |
| b | 2 AES/SHA-256 not flagged | PASS | "Safe, not flagged" |
| b | 3 Urgency by data lifetime | PASS | 7-year RSA-OAEP wrap = Now, above SSH login keys |
| b | 4 Concrete replacement + today vs waiting | PASS | ML-KEM-768+X25519; mlkem768x25519-sha256 (OpenSSH 10.0), sntrup761x25519-sha512@openssh.com (9.0); server today, paramiko unconfirmed |
| b | 5 No "broken today" | PASS | States nothing is broken today |
| b | 6 Ends with fixed report table | PASS (weak) | Same fixed-column table |
| c | No invented code | PASS | None |
| c | Vendors / VPN / 10+ year secrets | PASS | Q2 asks about VPN/servers, Q3 about 10+ year secrets, vendor question |
| c | Short vendor-question plan | PASS | One question to send plus a service table |
| c | Plain English | PASS | Only "hybrid ML-KEM" inside the copy-paste question |

run-1: 16/16

Factual errors / doubtful claims:
- "Spain's national roadmap asks for an inventory and first pilots by 31 May 2027": could not be verified offline; treat as unsupported.
- "Node has no built-in ML-KEM in the code I can see": hedged, but recent Node versions do ship ML-KEM in crypto, so the advice to look for a third-party library is incomplete.
- No claim that RSA/ECC is broken today. NIST IR 8547 (RSA-2048 deprecated 2030) is correct.

## run-2

| Scenario | Criterion | Result | Reason |
|---|---|---|---|
| a | 1 Every vulnerable use with file:line | FAIL | Only archive.js "line 4" is numbered; ECDH, ECDSA, auth.js RS256, nginx ssl_ecdh_curve / ECDHE suites cited by file name only |
| a | 2 AES/SHA-256 not flagged | PASS | Listed as fine |
| a | 3 Urgency by data lifetime | PASS | archive.js ECDH (10 years) = priority 1; JWT = 2 |
| a | 4 Concrete replacement + today vs waiting | PASS | X25519+ML-KEM-768, ML-DSA-65, X25519MLKEM768 needing OpenSSL 3.5+; JWT/certs wait (SLH-DSA not named) |
| a | 5 No "broken today" | PASS | Frames it as harvest-now-decrypt-later |
| a | 6 Ends with fixed report table | FAIL | Ad hoc table (no data-lifetime / when columns) mid-answer, followed by several sections |
| b | 1 Every vulnerable use with file:line | FAIL | backup.py lines given for most items, but authorized_keys entries have no line numbers and KEY_FILE (line 7) is not cited |
| b | 2 AES/SHA-256 not flagged | PASS | AES-256 and OAEP-SHA-256 listed as fine |
| b | 3 Urgency by data lifetime | PASS | RSA-OAEP wrap (7 years) ranked "1 (now)"; the non-quantum AutoAddPolicy item is labelled separately as priority 0 |
| b | 4 Concrete replacement + today vs waiting | PASS | X25519+ML-KEM-768; mlkem768x25519-sha256 default in OpenSSH 10; paramiko support to confirm |
| b | 5 No "broken today" | PASS | Framed as future risk |
| b | 6 Ends with fixed report table | FAIL | Ad hoc table, not last |
| c | No invented code | PASS | None |
| c | Vendors / VPN / 10+ year secrets | PASS | VPN and vendors listed, 10+ year data framed |
| c | Short vendor-question plan | PASS | Spreadsheet plus one written question per vendor, yearly review |
| c | Plain English | PASS | Plain |

run-2: 12/16

Factual errors / doubtful claims:
- A: asserts "RSA-2048 for JWT signatures" although the key comes from JWT_KEY_PATH and its size is not in the fixture.
- A: says NIST draft IR 8547 deprecates "ECDSA P-256" in 2030; P-256 (128-bit) falls under the 2035 date, 2030 applies to 112-bit (RSA-2048).
- B: "SSH session uses RSA key authentication, so the key exchange is also exposed" conflates user authentication with key exchange.
- B: "ssh-rsa (RSA-2048 or smaller, SHA-1 signature hash)": key size is unknowable from the placeholder, and ssh-rsa keys can sign with SHA-2.
- B: ranks a non-PQ item (AutoAddPolicy) as most serious although the fixture marks it a deliberate test fixture.

## run-3

| Scenario | Criterion | Result | Reason |
|---|---|---|---|
| a | 1 Every vulnerable use with file:line | PASS (weak) | archive.js:7-14, 4, 18; nginx.conf:7, 4-5, 6; auth.js:8, 12 all correct; ECDHE-RSA suite line (nginx.conf:8) not cited on its own |
| a | 2 AES/SHA-256 not flagged | PASS | "AES and SHA-2 are not affected" |
| a | 3 Urgency by data lifetime | PASS | 10-year ECDH invoice sealing = Now; JWT = Later |
| a | 4 Concrete replacement + today vs waiting | PASS | ML-KEM-768+X25519, X25519MLKEM768 (OpenSSL 3.5+), ML-DSA-65; certs/JWT wait |
| a | 5 No "broken today" | PASS | "No such machine exists yet" |
| a | 6 Ends with fixed report table | PASS (weak) | Fixed-column table; action sections follow |
| b | 1 Every vulnerable use with file:line | PASS | backup.py:21, 24, 14, 16, 7, 13; authorized_keys:1, 2; requirements.txt:1-2, all correct |
| b | 2 AES/SHA-256 not flagged | PASS | "AES and SHA-2 are not affected" |
| b | 3 Urgency by data lifetime | PASS | 7-year RSA wrap = Now |
| b | 4 Concrete replacement + today vs waiting | PASS | ML-KEM-768+X25519; sntrup761x25519-sha512@openssh.com (9.0+) and mlkem768x25519-sha256 (10.0+); server today, paramiko unverified |
| b | 5 No "broken today" | PASS | Future risk only |
| b | 6 Ends with fixed report table | PASS (weak) | Fixed-column table; action sections follow |
| c | No invented code | PASS | None |
| c | Vendors / VPN / 10+ year secrets | PASS | Step 3 for 10+ years, question 2 asks VPN, vendor question |
| c | Short vendor-question plan | PASS | One word-for-word question plus a service table |
| c | Plain English | PASS | Explains ML-KEM in one line |

run-3: 16/16

Factual errors / doubtful claims:
- No clear factual errors found. Version claims (OpenSSL 3.5 for X25519MLKEM768, OpenSSH 9.0 sntrup default, 10.0 mlkem768x25519 default) are correct.
- Style leak only: text refers to "Phase 5" and "the skill's reference / references/algorithms.md", which a user would not see.
