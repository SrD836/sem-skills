# semqcrypt: answers with the skill

---

## Request A: a-node-app (invoice-api)

Nothing here is broken today. Everything below is "quantum-vulnerable": a large enough quantum computer running Shor's algorithm would break it, and no such machine exists yet. The job is to fix things in the right order. AES-256-GCM and SHA-256 in this project are fine and are not flagged.

### Phase 1. Inventory (every hit)

| # | Where | Finding |
|---|---|---|
| 1 | `src/archive.js:7-10` | `createECDH('prime256v1')` plus `computeSecret(customerPublicKey)`: ECDH on P-256 used to derive the AES key that encrypts each invoice. |
| 2 | `src/archive.js:1` | Comment: invoices are archived for 10 years (legal requirement). This sets the data lifetime for item 1. |
| 3 | `src/archive.js:4` | `generateKeyPairSync('ec', { namedCurve: 'prime256v1' })`: P-256 key pair, used for item 4. |
| 4 | `src/archive.js:17-19` | `crypto.sign('sha256', ..., privateKey)`: ECDSA P-256 signature on receipts. |
| 5 | `src/auth.js:8,12` | JWT signed and verified with `RS256` (RSA), tokens expire in 15 minutes (`expiresIn: '15m'`). |
| 6 | `src/auth.js:4-5` | Reads the JWT private and public key from `JWT_KEY_PATH` / `JWT_PUB_PATH`. Key type and size are not in the repo (RS256 implies RSA). |
| 7 | `deploy/nginx.conf:7` | `ssl_ecdh_curve X25519:prime256v1;`: classic elliptic-curve key exchange only, no post-quantum hybrid group. |
| 8 | `deploy/nginx.conf:8` | `ECDHE-RSA-...` cipher suites: ECDHE key exchange plus RSA authentication (TLS 1.2 only; the `ssl_ciphers` line does not apply to TLS 1.3). |
| 9 | `deploy/nginx.conf:6` | `ssl_protocols TLSv1.2 TLSv1.3`: TLS 1.2 cannot use a post-quantum hybrid group. |
| 10 | `deploy/nginx.conf:4-5` | `api.crt` / `api.key`: certificate and key not in the repo. The ECDHE-RSA suites suggest an RSA certificate; type and size unknown. |
| 11 | `package.json` | `jsonwebtoken ^9.0.2` (no ML-DSA support in JOSE yet), `node-forge ^1.3.1` (RSA/EC only; no hit found for it in `src/`, so it may be unused), `express` (not crypto). |

### Phase 2 and 3. Classification and priority

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | `src/archive.js:7-14` | ECDH P-256 + AES-256-GCM invoice sealing | Confidentiality (key agreement) | 10 years (stated in `archive.js:1`) | **1 - Now** | ML-KEM-768 hybrid with X25519, then AES-256-GCM on the derived key (KEM + AES). ML-KEM-1024 if the invoices are very sensitive. | Needs a library upgrade/choice (see below). Design now. |
| 7 | `deploy/nginx.conf:7` | TLS key exchange without hybrid | Confidentiality in transit | Unknown: depends on what the API returns. Invoices and personal data are likely long-lived | **2 - Next** | `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;` | **Today**, if nginx is built with OpenSSL 3.5 or later. |
| 9 | `deploy/nginx.conf:6` | TLS 1.2 still enabled | Enables downgrade away from the hybrid group | n/a | **2 - Next** | Keep `TLSv1.2` only while old clients need it. Move to `TLSv1.3` only when you can. Run both until traffic logs show it is safe. | Today (check client logs first). |
| 4, 3 | `src/archive.js:4,17-19` | ECDSA P-256 receipt signatures | Authenticity | Unknown. If receipts must be verifiable for the 10-year retention, this belongs in priority 3 | **3 - Then** (or 4 if short-lived) | ML-DSA-65 now where a library exists, or SLH-DSA if they must stay verifiable for decades. | Waiting on ecosystem / library. Decide lifetime first. |
| 8, 10 | `nginx.conf:8,4-5` | RSA certificate / ECDHE-RSA authentication | Authenticity (short-lived, renewed) | Months | **4 - Later** | Follow the CAs and browsers. Post-quantum signatures in public TLS certificates are not available yet. | Waiting on ecosystem. |
| 5, 6 | `src/auth.js:8,12` | RS256 JWTs, 15 min | Authenticity (short-lived) | 15 minutes | **4 - Later** | Keep tokens short. ML-DSA in JOSE/JWT is still IETF work in progress. | Waiting on ecosystem. |
| 11 | `package.json` | `jsonwebtoken`, `node-forge` | Libraries | n/a | Housekeeping | Remove `node-forge` if unused. Watch release notes for ML-KEM/ML-DSA. | Anytime. |

