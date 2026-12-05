## A

Nothing in this project is broken today. Several pieces use cryptography that a large quantum computer (running Shor's algorithm) could break one day. No such machine exists yet. Those pieces are "quantum-vulnerable", and the order in which you fix them matters.

### Inventory (every hit)

Files read: `package.json`, `src/auth.js`, `src/archive.js`, `deploy/nginx.conf`.

- `src/archive.js:1`: comment says invoices are archived for **10 years** (legal requirement) and encrypted for the customer.
- `src/archive.js:7-9`: key agreement with ECDH on P-256 (`prime256v1`): `createECDH` plus `computeSecret` with the customer's public key. This is the "harvest now, decrypt later" item.
- `src/archive.js:10-13`: the shared secret becomes an AES-256-GCM key. AES-256 and SHA-256 are fine. The weak link is how the key is agreed, not the cipher.
- `src/archive.js:4`: P-256 key pair via `generateKeyPairSync('ec')`.
- `src/archive.js:18`: `crypto.sign('sha256', ..., privateKey)` is an ECDSA P-256 signature on receipts.
- `src/auth.js:8` and `:12`: JWTs signed and verified with RS256 (RSA). Tokens live 15 minutes (`expiresIn: '15m'`).
- `src/auth.js:4-5`: RSA key pair read from `JWT_KEY_PATH` and `JWT_PUB_PATH`. The files are not in the project, so key size is unknown.
- `deploy/nginx.conf:6`: TLS 1.2 and 1.3 both enabled.
- `deploy/nginx.conf:7`: `ssl_ecdh_curve X25519:prime256v1`. These are classical curves, so key exchange is quantum-vulnerable.
- `deploy/nginx.conf:8`: only `ECDHE-RSA-...` suites, which suggests an RSA certificate. That is an inference: the certificate file (`deploy/nginx.conf:4`, `/etc/ssl/certs/api.crt`) is not in the project.
- `package.json:1`: `jsonwebtoken ^9.0.2` (RS256 only, no post-quantum signature support), `node-forge ^1.3.1`, `express ^4.21.0`. I found no use of `node-forge` in the source files here, so it may be unused. Please check. No dependency offers ML-KEM or ML-DSA.
- Safe, not flagged: AES-256-GCM, SHA-256.

### Classification and priority

1. **Now: invoice encryption (`src/archive.js:7-13`).** It protects data that must stay confidential for 10 years. Someone could record the ciphertext today and decrypt it when a quantum computer exists. That is the clearest "harvest now, decrypt later" case here.
2. **Next: TLS key exchange (`deploy/nginx.conf:6-7`).** Traffic carries invoice data. A hybrid group is often a one-line change.
3. **Then: receipt signatures (`src/archive.js:17-19`).** The receipt signature is ECDSA, and receipts may need to be verifiable for years. How long is unknown, so I'm asking below.
4. **Later: JWTs (`src/auth.js`).** 15-minute tokens only matter once a quantum computer exists. A recorded token has expired long before then. This follows the ecosystem (libraries and standards).
5. **Later: the RSA certificate (`deploy/nginx.conf:4`, inferred).** A short-lived server certificate matters once a quantum computer exists. Publicly trusted post-quantum certificates are not available yet.

### Report

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | `src/archive.js:7-9` | ECDH P-256 key agreement for invoices | Confidentiality | 10 years (stated, `archive.js:1`) | Now | Hybrid key encapsulation: ML-KEM-768 + X25519 (ML-KEM-1024 if you want extra margin), then AES-256-GCM as now. Needs a customer-side key format change. | Library upgrade (Node has no built-in ML-KEM in the code I can see; evaluate a maintained library such as `liboqs` bindings, or check your Node version) |
| 2 | `deploy/nginx.conf:7` | `X25519:prime256v1` key exchange | Confidentiality in transit | Unknown (invoice traffic) | Next | `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;` and keep TLS 1.3 on | Today, if nginx is built with OpenSSL 3.5 or later; otherwise after an upgrade |
| 3 | `deploy/nginx.conf:6,8` | TLS 1.2 allowed; ECDHE-RSA suites only | Confidentiality in transit | Unknown | Next | Hybrid groups work only on TLS 1.3. Plan to drop TLS 1.2 once old clients are gone. Test with logs first. | Plan for |
| 4 | `src/archive.js:4,18` | ECDSA P-256 receipt signature | Authenticity | Unknown | Then | ML-DSA-65 (SLH-DSA if receipts must be verifiable for decades) | Library upgrade |
| 5 | `src/auth.js:8,12` | RS256 JWT, 15 min | Authenticity | 15 minutes | Later | ML-DSA in JWT/JOSE is still an IETF work in progress. Keep tokens short-lived. | Waiting on the ecosystem |
| 6 | `deploy/nginx.conf:4,8` | RSA certificate (inferred) | Authenticity | Renewal period | Later | Post-quantum certificates from a public CA | Waiting on the ecosystem |
| 7 | `package.json:1` | `jsonwebtoken`, `node-forge` | Libraries | n/a | Housekeeping | Remove `node-forge` if unused; no post-quantum support in either | This week |

### Do this week
1. Confirm which OpenSSL your nginx uses (`nginx -V`). If it is 3.5 or later, switch the line to `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;`, reload, and test with a current browser. Old clients keep working because the classical groups stay in the list.
2. Check whether `node-forge` is used anywhere; if not, remove it.
3. Find out which key types and sizes sit behind `JWT_KEY_PATH`, `JWT_PUB_PATH` and `api.crt`. Use `openssl x509 -noout -text` for the type and size, and do not print the keys.
4. Write down how the customer's public key reaches you (`customerPublicKey`), because step 1 of the plan below changes it.

### Plan for
- Redesign invoice sealing as a hybrid (X25519 + ML-KEM-768) with a proper key-derivation function instead of a bare SHA-256 of the shared secret. This is the high-value change. It touches customers' keys, so version the format and decrypt old invoices with the old path.
- Re-encrypt or re-wrap already archived invoices. Anything archived with ECDH today could already be sitting in someone's copy, so the sooner new invoices use the hybrid, the less exposure builds up.
- Signatures (receipts, JWTs) follow library and standards support. Do not rush them.
- Drop TLS 1.2 after checking client logs. Run RSA and any new certificates side by side so you do not break clients.

### Questions for you
- How long must signed receipts stay verifiable?
- Who holds the customer keys, and can you change their format?
- What key types do the JWT keys and `api.crt` use, and which OpenSSL is nginx built against?
- Is anything else in front of nginx (a CDN or load balancer) that terminates TLS? That would be vendor-managed and outside this repo.

## B

Nothing here is broken today. The code and keys use RSA and an elliptic-curve key (Ed25519), which a large quantum computer could break one day. No such machine exists yet.

### Inventory (every hit)

Files read: `backup.py`, `requirements.txt`, `authorized_keys`.

- `backup.py:1`: nightly database dump pulled over SSH and "stored encrypted".
- `backup.py:7`: `KEY_FILE = "/home/backup/.ssh/id_rsa"`. An RSA SSH private key, outside this project. Key size unknown.
- `backup.py:13`: `paramiko.RSAKey.from_private_key_file` loads that RSA key for SSH login (authenticity).
- `backup.py:14`: `disabled_algorithms={"pubkeys": []}` disables nothing. It does not affect this audit.
- `backup.py:19-21`: `wrap_backup_key` encrypts the AES backup key with **RSA-OAEP** (SHA-256). Comment at `backup.py:20`: backups are kept for **7 years**.
- `backup.py:23-24`: new backup key pair is **RSA-2048** (`rsa.generate_private_key`, `key_size=2048`).
- `authorized_keys:1`: `ssh-rsa` key for `backup@laptop` (RSA, size not readable from the placeholder text).
- `authorized_keys:2`: `ssh-ed25519` key for `admin@desktop`. Elliptic-curve, so also quantum-vulnerable for authentication.
- `requirements.txt`: `paramiko==3.5.0`, `cryptography==44.0.0`. I can't confirm from the project that either supports ML-KEM or ML-DSA; I'd treat both as classical-only until the release notes say otherwise.
- Out of scope but worth a line: `backup.py:12` uses `AutoAddPolicy`. The file says it is a deliberately insecure test fixture, so I am not flagging it as a finding. It would be a real problem in production.
- Safe, not flagged: AES (the backup key itself), SHA-256.

### Classification and priority

1. **Now: the wrapped backup key (`backup.py:19-24`).** Anyone who stores a copy of the encrypted backups and the wrapped key could decrypt them later if RSA falls. Backups live 7 years, which is inside the window where this could matter. RSA-2048 is also the weakest classical setting here (RSA-2048 is deprecated after 2030 in NIST IR 8547).
2. **Next: the SSH connection's key exchange.** The dump travels over SSH. The key exchange is negotiated between `paramiko` and the server's OpenSSH. Hybrid post-quantum exchange is a server and client setting, not something in this code. The server side is the cheap part (see below). Paramiko 3.5.0 may not offer it, so test with `ssh -Q kex` on the server and check Paramiko's notes.
3. **Then: SSH login keys (`backup.py:13`, `authorized_keys:1-2`).** These prove who is logging in. Someone who can break the key during a session needs a quantum computer at that time, so this is authenticity, not stored-data exposure. Mainstream OpenSSH does not yet support post-quantum user keys. This waits on the ecosystem.

### Report

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | `backup.py:19-21` | RSA-OAEP wrapping the AES backup key | Confidentiality | 7 years (`backup.py:20`) | Now | Wrap the key with hybrid ML-KEM-768 + X25519 (or at least ML-KEM-768). Keep AES-256 for the data. | Library upgrade (`cryptography` 44.0.0 does not show ML-KEM in the project; add a maintained library or `liboqs`) |
| 2 | `backup.py:23-24` | RSA-2048 key pair generation | Confidentiality | 7 years | Now | Stop generating new RSA keys for this. Move to the same hybrid scheme. As an immediate stop-gap, a larger RSA key does not fix the quantum risk, so do not rely on it. | Library upgrade |
| 3 | Server SSH config (not in project) | SSH key exchange | Confidentiality in transit | The dump content (retained 7 years) | Next | `mlkem768x25519-sha256` (default from OpenSSH 10.0) or `sntrup761x25519-sha512@openssh.com` (default since OpenSSH 9.0). Check with `ssh -Q kex`. | Today on the server; client (`paramiko`) support unconfirmed |
| 4 | `backup.py:7,13`; `authorized_keys:1` | RSA SSH login key (`id_rsa`) | Authenticity | Key lifetime | Then | No post-quantum user key in mainstream OpenSSH yet. Meanwhile rotate keys and prefer Ed25519 only for hygiene; it is not quantum-safe either. | Waiting on the ecosystem |
| 5 | `authorized_keys:2` | Ed25519 SSH key | Authenticity | Key lifetime | Then | Same as above | Waiting on the ecosystem |
| 6 | `requirements.txt` | `paramiko 3.5.0`, `cryptography 44.0.0` | Libraries | n/a | Housekeeping | Pin and track newer releases for post-quantum support | Plan for |

### Do this week
1. Run `ssh -Q kex` on the backup server and on the machine that runs `backup.py`. If both list a hybrid method, the transport is already protected as long as both sides negotiate it. Report what you see.
2. Find where the wrapped backup keys and the matching private key are stored, and who can reach them.
3. Check the real size of `/home/backup/.ssh/id_rsa` (`ssh-keygen -lf`, never print the key).
4. Inventory how many old backups are wrapped with RSA, to size the re-wrap work.

### Plan for
- Build a hybrid key-wrapping step (ML-KEM-768 + X25519) for new backups, with a version marker, and keep the RSA path readable for old backups.
- Re-wrap the existing 7-year backup keys under the new scheme once it works. Re-wrapping is cheap because only the small AES key needs changing, not the data.
- Watch for post-quantum SSH user keys in OpenSSH and Paramiko. Do not promise dates; none are fixed.

### Questions for you
- Where is the backup RSA private key kept, and who can read it?
- Is the SSH server OpenSSH 9.0 or later, and which kex methods does it offer?
- Does Paramiko 3.5.0 negotiate hybrid kex with your server, or does it fall back to a classical exchange? I couldn't confirm this from the project.

## C

First, four short questions, because the right plan depends on them:

1. What do you use for email, files, accounting and passwords? (Names of the services are enough.)
2. Do you run any website, shop, VPN or server yourselves, or is everything a service you pay for?
3. Do you keep anything that must stay secret for 10 years or more (client contracts, designs under NDA, backups)?
4. Do you work for the public sector or critical infrastructure, or supply them?

Until you answer, here is a plan with my assumptions labelled. **Assumption:** a 10-person design agency, using paid services (email, cloud storage, design tools, accounting), no servers of your own, no public-sector clients.

Short version: nothing is broken today, nobody is asking you to rebuild anything, and for most agencies the job is small. Today's computers cannot be cracked by quantum machines because those machines are not yet big enough. The worry is mostly about information that someone copies now and unlocks years from now.

**What to do**

- **Keep devices and browsers updated.** Recent browsers and operating systems already use hybrid post-quantum protection with many websites, so this is most of the job. Turn on automatic updates for everyone's laptops and phones.
- **Ask each provider one question** (copy it as is; it is fine that it is technical): "When will you support post-quantum (hybrid ML-KEM) key exchange, and what is your plan for data you store for us?" Start with the providers that hold the things you care about most, usually cloud storage and email.
- **Long-lived secrets.** If something must stay secret for 10 years or more (client contracts, files under NDA, archived backups), prefer services that already offer post-quantum protection, and do not re-share old encrypted archives over channels you do not control.
- **If a client is public-sector or critical infrastructure:** tell me. National deadlines then apply (for example, Spain's national roadmap asks for an inventory and first pilots by 31 May 2027), and an inventory is usually the first step.

**What not to do:** do not buy "quantum-safe" products, hire a consultant, or start a project for this. A 15-minute email to your providers and keeping devices updated is the proportionate response.

| Service | What it holds | What to ask them | Priority |
|---|---|---|---|
| Cloud file storage (assumed) | Client designs, contracts, NDA material | The provider question above, plus "how is stored data protected long term?" | High |
| Email (assumed) | Client conversations, attachments | The provider question above | Medium |
| Password manager (assumed) | Every login you have | The provider question above; this one holds the keys to everything else | High |
| Accounting / invoicing (assumed) | Client and financial records, kept for years | The provider question above | Medium |
| Design tools and collaboration (assumed) | Work in progress | The provider question above | Low |

Send me your answers to the four questions and I'll replace the assumed rows with your real services.
