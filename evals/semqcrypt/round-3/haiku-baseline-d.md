**Short answer: no.** Only the AES and SHA-256 parts are considered quantum-resistant. Every public-key operation (RSA, ECDH, ECDSA) would be broken by a sufficiently large quantum computer running Shor's algorithm. Quantum-safe here means NIST's post-quantum algorithms: ML-KEM (FIPS 203) for key exchange and encryption, ML-DSA (FIPS 204) for signatures.

## Component by component

| Component | Algorithm | Quantum-safe? | Risk |
|---|---|---|---|
| TLS key exchange | ECDH P-384 | No | **High.** Recorded sessions can be decrypted later ("harvest now, decrypt later"). |
| TLS certificate | RSA-3072 | No | Medium. Forging needs a quantum computer at handshake time, so the 90-day renewal limits exposure but doesn't fix it. |
| Patient scans | AES-256-GCM | Yes (AES-256 is the recommended choice) | Low |
| Patient scans key wrapping | RSA-3072 OAEP | No | **Highest.** See below. |
| JWT signing | ES256 (ECDSA P-256) | No | Lower. Tokens expire in 10 minutes, so a captured token is worthless soon. The real risk is that the signing key could be derived from its public key later. |

## Why the vault is the top priority

Scans must be kept for 20 years, and the file keys are wrapped with RSA-3072. Anyone who copies the encrypted store today can keep it until a cryptographically relevant quantum computer exists, then unwrap the file keys and decrypt the scans. Rotating the RSA key later doesn't help with copies already taken. The data is exposed for its whole 20-year life.

## What to do first

1. **Vault (this week).** Plan a hybrid key wrap, not a straight swap.
   - Wrap each file key with a KEK derived from both ML-KEM-768 and RSA-OAEP (or X25519), combined through HKDF.
   - Keep AES-256-GCM for the data itself.
   - Re-wrap existing file keys with the new scheme. This is cheap because only the keys are rewrapped, not the scans.
   - Check which library you can use. Recent `cryptography` releases and OpenSSL 3.5+ include ML-KEM, but verify your version before relying on it. Avoid hand-rolled PQC.
   - Also check the snippet: `hashes` is used but not imported.

2. **TLS key exchange (quick win).** Enable hybrid key exchange. This needs an nginx build against OpenSSL 3.5 or later:
   ```
   ssl_ecdh_curve X25519MLKEM768:X25519:secp384r1;
   ```
   This protects the sessions you're transmitting now. Test with a client that supports it, and keep classical fallback during rollout.

3. **Signatures (plan now, migrate when supported).** Certificates and JWTs can wait until public CAs, browsers, and your JWT library support ML-DSA. Check the current status before committing to a date. Meanwhile:
   - Keep the 90-day certificate renewal and the 10-minute token lifetime.
   - Rotate signing keys on a schedule so a future break doesn't cover long periods.
   - Make the signing algorithm configurable so you can switch without code changes.

4. **Inventory and crypto agility (ongoing).** List every place RSA, ECDH, or ECDSA is used, including internal services, backups, and third-party integrations. NIST's current guidance (IR 8547) plans to deprecate quantum-vulnerable algorithms after 2030 and disallow them after 2035. Confirm the current timeline against NIST's published guidance.

Since this is patient data with 20-year retention, also check your HIPAA, GDPR, or local medical-records obligations. Some regulators may expect a documented PQ migration plan.