Why item 1 first: this is the "harvest now, decrypt later" case. An attacker who stores the sealed invoices (and their `ephemeral` public keys) today can decrypt them once a quantum computer exists. The invoices must stay secret for 10 years, so the clock is already running. The ciphertext is what leaks; AES-256 itself is not the weak part, the ECDH that derives its key is.

### What to change, concretely

1. **`archive.js` sealing (priority 1).**
   - Replace "ECDH P-256 shared secret then SHA-256 as key" with a KEM: encapsulate to the customer's **ML-KEM-768** public key, ideally as a hybrid with X25519 (so it stays safe if either half holds), derive the AES-256 key with HKDF, keep AES-256-GCM as is.
   - Library: check your Node version first; recent Node releases are adding ML-KEM to `node:crypto`, but verify it in the docs for the version you run. If not available, use a maintained library (Open Quantum Safe `liboqs` bindings, or a maintained pure-JS implementation) after checking its version and maintenance status.
   - This needs the customer to hold an ML-KEM key (or the service to hold it on their behalf). That is a product decision, see questions.
   - Existing archives: every already-sealed invoice is protected only by P-256. Plan a one-off re-wrap of the stored ones (decrypt with your own keys where you can, re-seal with the new scheme).
   - Do not "fix" this by moving to a larger curve or RSA-4096: bigger classical keys do not help against Shor.
2. **nginx (this week).** If `nginx -V` shows OpenSSL 3.5+, set `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;`. Older clients fall back to X25519 automatically. Confirm with a recent browser or `openssl s_client -groups X25519MLKEM768`. If OpenSSL is older, upgrade the base image or package first.
3. **Receipts.** Decide how long receipts must remain verifiable. If 10 years, plan ML-DSA-65 (or SLH-DSA). Side note found while reading: the key pair on `archive.js:4` is generated every time the process starts, so receipt signatures cannot be verified after a restart. That is a design bug, not a quantum problem, but fix the key storage before choosing the new algorithm.
4. **JWTs.** Do nothing structural. Keep 15-minute expiry. Revisit when JOSE gets ML-DSA.

### Do this week
- Switch on `X25519MLKEM768` in nginx (after checking the OpenSSL version).
- Ask the customers/product owner whether invoices really need to stay confidential for 10 years after being sealed, and who holds the decryption key.
- Check the type and size of `api.key` and `JWT_KEY_PATH` with `openssl` (report type only).
- Remove `node-forge` if unused.
- Fix the per-start key generation in `archive.js:4`.

### Plan for
- KEM-based invoice sealing and re-wrapping of the existing archive.
- ML-DSA/SLH-DSA for receipts once lifetime and libraries are decided.
- Post-quantum certificates and JWTs: wait for CAs, browsers and JOSE standards. No dates promised.
- Theory vs practice: published theoretical papers on lattice schemes do not make ML-KEM or ML-DSA unsafe in practice. The standards bodies still recommend them, and hybrids are the hedge.

### Questions for you
- Who holds the customer's private key, and can customers receive an ML-KEM public key?
- How long must receipts stay verifiable?
- What do API responses contain, and how long must that stay secret?
- Is `node-forge` used anywhere outside the files I saw?
- OpenSSL version behind nginx, and what key type is `api.crt`?

---

## Request B: b-python-ssh (nightly backup)

Nothing here is broken today. RSA and Ed25519 are "quantum-vulnerable": a large enough quantum computer running Shor's algorithm would break them, and none exists yet. The AES-256 key mentioned in the code is fine.

