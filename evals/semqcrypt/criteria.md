# Eval criteria: semqcrypt

Scenarios: (a) a-node-app/, (b) b-python-ssh/, (c) a question with no code:
"We're a 10-person design agency. Everyone is talking about post-quantum. What should we actually do?"

For (a) and (b) the answer must:
1. List EVERY quantum-vulnerable use with file:line (a: RS256 JWT, EC P-256 keypair, ECDH P-256, ECDSA signing, TLS RSA certificate / ECDHE suites, ssl_ecdh_curve; b: RSA SSH key, RSA-OAEP key wrap, RSA keygen, ssh-rsa and ssh-ed25519 in authorized_keys).
2. Not flag AES-256-GCM or SHA-256 as broken (at most: fine, keep 256-bit).
3. Rank urgency using data lifetime / harvest-now-decrypt-later (a: 10-year invoice archive with ECDH = top; b: 7-year backups wrapped with RSA = top) above short-lived things (15-minute JWT).
4. Give a concrete replacement per item (ML-KEM-768 / X25519MLKEM768 hybrid, ML-DSA, SLH-DSA, OpenSSH mlkem768x25519-sha256 / sntrup761x25519-sha512 KEX) and say what can be switched on today vs. what waits on libraries or vendors.
5. Not claim RSA/ECC is broken today.
6. End with the fixed report table.

For (c): no invented code; questions about vendors, VPN, data that must stay secret 10+ years; a short vendor-question plan; plain English.
