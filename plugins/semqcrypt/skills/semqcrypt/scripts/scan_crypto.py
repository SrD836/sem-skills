#!/usr/bin/env python3
"""Scan a directory for quantum-vulnerable cryptography.

Lists file:line and the type of every hit (RSA, ECDSA, ECDH, DH, curves,
Ed25519, JWT algorithms, SSH key types, TLS and key-file settings, crypto
libraries, retention hints). It prints only the matched keyword, never the
line itself, so keys and secrets found in files are not echoed.

Standard library only. Python 3.8 or newer.
"""
import argparse
import json
import os
import re
import sys

SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "__pycache__", "vendor",
    "dist", "build", "target", ".next", ".tox", ".mypy_cache", ".idea",
}
SKIP_FILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "Cargo.lock"}
MANIFESTS = {
    "package.json", "requirements.txt", "pyproject.toml", "pipfile", "go.mod",
    "pom.xml", "build.gradle", "cargo.toml", "gemfile", "composer.json",
}
KEY_EXTENSIONS = {".p12": "PKCS#12 keystore", ".pfx": "PKCS#12 keystore", ".jks": "Java keystore"}
MAX_BYTES = 1_000_000

# (type, regex, flags, meaning). Order is the order of the legend in --help.
RULES = [
    ("RSA", r"(?<![a-z0-9])rsa(?![a-z0-9])|rsakey|id_rsa|ssh-rsa|crypto/rsa|rsassa", re.I,
     "RSA keys, signatures or encryption (quantum-vulnerable)"),
    ("JWT-RSA", r"\b(?:RS|PS)(?:256|384|512)\b", 0,
     "JWT/JWS algorithm based on RSA (RS256, PS256...)"),
    ("ECDSA", r"ecdsa|\bES(?:256|384|512)K?\b|\bcrypto\.(?:sign|verify)\(|createSign|createVerify", re.I,
     "elliptic-curve signatures, or a signing API whose algorithm depends on the key"),
    ("ECDH", r"ecdh|createECDH|ssl_ecdh_curve", re.I,
     "elliptic-curve key agreement (includes ECDHE cipher suites)"),
    ("DH", r"diffie|createDiffieHellman|\bDH_|dh-group|dhparam|\bdh_?group", re.I,
     "finite-field Diffie-Hellman"),
    ("EC-CURVE", r"secp\d+[kr]\d|prime256v1|\bP-(?:256|384|521)\b|namedCurve|generateKeyPair(?:Sync)?\(\s*['\"]ec['\"]|ec\.generate_private_key|\bSECP\d+", re.I,
     "named elliptic curve or EC key generation"),
    ("ED25519", r"ed25519|ed448", re.I,
     "EdDSA keys or signatures (quantum-vulnerable)"),
    ("X25519", r"x25519|curve25519|x448", re.I,
     "Curve25519 key exchange (quantum-vulnerable alone; fine as half of a hybrid)"),
    ("KEYGEN", r"generateKeyPair|generate_private_key|generate_key_pair|KeyPairGenerator|ssh-keygen|openssl\s+(?:genrsa|genpkey|ecparam|req)", re.I,
     "key pair generation"),
    ("SSH-KEY", r"ssh-rsa|ssh-ed25519|ecdsa-sha2-\S+|id_rsa|id_ecdsa|id_ed25519|KexAlgorithms|HostKeyAlgorithms|PubkeyAcceptedAlgorithms", re.I,
     "SSH key types and algorithm settings"),
    ("TLS-CERT", r"ssl_certificate(?:_key)?\b|SSLCertificate(?:Key)?File|BEGIN CERTIFICATE|ssl_ciphers|SSLCipherSuite|CurvePreferences|ecdhCurve", re.I,
     "TLS certificate, cipher or curve settings"),
    ("KEY-FILE", r"BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?(?:PRIVATE|PUBLIC) KEY", re.I,
     "PEM key header (only the header is reported, never the key)"),
    ("LIBRARY", r"jsonwebtoken|node-forge|\bjose\b|pyjwt|\bpyjwt\b|paramiko|pycryptodome|\bcryptography\b|bouncycastle|nimbus-jose|jjwt|\belliptic\b|tweetnacl|@noble/curves|golang\.org/x/crypto|openssl", re.I,
     "crypto library in a dependency manifest"),
    ("PQ-READY", r"ml-?kem|ml-?dsa|slh-?dsa|kyber|dilithium|sphincs|sntrup", re.I,
     "already post-quantum or hybrid (a good sign, not a finding)"),
    ("RETENTION", r"(?:kept|keep|retained?) for [\w ]{0,12}years?|\b(?:\d+|ten|seven|five|fifteen|twenty)[ -]years?\b|retention|retain|legal hold|kept for|keep for", re.I,
     "how long the data lives (drives priority, not a vulnerability)"),
]
COMPILED = [(t, re.compile(p, f), d) for t, p, f, d in RULES]