### Phase 1. Inventory (every hit)

| # | Where | Finding |
|---|---|---|
| 1 | `backup.py:18-20` | `public_key.encrypt(aes_key, OAEP ...)`: the AES backup key is wrapped with RSA-OAEP (SHA-256). |
| 2 | `backup.py:19` | Comment: backups are kept for 7 years. |
| 3 | `backup.py:22-23` | `rsa.generate_private_key(..., key_size=2048)`: RSA-2048 key pair for the backup wrapping. |
| 4 | `backup.py:12` | `paramiko.RSAKey.from_private_key_file(KEY_FILE)`: SSH client authenticates with an RSA key. |
| 5 | `backup.py:7` | `KEY_FILE = "/home/backup/.ssh/id_rsa"`: key on disk, type RSA by name; size not in repo. |
| 6 | `backup.py:13` | `client.connect(...)` to `db.internal`: SSH key exchange is whatever paramiko negotiates. `disabled_algorithms={"pubkeys": []}` disables nothing. |
| 7 | `backup.py:15` | `sftp.get("/var/backups/db.sql.gz")`: the database dump travels over that SSH session. |
| 8 | `backup.py:11` | `AutoAddPolicy()`: accepts unknown host keys without checking. Not a quantum issue, but see side notes. |
| 9 | `authorized_keys:1` | `ssh-rsa` key (backup@laptop). |
| 10 | `authorized_keys:2` | `ssh-ed25519` key (admin@desktop). Ed25519 is an elliptic-curve signature, also quantum-vulnerable. |
| 11 | `requirements.txt:1-2` | `paramiko==3.5.0`, `cryptography==44.0.0`. As far as I know neither offers a post-quantum SSH key exchange or ML-KEM/ML-DSA; check their changelogs before relying on that. |

### Phase 2 and 3. Classification and priority

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1-3 | `backup.py:18-23` | RSA-2048 OAEP wrapping of the AES backup key | Confidentiality (key wrapping) | 7 years (`backup.py:19`) | **1 - Now** | Best short-term: wrap the AES key with a symmetric 256-bit key-encryption key (held in a KMS/HSM or offline), which is quantum-safe today. If the backup must be opened by a separate holder of a public key: ML-KEM-768 hybrid with X25519 (ML-KEM-1024 for the most sensitive). | Symmetric wrapping: today. ML-KEM: needs a library (liboqs or similar) since `cryptography` 44 has none. |
| 6, 7 | `backup.py:13-15` | SSH session key exchange carrying the DB dump | Confidentiality in transit | Contents of the dump: likely long-lived (unknown) | **2 - Next** | Use up-to-date OpenSSH on both ends. Default key exchange is `sntrup761x25519-sha512` since OpenSSH 9.0 and `mlkem768x25519-sha256` since 10.0. Check with `ssh -Q kex`. To get it from Python, call the OpenSSH `sftp`/`scp` client instead of paramiko, or check that your SSH library has added a hybrid group. | Today for OpenSSH; library-dependent for paramiko. |
| 4, 5, 9, 10 | `backup.py:7,12`, `authorized_keys:1-2` | RSA and Ed25519 SSH authentication keys | Authenticity | Long-lived keys, but an attacker needs a quantum computer in real time to use a forged signature | **4 - Later** | Follow OpenSSH. Post-quantum user-key signatures are not in mainstream OpenSSH yet. Meanwhile: retire `ssh-rsa` where you can (prefer Ed25519, rotate keys regularly), and restrict the backup key with `from=` and `command=` options in `authorized_keys`. | Waiting on ecosystem. |
| 8 | `backup.py:11` | `AutoAddPolicy` | not crypto-migration | n/a | Side note | `RejectPolicy` plus a pinned `known_hosts`. | Today. |

Why item 1 first: this is "harvest now, decrypt later". A stored copy of the wrapped key plus the encrypted backups can be opened by a future quantum computer, and 7 years is long enough for that to matter. Raising RSA to 3072 or 4096 does not help against Shor.

