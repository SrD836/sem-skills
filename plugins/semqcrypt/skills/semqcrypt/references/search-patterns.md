# Search patterns

Run these as case-insensitive searches over the project (skip `node_modules`, `.venv`, `vendor`, build output). Open each hit to confirm it is real use, not a comment or a test fixture you should mention separately.

## Any language
`RSA|ECDSA|ECDH|ECDHE|secp256|prime256v1|P-256|P-384|ed25519|x25519|curve25519|diffie|DH_|BEGIN (RSA|EC) PRIVATE KEY|BEGIN CERTIFICATE`

## JavaScript / TypeScript
`generateKeyPair|createECDH|createDiffieHellman|crypto\.sign|crypto\.verify|publicEncrypt|privateDecrypt|subtle\.(generateKey|sign|deriveKey|deriveBits|wrapKey)|RS256|ES256|PS256|jsonwebtoken|jose|node-forge|elliptic|tweetnacl|@noble/curves`

## Python
`rsa\.generate_private_key|ec\.generate_private_key|ec\.ECDH|padding\.OAEP|padding\.PSS|ed25519|x25519|paramiko\.(RSAKey|ECDSAKey|Ed25519Key)|PyJWT|jwt\.encode|Crypto\.PublicKey|nacl`

## Go
`crypto/rsa|crypto/ecdsa|crypto/ecdh|crypto/ed25519|x509\.|tls\.Config|CurvePreferences|golang\.org/x/crypto/ssh`

## Java / Kotlin
`KeyPairGenerator\.getInstance\("(RSA|EC|DH)"|Signature\.getInstance\(".*(RSA|ECDSA)|KeyAgreement|SSLContext|jjwt|nimbus-jose`

## Config files
- TLS: `ssl_protocols|ssl_ciphers|ssl_ecdh_curve|ssl_certificate|SSLCipherSuite|SSLOpenSSLConfCmd|tls_min_version|ecdhCurve|minVersion|ciphersuites`
- SSH: `KexAlgorithms|HostKeyAlgorithms|PubkeyAcceptedAlgorithms|IdentityFile|ssh-rsa|ssh-ed25519|ecdsa-sha2`
- VPN: `WireGuard` (Curve25519 key exchange; note the optional pre-shared key as a stop-gap), `IPsec`, `ike=`, `esp=`, `dh-group`

## Keys and certificates on disk
`*.pem *.crt *.cer *.key *.pub *.p12 *.pfx *.jks id_rsa id_ecdsa id_ed25519 authorized_keys known_hosts`
Read only the header or use `openssl x509 -noout -text` / `ssh-keygen -lf` to get the type and size. Never print key material.

## Retention hints
`retention|archive|backup|years|keep for|legal hold|GDPR|HIPAA|audit log`
