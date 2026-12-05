**Short answer: no, not yet.** Nothing here is broken today, but the vault's key wrapping and the TLS key exchange both rely on RSA or elliptic-curve math that a large quantum computer running Shor's algorithm would break. No such machine exists yet. The 20-year retention on patient scans is what makes this urgent: an attacker can record ciphertext now and decrypt it later. The auth and certificate items are much less urgent.

I'm auditing the pasted lines only. Line numbers below refer to the order of the paste, not to files on disk.

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | `vault.py` `wrap()`, pasted line 11 | Per-file AES-256-GCM key wrapped with RSA-3072 OAEP | Confidentiality | 20 years (pasted line 8) | **Now** | Hybrid X25519 + ML-KEM-768 (or ML-KEM-1024 for the most sensitive scans) to wrap the file key. Keep AES-256-GCM. | Needs a library upgrade. Check whether your `cryptography` version supports ML-KEM, or use a maintained KEM library. |
| 2 | `nginx.conf`, pasted line 3 | `ssl_ecdh_curve secp384r1` (ECDHE key exchange) | Confidentiality in transit | Unknown, but patient data may cross this link | **Next** | `ssl_ecdh_curve X25519MLKEM768:X25519:secp384r1;` | Today, if nginx runs on OpenSSL 3.5+ (check with `nginx -V`). Hybrid groups need TLS 1.3, so keep TLS 1.2 only as a fallback while you test. |
| 3 | `nginx.conf`, pasted line 4 | RSA-3072 server certificate, renewed every 90 days | Authenticity | Short (90 days) | **Later** | ML-DSA when public CAs and browsers support it | Ecosystem. Public web PKI doesn't have a usable post-quantum certificate path yet. Keep the 90-day renewal. Don't switch to ECDSA, since it doesn't help against quantum attacks. |
| 4 | `auth.py` JWT, pasted line 14 | ES256 token, 10-minute lifetime | Authenticity | Minutes | **Later** | ML-DSA-65 for JOSE (RFC 9964), once your JWT library and identity provider support it | Ecosystem. Keep the 10-minute lifetime. |

Not affected: AES-256-GCM and SHA-2 are fine as they are.

**Why item 1 matters most:** RSA-wrapped file keys are the exact target of "harvest now, decrypt later." Migrating new writes doesn't protect archives that already exist. Anyone who has copied the wrapped keys and encrypted scans can decrypt them later. For existing archives, you need to re-encrypt the scans under new file keys wrapped with the post-quantum scheme, and limit who can hold old copies. Old copies already outside your control stay exposed.

**Do this week**
1. Run `nginx -V` and `openssl version` to see whether the server can do the hybrid group. Then add `X25519MLKEM768` to `ssl_ecdh_curve` and test with real clients before you roll it out.
2. Add a version or algorithm field to the stored wrapped-key format. This lets you migrate file by file without re-processing the whole archive at once.
3. Find where the clinic's RSA-3072 private key is stored, and who can read it. The key-wrapping plan depends on it.
4. Start an inventory of every other place the vault wraps keys, including backups and any copies of the scans held by others.

**Plan for**
- Migrate `wrap()` to a hybrid KEM, then re-encrypt the existing archive in batches, starting with the oldest or most sensitive scans.
- Watch for ML-DSA support in your JWT library and identity provider. Then move the token signing key over.
- Track when public CAs support post-quantum certificates. Renew on the 90-day cycle until then.

**Questions for you**
- Are you subject to a regulation or public-sector requirement (for example, an EU, UK, US or Spanish deadline)? If so, the dates may be earlier and need checking against the official source.
- Which library and version does `vault.py` use, and where does `clinic_pub` come from?
- Is the nginx server also the one that terminates connections carrying scans, or does only the API carry them?