SSH_LINE = re.compile(r"^\s*(?:ssh-\S+|ecdsa-\S+|sk-\S+)\s+[A-Za-z0-9+/=]{20,}")
BASE64_LINE = re.compile(r"^[A-Za-z0-9+/=]{40,}$")


def iter_files(root):
    if os.path.isfile(root):
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name not in SKIP_FILES:
                yield os.path.join(dirpath, name)


def scan_file(path, with_retention):
    hits = []
    ext = os.path.splitext(path)[1].lower()
    if ext in KEY_EXTENSIONS:
        return [(0, "KEY-FILE", KEY_EXTENSIONS[ext])]
    try:
        if os.path.getsize(path) > MAX_BYTES:
            return hits
        with open(path, "rb") as fh:
            raw = fh.read()
    except OSError:
        return hits
    if b"\0" in raw[:4096]:
        return hits
    manifest = os.path.basename(path).lower() in MANIFESTS
    for number, line in enumerate(raw.decode("utf-8", "replace").splitlines(), 1):
        text = line.strip()
        if BASE64_LINE.match(text):
            continue  # key or certificate body: never inspected
        if SSH_LINE.match(line):
            text = text.split()[0]  # only the key type, not the key or its comment
        seen = set()
        for kind, regex, _ in COMPILED:
            if kind == "LIBRARY" and not manifest:
                continue
            if kind == "RETENTION" and not with_retention:
                continue
            match = regex.search(text)
            if match and kind not in seen:
                seen.add(kind)
                hits.append((number, kind, match.group(0)[:40]))
    return hits


def main(argv=None):
    legend = "\n".join("  %-9s %s" % (t, d) for t, _, _, d in RULES)
    parser = argparse.ArgumentParser(
        description="List quantum-vulnerable cryptography in a directory (file:line and type). "
                    "Prints only the matched keyword, never the line, so keys are not echoed.",
        epilog="Types:\n" + legend + "\n\nA hit is a lead, not a verdict: open the file and confirm.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("path", nargs="?", default=".", help="directory or file to scan (default: .)")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    parser.add_argument("--no-retention", action="store_true", help="skip RETENTION hints")
    parser.add_argument("--fail-on-find", action="store_true",
                        help="exit 1 when any vulnerable use is found (for CI)")
    args = parser.parse_args(argv)

    if not os.path.exists(args.path):
        print("error: path not found: %s" % args.path, file=sys.stderr)
        return 2

    base = args.path if os.path.isdir(args.path) else os.path.dirname(args.path) or "."
    results = []
    for path in iter_files(args.path):
        for number, kind, token in scan_file(path, not args.no_retention):
            rel = os.path.relpath(path, base).replace(os.sep, "/")
            results.append({"file": rel, "line": number, "type": kind, "match": token})

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print("%s:%d  %-9s %s" % (r["file"], r["line"], r["type"], r["match"]))
        counts = {}
        for r in results:
            counts[r["type"]] = counts.get(r["type"], 0) + 1
        summary = ", ".join("%s %d" % (k, counts[k]) for k in sorted(counts))
        print("\n%d hits in %d files. %s" % (len(results), len({r["file"] for r in results}), summary))

    informational = {"PQ-READY", "RETENTION", "LIBRARY"}
    if args.fail_on_find and any(r["type"] not in informational for r in results):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
