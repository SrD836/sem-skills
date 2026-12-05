# Fidelity check: semqcrypt vs. post 003

Post reviewed: "Eight tech companies want encryption changed now" (EN, `003-post-quantum-encryption.mdx`). Skill reviewed: `semqcrypt` (`SKILL.md`, `references/algorithms.md`, `references/search-patterns.md`). I did not read the Spanish original; the English file was the reference. Technical claims that the post does not contain were judged from general knowledge, not re-verified online.

## From the post to the skill

| # | Idea, warning or fact in the post (actionable) | Covered? | Where in the skill |
|---|---|---|---|
| 1 | Nothing is broken today; no immediate, widespread threat (NSA/CISA/ONCD) | Yes | SKILL.md, intro ("Nothing here is broken today") and Ground rule 1 ("quantum-vulnerable", not "broken") |
| 2 | The quantum computer that could break RSA/EC does not exist yet (today's machines are 10-100x too small) | Yes (no figure) | Ground rule 1: "no such machine exists yet". The 10-100x figure is not carried over, which is fine for an action tool |
| 3 | "Harvest now, decrypt later": ciphertext stored today can be opened later | Yes | Phase 3, priority 1 (explains the mechanism) |
| 4 | Priority depends on data lifetime: a 2026 message matters little, a hospital, bank or law firm record does | Yes | Phase 2 (data lifetime) and Phase 3 (order: long-lived confidentiality first, short-lived tokens last); `search-patterns.md` "Retention hints" |
| 5 | Hybrid schemes: the attacker must break both the old and the new lock | Yes | Ground rule 3, Phase 4 ("hybrids stay safe if either half holds"), `algorithms.md` hybrid table |
| 6 | The lattice attack is theoretical and impractical; ML-KEM/ML-DSA remain the recommended standards | Yes | Ground rule 3; `algorithms.md` replacement table (FIPS 203/204) |
| 7 | Why migrate to the new locks anyway: RSA/EC fall with far fewer resources, so stopping the migration leaves you with the weakest option | Partial | Ground rule 3 says standards bodies still recommend them, but the skill never states the reason (classical schemes break first). Without it the skill cannot answer the most common objection from the post |
| 8 | For individuals: keep phone and browser updated, that is almost all there is to do | Yes | Mode 2, first bullet |
| 9 | A lot is already done (73% of Cloudflare human traffic is post-quantum); the slow part is servers, certificates, VPNs and legacy systems | Partial | Mode 2 says recent browsers already use hybrid exchange; Phase 1 inventories servers, TLS, VPN, certificates. The "legacy systems nobody touches" angle and the figure are absent (the figure is optional) |
| 10 | Official calendars: NIST retirement 2030-2035; EU first steps by end 2026; Spain CCN: inventory and pilots by 31 May 2027, high risk by end 2030, medium by end 2035 | Yes | `algorithms.md` "Reference deadlines"; SKILL.md Phase 5 says to show them only if the user is subject to them |
| 11 | Calm message: change encryption calmly or in a hurry later; "we're not doomed" | Yes | Intro ("calm and precise"), Phase 4 ("small, safe steps"), Style ("No fear") |
| 12 | Bitcoin and the first-exposed case: about a third of coins sit behind an already visible public key; BIP-360 is only a draft; no promise of a fix | No | Only `secp256k1`/"blockchains" appear in the vulnerable list. No note on exposed public keys or that the fix depends on protocol-level proposals |
| 13 | Limits found by the contrast: the NSA's "discoveries" are undisclosed and unverified; do not present them as fact; the "bitcoin in immediate danger" claim is contradicted | No | The skill separates theory from practice, but never tells the model to avoid asserting that unpublished discoveries exist or affect today's crypto |
| 14 | Replacement standards: NIST FIPS 203 and 204 (Aug 2024) | Yes | `algorithms.md` replacement table (plus FIPS 205) |
| 15 | First step for public bodies and suppliers: inventory of where cryptography is used, then pilots | Yes | Phase 1 (inventory), Mode 2 last bullet ("an inventory is usually the first milestone") |

Tally: 11 Yes, 2 Partial, 2 No (15 useful ideas).

## What the skill says that is not in the post, or differs from it

| # | Skill statement | Location | Problem or reasonable addition? |
|---|---|---|---|
| 1 | "recent quantum algorithms for lattice problems" | SKILL.md Ground rule 3 | Problem (minor). The post only says an unreleased model found "a new way to attack, in theory" the lattices; it never says the attack is quantum. Wording should be neutral ("recent published attacks on lattice problems") |
| 2 | Concrete algorithm choices: ML-KEM-768/1024, ML-DSA-65/87, SLH-DSA (FIPS 205), HQC as backup | `algorithms.md` | Reasonable technical addition. Matches NIST publications as I know them; the post names only FIPS 203/204 |
| 3 | Config values and versions: `X25519MLKEM768`, OpenSSL 3.5+, Go 1.24+, OpenSSH 10.0 default `mlkem768x25519-sha256`, `sntrup761x25519` since 9.0, JDK 24/25 | `algorithms.md` | Reasonable addition, none in the post. They are version-sensitive: re-check before publishing and again at each release |
| 4 | UK NCSC dates (2031 / 2035) and EU NIS roadmap dates for 2030 and 2035 | `algorithms.md` "Reference deadlines" | Reasonable addition, but not in the post (the post gives only the EU 2026 step). Mark them as "verify at source". Also confirm that NIST IR 8547 is cited at its current status (it was a draft when first published) |
| 5 | "Not affected: AES, ChaCha20, SHA-2/3, HMAC, Argon2; prefer 256-bit keys" | SKILL.md Ground rule 2, `algorithms.md` | Reasonable addition, standard knowledge, not in the post. Harmless |
| 6 | Waiting-on-ecosystem list (PQ certificates in public CAs, ML-DSA in JWT/JOSE, PQ SSH user keys) and "say so, do not promise dates" | `algorithms.md` | Reasonable addition; consistent with the post's "no deadlines, no guarantees" tone. Time-sensitive claims, to re-check |
| 7 | Ask-your-provider question, interview mode, the full seven-column report table | SKILL.md Mode 2, Phase 5 | Reasonable addition (method, not facts). Not contradicted by the post |
| 8 | Search patterns per language and config | `search-patterns.md` | Reasonable addition; no factual claim from the post involved. The WireGuard pre-shared-key stop-gap is correct but unsupported by the post |
| 9 | "Recent browsers ... already use hybrid post-quantum key exchange with many websites" | SKILL.md Mode 2 | Supported by the post (Cloudflare 73%), only without the figure and its caveat (human traffic on Cloudflare's network, not the whole internet) |

I found no statement in the skill that contradicts the post.

## Verdict

Fidelity: 12 / 15 = **80%** (11 Yes + 2 Partial x 0.5 + 2 No x 0 = 12 of 15 useful ideas). Counting only full matches it is 11 / 15 = 73%. The core of the post (nothing broken today, harvest now/decrypt later, priority by data lifetime, hybrids, calendars, calm tone, update browsers) is well covered. The gaps are the two things the contrast added.

Three corrections, in order of importance:

1. **Add the "why migrate anyway" reasoning and the unverified-claims warning.** In Ground rule 3, state that the lattice attacks are theoretical and that RSA/EC fall with far fewer resources, so pausing the migration is the riskier option. Add that the NSA's "discoveries" are undisclosed and must not be presented as established fact (post ideas 7 and 13).
2. **Fix the "quantum algorithms for lattice problems" wording** in Ground rule 3. The post never says the attack is quantum; use a neutral phrase.
3. **Add a short blockchain note** in `algorithms.md`: coins behind an already exposed public key (reused addresses) are the first exposed, the fix is a protocol-level change that is still at draft stage, and no date should be promised (post idea 12). Optionally, mark the UK/EU/NIST IR 8547 deadlines as "verify at source".
