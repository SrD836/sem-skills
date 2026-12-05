<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semqcrypt.svg" alt="semqcrypt: what it does and how it scored with and without the skill" width="560">
</p>

# semqcrypt

<!-- glance -->
**What you get:** A prioritised list of every place your code or servers depend on RSA or elliptic-curve cryptography, with file and line, and the post-quantum replacement for each.

**Measured:** On a new case (a clinic's pasted nginx and key-wrapping code), Claude Haiku and Sonnet each passed 8 of 8 checks with the skill and 6 of 8 without it. On the original cases, 16 of 16 against 12 of 16. One case, one run per cell, graded blind; details in [evals/semqcrypt](https://github.com/SrD836/sem-skills/tree/main/evals/semqcrypt).

**Install in Claude Code:**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semqcrypt@sem-skills
```

**Or download:** [semqcrypt.zip](https://semanalia.com/skills/semqcrypt.zip) · **From the post:** [Eight tech companies want encryption changed now](https://semanalia.com/posts/003-post-quantum-encryption/) · **Worked example:** [see the full case](https://github.com/SrD836/sem-skills/blob/main/examples/semqcrypt/README.md)

> **You ask:** Audit this project for post-quantum readiness (a small Node invoice API).
>
> **You get:** A table: `src/archive.js:7-9` seals invoices kept 10 years with ECDH P-256, so it goes first (ML-KEM-768 hybrid); `deploy/nginx.conf:7` gets a hybrid group today on OpenSSL 3.5+; the 15-minute RS256 tokens in `src/auth.js` come last.
<!-- /glance -->

Find where a project still depends on quantum-vulnerable cryptography (RSA, elliptic curves, Diffie-Hellman) and get a prioritised plan to move to the post-quantum standards (ML-KEM, ML-DSA, SLH-DSA).

From the Semanalia post [Eight tech companies want encryption changed now](https://semanalia.com/posts/003-post-quantum-encryption/). On 2 December 2026 the NSA advised an immediate move to post-quantum cryptography, and eight large tech companies asked everyone to migrate "as soon as possible". This skill turns that advice into a concrete to-do list for your own code.

## What it does

1. **Inventory.** Runs `scripts/scan_crypto.py` (Python 3, no dependencies, never prints keys) to list `file:line` and type of every hit, then searches source code, dependencies, TLS and SSH config, keys and certificates, and reports every quantum-vulnerable use with `file:line`.
2. **Classify.** For each finding, works out what it protects (secrecy or authenticity), how long that must last, and who controls it.
3. **Prioritise.** Long-lived secrets first ("harvest now, decrypt later"), short-lived tokens last.
4. **Plan.** Names the replacement for each item and whether you can switch it on today, need an upgrade, or must wait for a vendor.
5. **Report.** One table, plus "do this week", "plan for" and open questions.

With no code, it asks four questions and gives a non-technical plan for a small organisation.

## Before and after

We tested it (one run per scenario, so treat the numbers as a sanity check, not a benchmark) on two small sample projects (a Node.js invoice API and a Python backup script) and one question with no code. Without the skill, the same model gave good general advice but skipped line numbers, missed some uses (an EC signing key, an RSA SSH key) and had no final table: 12 of 16 checks passed. With the skill it found every use, pointed to the exact lines, put the 10-year invoice archive and the 7-year backups at the top, and kept the 15-minute login tokens at the bottom: 16 of 16. The sample projects and the checks are in [`evals/semqcrypt`](https://github.com/SrD836/sem-skills/tree/main/evals/semqcrypt); a worked case with the real answers is in [`examples/semqcrypt`](https://github.com/SrD836/sem-skills/blob/main/examples/semqcrypt/README.md).

## Evidence

Every claim, figure and date in the skill is traced to a primary source in [EVIDENCE.md](EVIDENCE.md), checked on 2026-12-03, with what the evidence does not show. The strongest sources:

- NIST FIPS 203, 204 and 205, and NIST IR 8547 (final, October 2026): the algorithms, ML-KEM-768 as the default, deprecation after 2030 and disallowance after 2035.
- Shor (SIAM Journal on Computing, 1997), Roetteler et al. (ASIACRYPT 2017) and Gidney (2025): what a quantum computer breaks and what it would take.
- IETF RFC 10024 (hybrid key exchange for TLS 1.3), OpenSSH 10.0 release notes and OpenSSL 3.5 NEWS: what you can switch on today.
- NSA advisory PP-26-4956 (December 2026): inventory first, TLS 1.3, ask your vendors.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semqcrypt@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semqcrypt/` (with its `references/` folder) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semqcrypt.md).

Then ask: "Audit this project for post-quantum readiness."

## Self-test

`scan_crypto.py` has a test file. From `skills/semqcrypt/scripts/` run `python -m unittest test_scan_crypto -v` (11 tests: finds RSA and curves with file and line, never prints the line or key material, skips vendor folders, exit codes for CI).

## Limits

- It finds crypto by reading your files. Libraries that hide their algorithms, or services you do not control, show up as questions for you or your vendor.
- Deadlines and library versions change. Check the dates in `references/algorithms.md` against the official sources before you rely on them.
- It is a planning aid, not a security certification.

## Inspired by

- [CBOMkit](https://github.com/cbomkit/cbomkit) (Apache-2.0): the idea of a Cryptography Bill of Materials, an inventory of every cryptographic asset.
- [sonar-cryptography](https://github.com/cbomkit/sonar-cryptography) (Apache-2.0): detecting crypto use per language from source code.
- [Superpowers](https://github.com/obra/superpowers) (MIT): structuring a skill as ordered phases with a fixed output.

No text or code was copied from these projects.

## Sources

NIST FIPS 203, 204 and 205 (August 2024); NIST IR 8547 (final, October 2026); NSA, CISA and ONCD statements of 2 December 2026; Cloudflare, "Post-quantum cryptography is still safe" (1 December 2026); EU NIS Cooperation Group PQC roadmap (June 2025); UK NCSC PQC migration timelines; Centro Criptológico Nacional (Spain) PQC roadmap (November 2026).

Version 1.2.0 ([changelog](https://github.com/SrD836/sem-skills/blob/main/CHANGELOG.md)) · License: MIT · Author: Semanalia
