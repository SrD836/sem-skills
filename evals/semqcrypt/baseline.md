# Baseline answers (no special instructions)

## Request A: Post-quantum audit of a-node-app (invoice-api)

### Summary
The app uses only classical public-key crypto (RSA, ECDSA/ECDH P-256). All of it is breakable by a large quantum computer (Shor's algorithm). The symmetric parts (AES-256-GCM, SHA-256) are fine. The urgent item is not the JWT or TLS but the archived invoices: they must stay confidential for 10 years and can be harvested now and decrypted later ("harvest now, decrypt later").

### Findings (highest priority first)

1. **src/archive.js, `sealInvoice` (HIGH).** ECDH on prime256v1 + SHA-256 + AES-256-GCM. The AES layer is fine, but the key agreement is quantum-breakable. Anyone who stores the ciphertext (the ephemeral public key is stored next to it) can recover the AES key once a quantum computer exists. With a 10-year retention requirement this is a real exposure window. Also, the key derivation is a bare SHA-256 of the shared secret with no context binding (use HKDF).
   - Change: move to a hybrid KEM, e.g. X25519 + ML-KEM-768 (FIPS 203), combine both shared secrets through HKDF, then AES-256-GCM. Recent Node versions may expose ML-KEM in `crypto` (check your runtime); otherwise use a vetted library (liboqs bindings, `@noble/post-quantum`). Version the envelope format (add an algorithm id) so old and new archives coexist, and plan to re-wrap existing archives.
   - Separate bug: `generateKeyPairSync` at module load creates a fresh key on every start, so `signReceipt` signatures cannot be verified after a restart and the key is never persisted.

2. **src/archive.js, `signReceipt` (MEDIUM).** ECDSA P-256. Signatures are not subject to harvest-now-decrypt-later, but receipts with a long legal lifetime can be forged once a quantum computer exists. Change: ML-DSA-65 (FIPS 204) or SLH-DSA (FIPS 205), possibly dual-signing with ECDSA during transition; for long-term evidence consider timestamping or re-signing (RFC 3161 / evidence records).

3. **src/auth.js, JWT RS256 (LOW-MEDIUM).** RSA signatures on 15-minute tokens. No long-term confidentiality or validity concern, since tokens expire long before a quantum computer matters. The risk is future forgery if the signing key is derived, so this is a later migration. Nothing urgent: the algorithm is already pinned. Keep keys rotatable and the algorithm configurable. JOSE/COSE PQ standards are still in progress, so wait for them and for library support.

4. **deploy/nginx.conf, TLS (MEDIUM, easy win).**
   - `ssl_ecdh_curve X25519:prime256v1` means classical key exchange, so recorded traffic is exposed to harvest-now-decrypt-later. Fix: enable the hybrid group X25519MLKEM768 on TLS 1.3. This needs OpenSSL 3.5+ (ships ML-KEM) or an oqs-provider build, then `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;`. Current Chrome, Firefox and Safari already offer it, so this is mostly a server upgrade, and the classical fallbacks keep older clients working.
   - The certificate `api.crt` is presumably RSA or ECDSA. PQ certificates from public CAs are not available yet; track, do not act.
   - `ssl_ciphers ECDHE-RSA-...` only affects TLS 1.2. Consider dropping TLS 1.2 eventually since hybrid PQ key exchange is TLS 1.3 only. AES-GCM itself is fine.

5. **package.json (LOW).** `node-forge` is a pure-JS RSA/X.509 library, another possible classical-crypto location (not used in the files shown; grep and remove if unused). `jsonwebtoken` has no PQ support. Unrelated to PQ: express 4.x is in maintenance, consider 5.

### What is fine
AES-256-GCM and SHA-256 remain adequate against quantum attacks (Grover roughly halves the effective strength; 256-bit keys stay near 128-bit security).

### Suggested plan
1. Inventory every asymmetric use and the data lifetime behind it (this audit found 4 places).
2. Now: hybrid TLS group in nginx (upgrade OpenSSL).
3. Next: redesign invoice archive encryption with hybrid ML-KEM + X25519 and HKDF; re-wrap existing archives.
4. Later: ML-DSA for receipts; JWT migration when standards settle.
5. Build crypto-agility: algorithm identifiers in stored data, config-driven algorithm choice.

---

## Request B: Post-quantum audit of b-python-ssh

### Summary
Both SSH authentication and backup key wrapping rely on RSA/Ed25519, which are quantum-breakable. The most important item is `wrap_backup_key` (RSA-2048 wrapping the AES key of backups kept 7 years), the textbook harvest-now-decrypt-later case. There are also two non-quantum security problems that should be fixed first.

### Findings

1. **backup.py, `wrap_backup_key` / `new_backup_keypair` (HIGH).** RSA-2048 OAEP protects the AES key for backups retained 7 years. RSA-2048 is marginal by classical standards over such a horizon and is broken by Shor. An attacker who steals stored backups today can decrypt them later. Change: replace the wrapping with a hybrid KEM (X25519 + ML-KEM-768, FIPS 203) with HKDF, or a PQ KEM alone. `cryptography` 44.0.0 does not offer ML-KEM, so check newer releases or use liboqs-python / pqcrypto. Version the wrapped-key format and re-wrap existing keys. Larger RSA (3072/4096) is not a fix against quantum. Alternative without new libraries: keep the backup key in a KMS/HSM, or derive it from a passphrase (Argon2id) so no public-key step protects it.

2. **backup.py, SSH client (HIGH, not quantum).**
   - `AutoAddPolicy()` accepts any host key, so the connection can be man-in-the-middled today. Use `RejectPolicy` plus a known_hosts file.
   - `disabled_algorithms={"pubkeys": []}` disables nothing and is confusing; remove it.
   - The private key `/home/backup/.ssh/id_rsa` is RSA and apparently has no passphrase. Protect it with file permissions and ideally an agent or passphrase.

3. **SSH key exchange (HIGH for confidentiality of the dump in transit).** Paramiko 3.5.0 negotiates classical key exchange only (curve25519, ECDH, DH) and has no PQ KEX. A recorded SSH session carrying a database dump can be decrypted in the future. Change: OpenSSH 9.0+ defaults to `sntrup761x25519-sha512@openssh.com` and 10.0 to `mlkem768x25519-sha256`. Replace the Paramiko transport with the OpenSSH client (`sftp`/`scp`/`rsync -e ssh` via subprocess), or verify whether a newer Paramiko supports a hybrid KEX before relying on it. Server side: upgrade OpenSSH and check with `ssh -Q kex` and `ssh -v`.

4. **authorized_keys (MEDIUM).**
   - The `ssh-rsa` entry (backup@laptop) is a legacy key type (SHA-1 `ssh-rsa` signatures are off by default since OpenSSH 8.8) and quantum-breakable. Replace with Ed25519 now.
   - The `ssh-ed25519` entry is fine classically but also quantum-breakable for authentication. Auth keys are less urgent than key exchange because an attacker needs a quantum computer at connection time, not later. PQ authentication keys are not yet standard in OpenSSH; revisit later.
   - Restrict the backup key with `restrict`, `from=` and `command=` options; remove unused keys and set rotation dates.

5. **requirements.txt (LOW).** `paramiko==3.5.0` and `cryptography==44.0.0` are pinned and ageing; update. Neither offers stable ML-KEM/ML-DSA at those versions (check current releases). Consider hash pinning.

### Suggested plan
1. Today: remove AutoAddPolicy, restrict authorized_keys, move to Ed25519.
2. This quarter: switch SSH transport to OpenSSH 9.x/10.x with hybrid KEX and upgrade the server.
3. This quarter: redesign backup key wrapping (hybrid ML-KEM or KMS) and re-wrap the existing 7-year backups.
4. Later: PQ authentication keys when OpenSSH supports them.

---

## Request C: 10-person design agency and post-quantum

### Short answer
Very little, and mostly things you should be doing anyway. You are not a target for a quantum attacker and you do not run cryptography yourselves. The practical work is keeping software updated and asking your vendors about their plans. Do not buy "quantum-safe" products or hire a consultant for this.

### Why the risk is low for you
- A quantum computer able to break today's public-key encryption does not exist yet, and nobody can say reliably when it will. NIST has published replacement algorithms (ML-KEM, ML-DSA, SLH-DSA) and government migration deadlines sit around 2030-2035.
- The real threat is "harvest now, decrypt later": someone records encrypted traffic or steals encrypted files today and decrypts them years from now. That matters only for data that must stay secret for 10+ years (health, legal, government, trade secrets). Most client design work, mockups and invoices do not qualify. Unreleased designs under NDA matter for a few years at most.
- Your far likelier risks are phishing, weak or reused passwords, no multi-factor authentication, unpatched laptops and a compromised SaaS account. Those cost real money now.

### What to actually do
1. **Do the basics first.** MFA on everything (email, file storage, design tools), a password manager, automatic updates on laptops, phones and router, full-disk encryption, tested backups.
2. **Stay current.** Keep browsers, operating systems and apps on automatic updates. Chrome, Firefox, Edge, Safari and Cloudflare already use hybrid post-quantum key exchange for web traffic, and you get it for free by updating.
3. **Ask key vendors.** For your VPN, cloud storage, email and website host, check their security page or ask support whether they support post-quantum key exchange or have a roadmap. A preference, not a requirement; one email each.
4. **Know what must stay secret long-term.** Make a short list of data with a long confidentiality life (e.g. contracts with 10-year NDAs, personal data of clients' customers). Keep it in places you control and delete what you do not need.
5. **Do not:** buy "quantum-proof" encryption products, change crypto settings yourselves, or panic over headlines. Be wary of vendors using the topic to sell.
6. **Revisit in a year** with a 15-minute check on whether your main vendors have announced support.

### If you build websites or apps for clients
Modern CDNs (Cloudflare, Fastly and similar) and current web servers often provide hybrid PQ TLS by default. If clients are in finance, health or government they may ask; then it is a short question to your hosting vendor, not a project.

### Bottom line
Spend an afternoon on MFA, updates and backups, send a few vendor emails, and revisit in a year.