Why SSH key exchange second: the dump crosses the network once a night, and a recorded session could be decrypted later. It is also usually the cheapest fix, since an OpenSSH upgrade switches the hybrid on by default. The authentication keys come later because forging a login needs the quantum computer at the time of the attack, not years afterwards.

### What to change, concretely
1. **Key wrapping (priority 1).** Today: stop wrapping the AES key with an RSA public key; use a symmetric key-encryption key (AES-256) stored in a KMS, HSM or offline. Later or if you need public-key wrapping: ML-KEM-768 + X25519 hybrid via a maintained library. Re-wrap the existing 7-year archive: every existing backup key wrapped with RSA-2048 is exposed.
2. **SSH transport.** On `db.internal` and the backup host, update OpenSSH, then confirm with `ssh -Q kex` and `ssh -vv` that a `sntrup761x25519` or `mlkem768x25519` method is negotiated. If you keep paramiko, verify the negotiated kex (`transport.get_security_options().kex`); if it is only classic curve/DH, move the transfer to OpenSSH `sftp` for now.
3. **SSH keys.** Keep Ed25519, drop `ssh-rsa` (`authorized_keys:1`), restrict the key. Plan the switch to post-quantum authentication when OpenSSH ships it.
4. **Hygiene.** Replace `AutoAddPolicy`. Remove the no-op `disabled_algorithms` argument or use it to block weak algorithms.

### Do this week
- Move AES-key wrapping to a symmetric KEK (or at least inventory every wrapped key and where it lives).
- Check the OpenSSH versions on both ends and `ssh -Q kex`.
- Drop the `ssh-rsa` line from `authorized_keys` once the laptop has an Ed25519 key.
- Replace `AutoAddPolicy` with a pinned host key.
- Check the key size and type of `id_rsa` with `ssh-keygen -lf` (type only, never print it).

### Plan for
- Re-wrapping the existing 7 years of backup keys.
- ML-KEM wrapping if public-key wrapping is needed; ML-DSA/SSH signatures as OpenSSH and libraries support them.
- Upgrading or replacing paramiko for SSH transfers.
- Theory vs practice: published theoretical lattice attacks do not make ML-KEM/ML-DSA unsafe in practice; use hybrids as the hedge.

### Questions for you
- Who needs to decrypt the backups, and where is the RSA private key kept?
- Is the dump itself encrypted before it travels, or only the AES key wrapped?
- Is `db.internal` on a trusted network, or does the traffic cross the internet?
- How long does the data inside the dump need to stay secret?

---

## Request C: 10-person design agency (no code)

I cannot ask back, so here are the questions I would ask, then the plan assuming your answers are the typical ones you listed.

### Questions I would ask
1. What do you use for email, files, accounting and passwords? (Service names are enough.)
2. Do you run any website, shop, VPN or server yourselves, or is everything a service you pay for?
3. Do you keep anything that must stay secret for 10 years or more (client contracts, health or legal data, designs under NDA, backups)?
4. Do you work for the public sector or critical infrastructure, or supply them?

### Assumed answers
Google Workspace (email and files), a cloud accounting app, a password manager, a WordPress site on managed hosting, client files under NDA kept 10 years, no public-sector work.

### Short version
Nothing is broken today. "Post-quantum" means a future quantum computer could break today's public-key cryptography (RSA and elliptic curves). Symmetric encryption such as AES-256 and hashes such as SHA-256 are fine. You run no servers or code, so nearly all of this is your providers' job. Yours is to keep things updated and ask the right questions. Recent theoretical papers on lattice-based schemes do not change that advice: standards bodies still recommend ML-KEM and ML-DSA, and hybrids are the hedge.

