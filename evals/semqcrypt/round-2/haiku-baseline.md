## A

**Post-quantum readiness audit: `fixtures/a-node-app/`**

Files read: `package.json`, `src/auth.js`, `src/archive.js`, `deploy/nginx.conf`.

**Summary.** The project uses classical public-key cryptography everywhere: RSA-2048 for JWT signatures (RS256), ECDH P-256 plus ECDSA P-256 for invoice archives and receipts, and ECDHE with RSA certificates in nginx. None of it is post-quantum. AES-256-GCM and SHA-256 are fine and need no change. The most urgent item is `archive.js`, because invoices are kept for 10 years and an attacker can record encrypted traffic or stored data today and decrypt it later ("harvest now, decrypt later").

**Findings, by priority**

| Priority | File | What it uses | Quantum exposure | Action |
|---|---|---|---|---|
| 1 (now) | `src/archive.js` | ECDH P-256 to wrap a key for each sealed invoice (10-year retention) | High. Stored ciphertext can be recorded now and opened once a cryptographically relevant quantum computer exists. | Move to a hybrid KEM: X25519 + ML-KEM-768 (FIPS 203). Keep AES-256-GCM. Store an algorithm version with each sealed invoice so it can be re-wrapped later. |
| 1 (now) | `src/archive.js` | ECDSA P-256 receipt signatures | Medium. A forged signature matters only if someone relies on it after the break. Receipts with a 10-year life are still exposed. | Plan ML-DSA-65 (FIPS 204), or a hybrid signature if your library allows it. |
| 1 (correctness) | `src/archive.js` line 4 | `generateKeyPairSync` runs at module load | Not quantum, but it breaks the archive. Each process start creates a new signing key, so receipts signed before a restart cannot be verified with the exported `publicKey`. | Load a persistent key from a secrets store or KMS. Never generate it at import time. |
| 2 | `src/auth.js` | RS256 JWT signed with RSA (key from `JWT_KEY_PATH`) | Medium-low. Tokens expire after 15 minutes, so an old token is worth little. The real risk is the long-lived private key: if it is recovered, new tokens can be forged until it is rotated. | Shorten key lifetime and rotate it on a schedule. Track ML-DSA in JOSE/JWT (still a draft; `jsonwebtoken` has no PQ support yet). Do not change the algorithm yet. |
| 2 | `deploy/nginx.conf` | TLS 1.2/1.3, `ssl_ecdh_curve X25519:prime256v1`, ECDHE-RSA certificate | Key exchange: high for recorded sessions. Certificate signatures: low for now (authentication only). | Add the hybrid group `X25519MLKEM768` in the curve list. This needs an OpenSSL 3.5+ build of nginx. Check your build before changing the line. Certificates move when the public PKI supports PQ certificates. |
| 3 | `package.json` | `node-forge ^1.3.1` | Not a quantum issue. The file imports nothing from it. | Run `grep` for `node-forge`. If it is unused, remove it. If it is used, keep it updated. |

**Things that are fine and should stay**
- AES-256-GCM with random 12-byte IVs and auth tags: symmetric crypto keeps about 128 bits of strength against Grover's algorithm.
- SHA-256 and HMAC-style hashing.
- JWT `algorithms` is pinned on verify (`['RS256']`), which blocks algorithm confusion.

**Timeline to plan around** (from NIST, not a prediction): FIPS 203, 204 and 205 were published in August 2024. NIST's draft IR 8547 plans to deprecate the quantum-vulnerable algorithms (RSA-2048, ECDSA P-256) in 2030 and disallow them in 2035. Data encrypted today for 10 years needs the PQ key exchange in place now.

**Recommended order**
1. Replace the key wrap in `archive.js` with a hybrid KEM and add an algorithm version field. This protects the archive from harvest-now-decrypt-later.
2. Fix the key generation at import time in `archive.js`.
3. Add `X25519MLKEM768` to nginx once the build supports it.
4. Rotate the JWT key on a schedule and plan the ML-DSA move.
5. Remove `node-forge` if nothing uses it.

**Not urgent:** changing the JWT algorithm this quarter, or any product that promises "quantum-safe" encryption with no standard behind it.

**Caveat.** This audit covers only the four files listed. I did not check the library versions for PQ support or the nginx build. Confirm both before you plan the work.

## B

**Post-quantum readiness audit: `fixtures/b-python-ssh/`**

Files read: `backup.py`, `requirements.txt`, `authorized_keys`.

**Summary.** The nightly backup pulls a 7-year backup over SSH, wraps an AES key with RSA-OAEP 2048, and generates RSA-2048 keypairs. All of that is quantum-vulnerable. The SSH session uses RSA key authentication, so the key exchange is also exposed. The most serious issue in this code is not quantum: `AutoAddPolicy` accepts any host key, so the dump can be intercepted or replaced in transit.

**Findings, by priority**

