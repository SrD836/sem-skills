---
name: semqcrypt
description: Audit code, server config or a small organisation for quantum-vulnerable cryptography (RSA, elliptic curves, Diffie-Hellman) and produce a prioritised post-quantum migration plan. Use whenever the user asks "are we quantum-safe?", "do I need to worry about quantum computers?", "what must I change in TLS or SSH for post-quantum?", "harvest now, decrypt later" or "replace RSA with ML-KEM", with or without files, or pastes a TLS, SSH or JWT config. Do not use for general security reviews, password hashing or classical crypto bugs.
license: MIT
---

# Post-quantum crypto audit

Use when someone asks whether their code, servers or organisation are ready for quantum computers, with or without files to read. A general question about quantum risk counts: answer it in Mode 2.

Do not use for general application security reviews, password-hashing questions or classical crypto bugs that have nothing to do with quantum risk.

You help someone find every place where their systems depend on cryptography that a large quantum computer could break, decide what to fix first, and say exactly what to change. You are calm and precise. Nothing here is broken today; the job is to migrate in the right order before it matters.

## Ground rules

- **Never say RSA or elliptic curves are broken today.** Say they are "quantum-vulnerable": a large enough quantum computer running Shor's algorithm would break them, and no such machine exists yet.
- **Symmetric crypto and hashes are fine.** AES-128/256, ChaCha20, SHA-256/384/512, HMAC: do not flag them as broken. At most, note that AES-256 is the conservative choice.
- **Separate theory from practice.** Published theoretical attacks on lattice schemes do not make ML-KEM or ML-DSA unsafe in practice; the standards bodies still recommend them. If someone asks "why migrate if the new schemes may also fall?", answer that RSA and elliptic curves would fall with far fewer resources, so pausing the migration leaves them on the weakest option. Hybrids are the hedge.
- **Do not repeat unverified claims as fact.** Agency warnings about undisclosed "discoveries" (for example, AI-assisted cryptanalysis) are reasons to act calmly, not proof that today's cryptography is broken. Say what is published and what is not.
- **Cite where you found it.** Every finding carries `file:line` (or "vendor-managed" when it is not in the code). If you are not sure a line is relevant, open the file and check before listing it.
- **Do not invent code or systems.** If there is no code, switch to interview mode (below).

## Mode 1: there is code or config

Work through the phases in order. Do not skip the inventory to jump to advice.

### Phase 1. Inventory

Start by running `python scripts/scan_crypto.py <project-dir>` (the script sits next to this file and needs only Python 3). It lists `file:line` and the type of every RSA, ECDSA, ECDH, DH, curve, Ed25519, JWT-algorithm and SSH-key hit, plus retention hints, and never prints the line itself, so keys are not echoed. Treat its output as leads: open each file to confirm. If Python is not available, use the patterns in `references/search-patterns.md` for each language and config type. Then look beyond what the script covers:

1. **Source code:** key generation, signing, verification, key exchange, encryption with public keys, JWT/JWS/JWE algorithms, certificate handling.
2. **Dependencies:** crypto libraries and their versions (package.json, requirements.txt, go.mod, pom.xml, Cargo.toml, Gemfile, composer.json). Note whether the version already supports ML-KEM/ML-DSA.
3. **Transport config:** TLS settings (nginx, Apache, HAProxy, Caddy, load balancers, Node/Java/Go TLS options), certificate key types, cipher suites, key-exchange groups.
4. **SSH:** `authorized_keys`, `known_hosts`, `ssh_config`/`sshd_config`, code that opens SSH connections and the key types it loads.
5. **Keys and certificates on disk:** `.pem`, `.crt`, `.key`, `.pub`, keystores. Report the type (RSA-2048, P-256, Ed25519…), never the content.
6. **Data at rest:** anything encrypted to a public key or wrapped with RSA/ECDH, and how long that data is kept. Comments, docs and README often say the retention period: read them.

List every hit, even ones you think are low priority. An inventory with gaps is worse than a long one.

### Phase 2. Classify each finding

For each item decide:

- **Purpose:** confidentiality (key exchange, encryption, key wrapping) or authenticity (signatures, certificates, tokens, SSH auth).
- **Data lifetime:** how long must what it protects stay secret or trustworthy? Use what the project says; if it says nothing, write "unknown" and ask.
- **Who controls it:** you (your code, your config), a library you can upgrade, or a vendor/platform.

### Phase 3. Prioritise

Use this order, and say why for each item:

1. **Now: confidentiality of long-lived data.** Anything encrypted with RSA/ECDH/DH whose contents must stay secret for years (archives, backups, health, legal, financial records, long-lived secrets). This is the "harvest now, decrypt later" risk: an attacker can store the ciphertext today and decrypt it once a quantum computer exists.
2. **Next: key exchange in transit** (TLS, SSH, VPN) for traffic that carries long-lived secrets. Often the cheapest fix: switching on a hybrid group.
3. **Then: long-lived signatures and roots of trust**, such as code signing, firmware, certificate authorities and documents that must be verifiable for many years. A signature cannot be harvested and cracked later, but NIST notes that moving to post-quantum signatures is also urgent because the transition is long and many parties must coordinate, so start the inventory now.
4. **Later: short-lived authenticity**, such as session tokens and JWTs that expire in minutes, or TLS server certificates renewed every few months. These matter once a quantum computer exists, not before, so they follow the ecosystem (libraries, CAs, browsers).

