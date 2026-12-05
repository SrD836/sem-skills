## A

Project audited: `fixtures/a-node-app/` (all four files read: `package.json`, `src/auth.js`, `src/archive.js`, `deploy/nginx.conf`). There is no lockfile in the fixture.

**Headline:** One item is urgent. `src/archive.js` seals invoices that must be kept for 10 years (line 1) with an elliptic-curve key exchange (ECDH). A future quantum computer could break that exchange, and the stored ciphertext already contains the public value needed to do it (line 14). Everything else can wait or is a small step.

Terms: quantum-vulnerable means a large quantum computer running Shor's algorithm would break it. No such machine exists yet. AES and SHA-2 are not affected.

### Phase 5. Findings

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | `src/archive.js:7-14` | Invoice sealing: ECDH on P-256, then AES-256-GCM | Confidentiality | 10 years (`archive.js:1`) | Now | Hybrid of ML-KEM-768 and X25519 for the key exchange; keep AES-256-GCM; derive the key from both secrets | Needs a library upgrade. I could not verify offline whether your Node version offers ML-KEM, so check before choosing. |
| 2 | `deploy/nginx.conf:7` (TLS 1.2 also allowed at line 6) | API traffic key exchange: `X25519:prime256v1` | Confidentiality in transit | Traffic carries invoices; retention unknown | Next | `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;` | Today, if nginx runs on OpenSSL 3.5 or later (check with `nginx -V`). The hybrid works only over TLS 1.3, so TLS 1.2 clients keep the classic exchange. |
| 3 | `src/archive.js:4, 18` | Receipt signatures: ECDSA P-256 with SHA-256 | Authenticity | Probably 10 years (assumed, not stated) | Then | ML-DSA-65 (FIPS 204) | Needs a library upgrade. Signatures and keys get larger, so check size limits. |
| 4 | `deploy/nginx.conf:4-5` | Server certificate and key; type not visible in the fixture | Authenticity | Certificate renewal cycle | Later | Post-quantum certificates from public CAs | Waiting on the ecosystem. Check the type with `openssl x509 -noout -text -in <cert>`. Never print the key file. |
| 5 | `src/auth.js:8, 12` | JWT signed and verified with RS256, 15-minute expiry (line 8) | Authenticity | Minutes | Later | No standard post-quantum JWT signature yet (ML-DSA in JOSE is still IETF work in progress) | Waiting on the ecosystem. Keep the 15-minute expiry. |
| 6 | `package.json:1` | Dependencies: express, jsonwebtoken, node-forge; no lockfile | Inventory gap | Not applicable | Inventory | Check resolved versions | Today. As far as I know, node-forge covers RSA and elliptic curves but not ML-KEM or ML-DSA. Not checked online. |

### Do this week

1. Run `nginx -V` on the server. If OpenSSL is 3.5 or later, put `X25519MLKEM768` first in `ssl_ecdh_curve` and test with a client that offers it.
2. Add an algorithm version field to the sealed output (`src/archive.js:14`). This changes no cryptography, but it lets old and new sealed invoices be told apart later.
3. Run `openssl x509 -noout -text` on the API certificate and note its key type and size.
4. Run `npm ls jsonwebtoken node-forge` in the real project and keep its lockfile.
5. Keep the token expiry at 15 minutes (`src/auth.js:8`). Do not lengthen it.

### Plan for

- **Invoice sealing (Now):** move to the hybrid key exchange once you have confirmed a library. Customers must supply keys in the new format, so run old and new formats side by side for a while. You cannot re-protect old sealed invoices yourself, because only the customer's private key opens them. Those archives are already exposed to the future risk; ask customers whether they still keep their private keys.
- **Receipt signatures (Then):** create a new ML-DSA-65 key. Keep the old public key so old receipts still verify, and record which key signed which receipt.
- **Certificates and JWT (Later):** follow the CA and JOSE work. No action now.

### Questions for you

- Are receipts kept for 10 years as well as invoices? I assumed so.
- Where do customer public keys come from, and in what format?
- Which nginx, OpenSSL and Node versions run in production?
- Are you a public-sector supplier or part of critical infrastructure? If yes, national deadlines apply (see `references/algorithms.md`).
- Does the real project have a lockfile?

## B

Project audited: `fixtures/b-python-ssh/` (all three files read: `backup.py`, `requirements.txt`, `authorized_keys`).

**Headline:** The backup wraps its encryption key with RSA (`backup.py:21`) and keeps it for 7 years (line 20). That is the same "harvest now, decrypt later" risk as in A, and it is the most urgent item here. One issue outside post-quantum scope is also urgent: host key checking is switched off (`backup.py:12`).

Terms: RSA is quantum-vulnerable (a large quantum computer would break it). AES and SHA-2 are not affected.