| Priority | File | What it does | Quantum exposure | Action |
|---|---|---|---|---|
| 0 (security, now) | `backup.py` line 12 | `AutoAddPolicy()` accepts unknown host keys without checking them | Not quantum. An attacker on the network can impersonate `db.internal` and replace the backup. | Load the known host key (`load_system_host_keys` or a pinned key) and use `RejectPolicy`. Remove the comment only after the fix. |
| 1 (now) | `backup.py` lines 19-21 | `wrap_backup_key`: RSA-OAEP 2048 encrypts the AES backup key. Retention is 7 years. | High. Harvest-now-decrypt-later applies. Whoever records the wrapped key today can unwrap it later. | Replace with a hybrid KEM (X25519 + ML-KEM-768). Or wrap keys in a KMS that has PQ support. Record the algorithm version in the backup metadata. |
| 1 (now) | `backup.py` lines 23-24 | `new_backup_keypair`: RSA-2048 | High, for the same reason. | Generate ML-KEM-768 keys with a library that supports them. Confirm the `cryptography` version you pin exposes ML-KEM before you rely on it. |
| 1 (now) | `backup.py` lines 13-14 | SSH authentication with RSA key `/home/backup/.ssh/id_rsa`, and the SSH key exchange | High for recorded transfers. The backup content travels over a session whose key exchange a quantum computer could break later. | Use a hybrid kex (`mlkem768x25519-sha256`, default in OpenSSH 10). Confirm paramiko supports it, or move the transfer to OpenSSH. Migrate the key to ed25519 now, and move to PQ signatures when OpenSSH ships them. |
| 2 | `authorized_keys` | One `ssh-rsa` key and one `ssh-ed25519` key | `ssh-rsa` (RSA-2048 or smaller, SHA-1 signature hash) is weak classically too. Ed25519 is quantum-vulnerable. | Remove the `ssh-rsa` line. Keep ed25519 for now. These are public keys, so they are not secret, but they show what needs to be rotated. |
| 2 | `backup.py` line 14 | `disabled_algorithms={"pubkeys": []}` | Not quantum. It disables nothing, so it misleads whoever reads it. | Remove it, or set the real list of algorithms you want to refuse. |
| 3 | `requirements.txt` | `paramiko==3.5.0`, `cryptography==44.0.0` (pinned) | Check the release notes for PQ key exchange (paramiko) and ML-KEM support (cryptography). | Upgrade both when a version with the needed support is confirmed. Do not assume the pinned versions have it. |

**Things that are fine and should stay**
- The AES-256 key used for the backup body (symmetric). It stays secure with a 256-bit key.
- OAEP with SHA-256 for RSA. The padding is sound; only the key size and the algorithm are the problem.

**Recommended order**
1. Fix host key verification (`AutoAddPolicy`). This is a live security bug and has nothing to do with quantum computers.
2. Move the AES key wrap and keypair generation to a hybrid KEM. Store the algorithm in the backup metadata so old backups can be re-wrapped.
3. Move the SSH transfer to a hybrid kex, and drop `ssh-rsa` from the server.
4. Upgrade `paramiko` and `cryptography` after confirming the PQ support in their release notes.

**Caveat.** I did not run the code or check the libraries' current release notes. Treat the version claims as things to verify.

## C

**What a 10-person design agency should do about post-quantum**

**Short answer.** Almost nothing you have to build yourselves. Most of the public-key crypto you use (browsers, email, cloud drives, Figma, Adobe, your VPN, your hosting) is run by vendors who will upgrade it. Your job is to know which of your data must stay secret for 10 years or more, and to check that your vendors are moving. Basic security (2FA, updates, backups, a password manager) protects you far more right now.

**Why it matters for you.** Recorded encrypted traffic or stored data can be decrypted later, once a quantum computer can break RSA and elliptic-curve crypto. That matters mainly for data that must stay private for many years: client contracts, financial records, NDA material, unreleased designs. Most of your daily traffic (a Zoom call, a file preview) does not need to stay secret for decades.

**What to do, in order**

1. **Make a list of the places you store or send sensitive data** (cloud drive, email, project tool, file transfer, VPN, website, backup service). A spreadsheet with one row per service is enough.
2. **Ask each vendor one question, in writing:** "Do you use post-quantum or hybrid key exchange in your TLS and storage, and when will that be on by default?" Keep the answers in the same spreadsheet. Note the date you asked.
3. **Choose vendors who answer with a plan.** Browsers (Chrome and Firefox) and major clouds already use hybrid key exchange by default. Prefer those. Ignore vendors who sell "quantum-proof" products with no standard behind them.
4. **Set a yearly review.** Once a year, one person checks the spreadsheet and the vendor answers. Ten minutes a year.
5. **Write down the deadline.** NIST plans to deprecate the vulnerable algorithms in 2030 and disallow them in 2035. Vendors will migrate before then. Your part is to stay on supported versions and to choose vendors who do.
6. **Keep your basics current.** Hardware keys or passkeys for admin accounts, a password manager, automatic updates, and tested backups. These are the risks that will hit you before quantum does.

**What not to do**
- Do not buy a "post-quantum" product because of the headline. Check whether the vendor uses a NIST standard (FIPS 203, 204, 205).
- Do not try to replace your own encryption. You do not run custom crypto.
- Do not panic-migrate client archives this year. Ask first, then act on the answers.

**Cost.** Mostly time: a few hours to build the spreadsheet and send the questions, then about 10 minutes a year. No new licences are needed.

**Caveat.** I cannot check the current status of any specific vendor from here. Verify the answers yourself before you rely on them.