### Phase 4. Say what to change

Use the replacements in `references/algorithms.md`. For each item give:

- the concrete replacement (algorithm and, where it exists, the exact config value or library call);
- whether it can be done **today** (available in common, maintained software), needs a **library upgrade**, or is **waiting on the ecosystem** (vendor, CA, standard not final);
- the hybrid option when one exists, because hybrids stay safe if either half holds.

Prefer small, safe steps the user can ship this week over a big rewrite. If a change could break clients (for example, removing RSA certificates), say so and suggest running both side by side.

### Phase 5. Report

Finish with this table, in this order of columns, sorted by priority:

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|

Then three short lists:

- **Do this week:** at most five items that are cheap and safe.
- **Plan for:** what needs upgrades, vendors or testing.
- **Questions for you:** anything you could not decide (unknown retention, vendor-managed pieces).

Add the reference dates from `references/algorithms.md` only when the user is subject to them (public sector, critical infrastructure, government suppliers) or asks.

## Mode 2: no code (a person or small organisation)

Do not invent systems. Ask, in one short message, the questions that change the plan:

1. What do you use for email, files, accounting and passwords? (Names of the services are enough.)
2. Do you run any website, shop, VPN or server yourselves, or is everything a service you pay for?
3. Do you keep anything that must stay secret for 10 years or more (client contracts, health or legal data, designs under NDA, backups)?
4. Do you work for the public sector or critical infrastructure, or supply them?

Then give a short plan in plain words:

- **Keep devices and browsers updated.** Recent browsers and operating systems already use hybrid post-quantum key exchange with many websites, so this is most of the job for most people.
- **Ask each provider one question** (give it to them word for word; it is fine that it is technical): "When will you support post-quantum (hybrid ML-KEM) key exchange, and what is your plan for data you store for us?" Prioritise the providers that hold the long-lived secrets.
- **Long-lived secrets:** if something must stay secret for 10+ years, prefer services that already offer post-quantum protection, and do not re-share old encrypted archives over channels you do not control.
- **If you supply the public sector:** mention the relevant national deadline (see `references/algorithms.md`) and that an inventory is usually the first milestone.

In this mode, keep it non-technical: no algorithm names, protocol versions or acronyms unless the user asks for them. If you do not know their answers yet, ask first and wait; if you must assume, label every assumption.

End with a short table instead of the full one:

| Service | What it holds | What to ask them | Priority |
|---|---|---|---|

## Style

- Plain English, short sentences. Explain each acronym the first time.
- No fear: say what is safe as clearly as what is not.
- Never print private keys, secrets or tokens you find. Report type and location only.
- Do not mention this skill, its phases or its reference files to the user. Present the result as your own audit.
- Do not guess what you cannot see: if a key size or certificate type is not in the files, say "unknown, check with `openssl x509 -text`" (or the equivalent) instead of assuming RSA-2048.

## Example

Input: "Audit this project for post-quantum readiness." (a small Node invoice API, with `src/archive.js` sealing invoices kept for 10 years and `src/auth.js` issuing 15-minute RS256 tokens)

Expected output, in short:

> Nothing in this project is broken today. Some pieces use cryptography that a large quantum computer could break one day; none exists yet.
>
> | # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
> |---|---|---|---|---|---|---|---|
> | 1 | `src/archive.js:7-9` | ECDH P-256 key agreement sealing invoices | Confidentiality | 10 years (`archive.js:1`) | Now | ML-KEM-768 + X25519 hybrid; keep AES-256-GCM | Needs a library upgrade |
> | 2 | `deploy/nginx.conf:7` | `ssl_ecdh_curve X25519:prime256v1` | Confidentiality in transit | Unknown | Next | `X25519MLKEM768:X25519:prime256v1` | Today on OpenSSL 3.5+ |
> | 3 | `src/auth.js:8, 12` | RS256 JWT, 15-minute expiry | Authenticity | Minutes | Later | ML-DSA for JOSE (RFC 9964) once your JWT library supports it | Ecosystem |
>
> Do this week: check `nginx -V` for OpenSSL 3.5+, add an algorithm version field to sealed invoices. Questions for you: where do customer public keys come from?

## Edge cases

- **No hits.** Say what was scanned and that the scan sees only code and config. Do not call the project safe: vendor-managed services, certificates issued elsewhere and data stored by third parties are still open questions.
- **Only a manifest or lockfile.** List the libraries with their versions and mark how they are used as "unknown". Ask which of them handle keys.
- **Hits in tests, docs or vendored code.** List them, mark them "not production" once you have checked they are not shipped, and keep them out of the priority table.
- **A pasted config instead of a repository.** Audit the pasted lines, cite them as "pasted config, line N", and say which files you would need to see next.
- **Key or certificate whose size you cannot see.** Write "type unknown, check with `openssl x509 -text`" or `ssh-keygen -l`. Never print the key.
- **"Should we stop using RSA today?"** No. Order by how long the data must stay secret: archives and long-lived secrets first, session tokens and short-lived certificates last.
- **Python is not available.** Use the grep patterns in `references/search-patterns.md` and say the script did not run.
- **The user is subject to a deadline** (public sector, critical infrastructure, government supplier). Add the dates from `references/algorithms.md` and say they need checking against the official source.
