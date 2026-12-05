# What is vulnerable, what replaces it

## Quantum-vulnerable (Shor's algorithm)

| Family | Common names in code and config | Used for |
|---|---|---|
| RSA | RS256/RS384/RS512, PS256, RSA-OAEP, `ssh-rsa`, `rsa-sha2-256`, RSA certificates, `generateKeyPair('rsa')`, `rsa.generate_private_key` | signatures, key wrapping, TLS/SSH auth |
| Elliptic-curve signatures | ES256/ES384, ECDSA, P-256/`prime256v1`/`secp256r1`, P-384, `secp256k1`, Ed25519, Ed448, `ssh-ed25519`, `ecdsa-sha2-nistp256` | signatures, certificates, SSH auth, tokens, blockchains |
| Elliptic-curve / classic key exchange | ECDH, ECDHE, X25519, X448, DH, DHE, `ssl_ecdh_curve`, `curve25519-sha256`, `diffie-hellman-group*` | key exchange in TLS, SSH, VPN, app-level encryption |

Not affected in a practical way: AES, ChaCha20-Poly1305, SHA-2, SHA-3, HMAC, Argon2/bcrypt/scrypt. Prefer 256-bit symmetric keys for long-lived data.

## Replacements (NIST standards, August 2024)

| Need | Standard | Name to use | Notes |
|---|---|---|---|
| Key exchange / encryption to a public key | FIPS 203 | **ML-KEM-768** (ML-KEM-1024 for the most sensitive data) | NIST recommends ML-KEM-768 as the default parameter set (IR 8547). Use as a **hybrid** with X25519 where possible. National security systems under NSA's CNSA 2.0 must use ML-KEM-1024. Sizes: ML-KEM-768 public key 1,184 bytes, ciphertext 1,088 bytes. |
| Signatures | FIPS 204 | **ML-DSA-65** (ML-DSA-87 for long-lived roots) | NIST names no default signature set; -65 is the usual middle choice and CNSA 2.0 requires -87. Much larger than ECDSA: ML-DSA-65 public key 1,952 bytes, signature 3,309 bytes (-87: 2,592 and 4,627). Check size limits (tokens, headers, certificates). |
| Conservative signatures | FIPS 205 | **SLH-DSA** | Hash-based, very conservative, slow and large (signatures from 7,856 to 49,856 bytes). Good for firmware, code signing and roots that live for decades. |
| Backup KEM | (selected March 2025, standard pending) | HQC | Not lattice-based. Watch for the final standard; do not deploy yet. |

## Hybrid options you can switch on today

| Where | Setting | Needs |
|---|---|---|
| TLS 1.3 key exchange | group `X25519MLKEM768` (IETF RFC 10024, August 2026) | OpenSSL 3.5 or later (nginx: `ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;`), Go 1.24+ (default in `crypto/tls`), JDK 27+ (default, see below), recent BoringSSL/AWS-LC. Browsers already offer it. TLS 1.2 cannot do this: enable TLS 1.3. A larger ClientHello can fail behind some firewalls, so test before rolling out. |
| SSH key exchange | `mlkem768x25519-sha256` (default from OpenSSH 10.0), `sntrup761x25519-sha512@openssh.com` (default since OpenSSH 9.0) | Up-to-date OpenSSH on both ends. Check with `ssh -Q kex`. |
| Other languages | Open Quantum Safe `liboqs` and its wrappers | Check the maintained version of your runtime's crypto library before adding a dependency. |

Java:
- JDK 27 (September 2026, JEP 527): hybrid TLS 1.3 key exchange, with `X25519MLKEM768` first in the default list. JDK 25 is the current long-term release and does not have it, so teams on 25 must wait for an update or move to 27.
- ML-KEM and ML-DSA APIs since JDK 24 (JEP 496 and 497).

Waiting on the ecosystem (say so, do not promise dates):
- Post-quantum signatures in publicly trusted TLS certificates. X.509 identifiers exist (RFC 9881 for ML-DSA, RFC 9909 for SLH-DSA), but there is no agreed way yet to use them in the public web PKI (NCSC).
- ML-DSA in JWT/JOSE: standardised as RFC 9964 (May 2026), but check that your JWT library and identity provider support it and that tokens fit your size limits. Until then keep tokens short-lived.
- SSH user keys with post-quantum signatures in mainstream OpenSSH.

## Reference deadlines (only when relevant to the user)

- **US, NIST IR 8547 (final, October 2026):** all quantum-vulnerable public-key cryptography (RSA, ECDSA, EdDSA, finite-field and elliptic-curve Diffie-Hellman) is deprecated after 2030 and disallowed after 2035. Federal systems with the most sensitive data have earlier dates under Executive Order 14412 and OMB M-26-15: post-quantum key establishment by 31 December 2030 and signatures by 31 December 2031.
- **EU, NIS Cooperation Group roadmap (June 2025):** first steps and national plans by end of 2026; high-risk systems migrated by end of 2030; as much as feasible by 2035.
- **UK, NCSC (March 2025):** by 2028 goals, discovery and an initial plan; by 2031 the highest-priority migration done; by 2035 everything migrated.
- **Spain, Centro Criptológico Nacional roadmap (November 2026):** governance, policies and initial inventory by 31 May 2027, with pilots planned; high-risk systems by 31 December 2030; medium-risk by 31 December 2035.

## Blockchains and exposed public keys

Bitcoin and most blockchains sign with ECDSA or Schnorr on secp256k1, which is quantum-vulnerable. Coins whose public key is already visible on-chain (reused addresses, old pay-to-public-key outputs) would be exposed first, because the key is already public. The fix is a protocol-level change; proposals such as BIP-360 are still drafts. Practical advice today: do not reuse addresses, keep funds in addresses whose public key has not been revealed, and do not promise any date for a protocol fix.

Official deadlines (NIST IR 8547, NCSC, EU roadmaps) change: give them as "check the current version at the source", not as fixed dates.