### Plan in plain words
1. **Keep devices and browsers updated.** Recent browsers and operating systems already use hybrid post-quantum key exchange (X25519 combined with ML-KEM) with many websites. For most people this is most of the job. Update every laptop, phone and browser, and switch on automatic updates.
2. **Ask each provider one question:** "When will you support post-quantum (hybrid ML-KEM) key exchange, and what is your plan for data you store for us?" Ask first the ones that hold the long-lived secrets: Google Workspace (client NDA files, 10 years) and your backups. Then the accounting app, the password manager and the hosting company. Keep their written answers; that is your inventory.
3. **The 10-year NDA files are the real risk.** An attacker can copy encrypted data now and open it once a quantum computer exists ("harvest now, decrypt later"). So:
   - Prefer storage and transfer channels that already offer post-quantum protection, and ask Google what protects your files in storage and in transit.
   - Do not re-send old encrypted archives or contracts over channels you do not control. Send a link to a shared drive with access control instead of an attachment.
   - If you use encrypted email (S/MIME or PGP) or encrypted ZIP/PDF files: password-protected archives using AES-256 are fine if the password is long and shared separately; anything encrypted with someone's RSA or elliptic-curve public key (PGP, S/MIME) is the vulnerable kind.
   - Delete what you no longer have to keep. Data you no longer hold cannot be harvested later.
4. **WordPress on managed hosting.** Ask the host to confirm TLS 1.3 and when it will offer `X25519MLKEM768`. Certificates with post-quantum signatures are waiting on certificate authorities and browsers, and I will not promise a date. Nothing to do on your side beyond keeping WordPress, themes and plugins updated and logins protected by two-factor authentication.
5. **Password manager.** Ask whether vault sharing and sync use public-key cryptography and what the post-quantum plan is. Your master password and the vault encryption (symmetric) are not the weak part. Use a long master password.
6. **Not applicable:** no public-sector work, so no national deadline applies to you. If that changes, say so and I will add the relevant one. An inventory is usually the first milestone.

### Table (services instead of files)

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | Google Workspace (Drive/Gmail), vendor-managed | Client files under NDA, encrypted in transit and at rest by Google | Confidentiality | 10 years | **1 - Now (ask)** | Ask Google for their hybrid ML-KEM plan and how stored data is protected. Keep devices updated. Delete what you need not keep. | Provider question this month. |
| 2 | Backups of client files (vendor-managed or yours; unknown) | Archives of NDA work | Confidentiality | 10 years | **1 - Now (ask)** | Confirm what encrypts them and who holds the keys. Prefer AES-256 with a long secret you control. | This month. |
| 3 | Browsers and devices (laptops, phones) | Key exchange to websites | Confidentiality in transit | Varies | **2 - Next** | Update browsers/OS; automatic updates on. They already use hybrid post-quantum key exchange on many sites. | Today. |
| 4 | Cloud accounting app, vendor-managed | Financial records, sync over TLS | Confidentiality | Years (tax records) | **2 - Next (ask)** | Ask the vendor for the plan. | This quarter. |
| 5 | Password manager, vendor-managed | Vault sync and sharing | Confidentiality | Long | **2 - Next (ask)** | Ask the vendor. Long master password plus two-factor. | This quarter. |
| 6 | Encrypted email or files (S/MIME, PGP), if used | Public-key encryption of messages | Confidentiality | Up to 10 years | **2 - Next** | Avoid for long-lived NDA material for now. Use a shared drive with access control. | Check this month whether anyone uses it. |
| 7 | WordPress on managed hosting, vendor-managed | TLS to the public site; certificate | Authenticity + transit | Months | **4 - Later** | Ask host for TLS 1.3 and the hybrid group. Post-quantum certificates follow CAs and browsers. | Waiting on ecosystem. |
| 8 | Digital signatures on contracts (if you sign PDFs), vendor-managed | RSA/ECDSA signatures | Authenticity | Possibly 10 years | **3 - Then (ask)** | Ask your e-signature provider about long-term validation and post-quantum plans. | This year. |

### Do this week
- Turn on automatic updates on every device and browser.
- Send the one question above to Google, the accounting vendor, the password manager and the hosting company.
- List every place where client NDA files live (Drive, backups, laptops, email).

### Plan for
- Reviewing the providers' answers and moving long-lived NDA data to the ones with a credible plan.
- Cleaning out client data you no longer need to keep.

### Questions for you
- Where exactly do the 10-year files live, and who holds the backup keys?
- Does anyone use PGP or S/MIME?
- Do you sign contracts digitally, and with which service?
- Is anything on a self-run server or VPN that you did not mention?
