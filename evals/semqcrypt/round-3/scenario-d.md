Here is part of our setup. Is it quantum-safe? What should we do first?

```
# nginx.conf (excerpt)
ssl_protocols TLSv1.2 TLSv1.3;
ssl_ecdh_curve secp384r1;
ssl_certificate /etc/ssl/site.crt;   # RSA 3072 certificate, renewed every 90 days

# vault.py
from cryptography.hazmat.primitives.asymmetric import rsa, padding
# Patient scans: each file is encrypted with its own AES-256-GCM key.
# That key is wrapped with the clinic's RSA-3072 public key (OAEP). Scans must be kept for 20 years.
def wrap(file_key, clinic_pub):
    return clinic_pub.encrypt(file_key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))

# auth.py
token = jwt.encode(payload, signing_key, algorithm="ES256")  # token lifetime: 10 minutes
```
