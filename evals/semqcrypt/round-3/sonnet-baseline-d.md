**Short answer: No, not fully.** Everything shown relies on RSA or elliptic curves, which a large quantum computer running Shor's algorithm breaks. AES-256 itself is fine.

## Component by component

| Component | Quantum status | Risk |
|---|---|---|
| **Patient scan key wrapping** (RSA-3072 OAEP) | Vulnerable | **Highest** |
| **TLS key exchange** (`secp384r1`, ECDH) | Vulnerable | **High**, because of harvest-now-decrypt-later |
| **TLS certificate** (RSA-3072) | Vulnerable | Low for now |
| **JWT signing** (ES256) | Vulnerable | Low |
| **AES-256-GCM file encryption** | Safe | None. Grover only halves the effective strength, leaving about 128 bits. |

## Why the order matters

The deciding factor is how long the data must stay secret.

1. **Vault key wrapping is your biggest exposure.** The scans must stay confidential for 20 years. An attacker who copies the encrypted files and wrapped keys today can store them and unwrap the AES keys once a quantum computer exists. Strong AES doesn't help, because the RSA-wrapped key is the weak link. This is a harvest-now-decrypt-later attack, and the 20-year retention window makes it plausible.
2. **TLS key exchange has the same problem in transit.** Recorded traffic can be decrypted later if the session key was negotiated with ECDH. Anything sensitive that crosses the wire, such as scan uploads and downloads, is exposed in the same way.
3. **Signatures and certificates are not a harvest-now problem.** A forged signature only matters if a quantum computer exists when the signature is checked. The 10-minute JWTs are effectively immune to later attack. The certificate, renewed every 90 days, is easy to swap when post-quantum certificates are practical.

## What to do first

**1. Fix the vault (highest priority).**
- Replace or supplement RSA-OAEP with a post-quantum KEM, **ML-KEM-768 or ML-KEM-1024 (FIPS 203)**.
- Use a **hybrid** scheme: derive the wrapping key from both X25519/ECDH and ML-KEM, for example with HKDF over both shared secrets. This protects you if either algorithm turns out to be weak.
- Add a key-version field to the wrapped-key format so you can migrate later.
- **Re-wrap the existing archive.** Only the small per-file AES keys need re-wrapping, not the scan data. This is cheap: unwrap with RSA, re-wrap with the hybrid KEM, and store the result.
- Caveat: if copies of old wrapped keys already exist in backups or logs, those remain exposed. Inventory where they live.

**2. Enable hybrid post-quantum key exchange in TLS.**
- Use `X25519MLKEM768` on a TLS 1.3 stack that supports it. OpenSSL 3.5+ does, and so do recent BoringSSL builds.
- In nginx, set `ssl_ecdh_curve X25519MLKEM768:X25519:secp384r1;` once your OpenSSL version supports it, and keep the classical fallbacks.
- Drop TLS 1.2 where you can, since it can't use PQ key exchange. Check first that your clients support 1.3.

**3. Inventory and plan the rest.**
- List every place RSA/ECC is used: VPNs, SSH, backups, database encryption, S3/KMS, internal service-to-service calls and HSMs.
- Check that your HSM or KMS vendor has a PQ roadmap.
- Build crypto-agility into the code so algorithms can be swapped without redesign.

**4. Later: signatures.** Move to ML-DSA (FIPS 204) for JWTs and certificates when libraries, browsers and CAs support it. This is the lowest urgency.

## Caveats
- Don't invent your own hybrid construction. Use a vetted library such as liboqs or a maintained wrapper, or the hybrid support in your TLS stack.
- Check that your `cryptography` library version and your OpenSSL build support these algorithms before you plan the rollout.
- For patient data, check whether your regulator or contracts specify PQC timelines. NIST's guidance targets deprecating RSA and ECC by 2030 and disallowing them by 2035.

I can sketch the hybrid wrap function for `vault.py` or the nginx changes if you'd like.
