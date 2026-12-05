**Short answer:** not yet, but nothing here is broken today. Several pieces use cryptography that a large quantum computer could break one day, and no such computer exists yet. Fix the patient-scan key wrapping first.

| # | Where | What it is | Purpose | Data lifetime | Priority | Replace with | When |
|---|---|---|---|---|---|---|---|
| 1 | `vault.py` (pasted config, lines 9-11) | AES-256 file keys wrapped with RSA-3072 OAEP | Confidentiality | 20 years (line 8) | **Now** | Wrap the file key with a hybrid ML-KEM-768 + X25519 key exchange, and keep AES-256-GCM for the data. Store an algorithm-version field next to each wrapped key. | Needs a library upgrade or a vendor KMS that supports ML-KEM |
| 2 | `nginx.conf` (pasted config, line 3) | `ssl_ecdh_curve secp384r1`, which is classical key exchange only | Confidentiality in transit | Unknown. Patient scans may travel over this connection. | **Next** | `ssl_ecdh_curve X25519MLKEM768:X25519:secp384r1;` | Today, if nginx is built against OpenSSL 3.5 or newer |
| 3 | `nginx.conf` (pasted config, line 4) | RSA-3072 server certificate, renewed every 90 days | Authenticity | 90 days | Later | Post-quantum certificates once your CA and browsers support them | Waiting on the ecosystem |
| 4 | `auth.py` (pasted config, line 14) | ES256 JWT, 10-minute lifetime | Authenticity | Minutes | Later | ML-DSA for JOSE once your JWT library supports it | Waiting on the ecosystem |

**What is already fine:** AES-256-GCM, SHA-256 and TLS 1.3 are not a problem. TLS 1.2 is only a concern for key exchange (see "Plan for" below).

**Why the vault comes first:** an attacker can copy the wrapped keys and encrypted scans today, then unwrap the RSA layer once a quantum computer exists. This is "harvest now, decrypt later", and 20 years of retention makes it the main exposure.

- Migrating means re-wrapping the small per-file keys, not re-encrypting the scans themselves.
- Re-wrapping does not help for copies already taken, such as old backups or intercepted data. That is why it should happen early.
- The wrapped keys are the only part of each scan's protection that depends on RSA, so this is a small change for the biggest gain.

**Do this week**
- Run `nginx -V` and `openssl version` to check for OpenSSL 3.5 or newer. If it is, switch to the hybrid group in line 2 above. Clients without support fall back to X25519 or secp384r1, so nothing breaks.
- Add an algorithm-version field to every wrapped file key, so you can migrate later without guessing.
- Find every copy of the wrapped keys: backups, replicas and exports.

**Plan for**
- Prototype the hybrid ML-KEM-768 + X25519 wrapping in `vault.py` and test it. Check whether your crypto library or cloud KMS already offers ML-KEM.
- Plan a batch job to re-wrap existing file keys, and keep the private key the batch needs very tightly controlled.
- TLS 1.2 clients can't use the hybrid group, so they will stay on classical key exchange. Check whether you can require TLS 1.3 for the paths that carry scans.
- Ask your CA, JWT library and identity provider for their post-quantum timelines. Keep the short-lived items (certificate, JWT) as they are until then.

**Questions for you**
- Where does `clinic_pub` come from, and where is the private key held (HSM, KMS or a file)?
- Do scans travel over the nginx endpoint, or through another path such as SFTP or a cloud storage API?
- Are there existing backups or replicas that hold the wrapped keys?
- Are you subject to a health-sector or government deadline? If so, I can add the relevant dates, which you should check against the official source.
