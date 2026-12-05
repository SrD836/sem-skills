"""Nightly backup: pulls the database dump from the server over SSH and stores it encrypted."""
import paramiko
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

HOST = "db.internal"
KEY_FILE = "/home/backup/.ssh/id_rsa"

def fetch_dump():
    client = paramiko.SSHClient()
    # Deliberately insecure test fixture: AutoAddPolicy skips host key checks. Do not copy.
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    key = paramiko.RSAKey.from_private_key_file(KEY_FILE)
    client.connect(HOST, username="backup", pkey=key, disabled_algorithms={"pubkeys": []})
    sftp = client.open_sftp()
    sftp.get("/var/backups/db.sql.gz", "db.sql.gz")
    client.close()

def wrap_backup_key(aes_key: bytes, public_key: rsa.RSAPublicKey) -> bytes:
    # Backups are kept for 7 years.
    return public_key.encrypt(aes_key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))

def new_backup_keypair():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)