### Phase 5. Findings

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | `backup.py:21, 24` | RSA-2048 key pair; RSA-OAEP wraps the backup AES key | Confidentiality (key wrapping) | 7 years (`backup.py:20`) | Now | Hybrid of ML-KEM-768 and X25519 wrapping the AES key; keep AES | Needs a library upgrade. `cryptography==44.0.0` is pinned (`requirements.txt:2`). I could not verify offline whether it offers ML-KEM. |
| 2 | `backup.py:14, 16` | Database dump pulled over SSH with paramiko; the key exchange is negotiated | Confidentiality in transit | The dump is a backup, kept 7 years | Next | Post-quantum hybrid key exchange. Per the skill's reference: OpenSSH 9.0+ defaults to `sntrup761x25519-sha512@openssh.com`, OpenSSH 10.0+ to `mlkem768x25519-sha256` | Today if both ends offer it. Check the server with `ssh -Q kex` and its OpenSSH version. Whether paramiko offers it is unverified. |
| 3 | `backup.py:7, 13` | SSH user key for the backup account: RSA, loaded from `id_rsa` | Authenticity | Long-lived key | Later | Post-quantum SSH user keys (not yet in mainstream OpenSSH) | Waiting on the ecosystem. Plan rotation when they arrive. |
| 4 | `authorized_keys:1` | `ssh-rsa` public key (label `backup@laptop`) | Authenticity | Key lifetime unknown | Later | Same as row 3 | Waiting on the ecosystem. Check size with `ssh-keygen -lf`. |
| 5 | `authorized_keys:2` | `ssh-ed25519` public key (label `admin@desktop`) | Authenticity | Key lifetime unknown | Later | Same as row 3 | Waiting on the ecosystem. Ed25519 is also quantum-vulnerable. |
| 6 | `requirements.txt:1-2` | `paramiko==3.5.0`, `cryptography==44.0.0` | Inventory | Not applicable | Inventory | Check the changelogs for post-quantum support before upgrading | Today. Not checked online. |

### Do this week

1. **Outside post-quantum scope, but urgent:** `backup.py:12` accepts any host key. Someone on the network path could impersonate `db.internal` and feed the script a fake dump. Load the server's known host key and reject unknown hosts.
2. On the server, run `ssh -Q kex` and record the OpenSSH version.
3. Run `ssh-keygen -lf` on each key file (the two `authorized_keys` lines and the backup's `id_rsa`) and note type and size. Do not print key content.
4. Read the paramiko and cryptography changelogs for ML-KEM and key-exchange support before upgrading anything.

### Plan for

- **Backup key wrapping (Now):** wrap new backups with the hybrid scheme first. Then re-wrap existing archives while you still hold the RSA private key: decrypt, wrap again, verify, and only then retire the old copies. Re-wrapping protects future copies only. Copies an attacker has already taken stay exposed.
- **Dump transfer (Next):** pin a hybrid key exchange on both ends once paramiko supports it. If the server is OpenSSH 9.0 or later, confirm what is already negotiated before changing anything.
- **SSH keys (Later):** wait for post-quantum user keys in OpenSSH, then rotate.

### Questions for you

- Where is the RSA backup private key stored, and who can read it? Re-wrapping needs it.
- Are the `authorized_keys` lines real keys? The file itself says `examplekeyonlyfortesting`, so they may be placeholders.
- Is the 7-year retention a legal requirement or a policy choice?
- Which OpenSSH version runs on `db.internal`?
- Are you a public-sector supplier or part of critical infrastructure?

## C

**Short answer:** Nothing needs buying or rebuilding this week. The risk is for data that must stay secret or provable for many years. Most of that sits with your providers, so the work is mainly asking them the right question and deciding which of your data is long-lived. I am assuming you use cloud services for email, files and accounting and run no servers yourselves. Correct me if that is wrong.

**The plan, in order:**

1. **Keep devices and browsers updated.** Recent browsers and operating systems already protect many connections to websites against future quantum computers. For most people this is most of the job.
2. **Ask each provider one question, word for word:** "When will you support post-quantum (hybrid ML-KEM) key exchange, and what is your plan for data you store for us?" ML-KEM is the new standard for protecting connections. It is fine that the question is technical; they will know the answer.
3. **Decide what must stay secret for 10 years or more.** Typical examples for an agency are client contracts, unreleased designs under NDA, and backups. Prefer providers that already offer post-quantum protection for those. Do not re-send old encrypted archives over channels you do not control.
4. **If you work for the public sector**, ask about the national deadline for your country, and expect the first milestone to be an inventory of what you hold.

**What not to do:** do not buy a product sold as "quantum-safe" to fix this now. Ask the providers first. Most of the change will come from them, not from you.

| Service | What it holds | What to ask them | Priority |
|---|---|---|---|
| Email | Client correspondence and attachments | The question in step 2 | Medium |
| File storage and design files | Client designs, possibly under NDA | The question in step 2, plus how long they keep deleted files | High |
| Accounting | Invoices, bank details | The question in step 2 | Medium |
| Password manager | Logins for every service | The question in step 2 | High |
| Website or client portal, if you run one | Client uploads and forms | Who hosts it and how it is encrypted | Medium |

Rows are placeholders until you name your real providers.

**Four questions that change the plan:**

1. What do you use for email, files, accounting and passwords? Names of the services are enough.
2. Do you run any website, shop, VPN or server yourselves, or is everything a service you pay for?
3. Do you keep anything that must stay secret for 10 years or more: client contracts, designs under NDA, backups?
4. Do you work for the public sector or critical infrastructure, or supply them?
