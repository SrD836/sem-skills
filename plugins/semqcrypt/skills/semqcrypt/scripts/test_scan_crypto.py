"""Tests for scan_crypto.py. Run: python -m unittest test_scan_crypto -v (from this folder). Standard library only."""
import contextlib, io, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan_crypto  # noqa: E402


def write(root, rel, text):
    path = os.path.join(root, *rel.split("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = scan_crypto.main(list(argv))
    return code, out.getvalue()


class ScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def hits(self, *extra):
        code, out = run(self.root, "--json", *extra)
        return code, json.loads(out)

    def test_finds_rsa_with_file_and_line(self):
        write(self.root, "src/keys.py", "import os\nkey = RSA.generate(2048)\n")
        _, hits = self.hits()
        self.assertTrue(any(h["file"] == "src/keys.py" and h["line"] == 2 and h["type"] == "RSA" for h in hits))

    def test_jwt_rs256_and_ecdh_curve(self):
        write(self.root, "a.js", "jwt.sign(p, k, {algorithm: 'RS256'})\n")
        write(self.root, "n.conf", "ssl_ecdh_curve prime256v1;\n")
        _, hits = self.hits()
        kinds = {h["type"] for h in hits}
        self.assertIn("JWT-RSA", kinds)
        self.assertIn("ECDH", kinds)

    def test_retention_hint_and_switch_off(self):
        write(self.root, "README.md", "Invoices are kept for 10 years.\n")
        _, hits = self.hits()
        self.assertIn("RETENTION", {h["type"] for h in hits})
        _, hits = self.hits("--no-retention")
        self.assertNotIn("RETENTION", {h["type"] for h in hits})

    def test_never_prints_the_line_or_key_material(self):
        secret = "AAAAB3NzaC1yc2EAAAADAQABAAABAQSUPERSECRETKEYBODY"
        write(self.root, "authorized_keys", "ssh-rsa %s alice@laptop\n" % secret)
        write(self.root, "id.pem", "-----BEGIN RSA " + "PRIVATE KEY-----\nMIIEowIBAAKCAQEAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n-----END RSA PRIVATE KEY-----\n")
        _, out = run(self.root)
        self.assertNotIn("SUPERSECRETKEYBODY", out)
        self.assertNotIn("alice@laptop", out)
        self.assertNotIn("MIIEowIBAAKCAQEA", out)
        self.assertIn("authorized_keys:1", out)

    def test_skips_vendor_directories_and_lockfiles(self):
        write(self.root, "node_modules/x/index.js", "const rsa = 1;\n")
        write(self.root, "package-lock.json", '{"rsa": 1}\n')
        _, hits = self.hits()
        self.assertEqual(hits, [])

    def test_library_only_counted_in_manifests(self):
        write(self.root, "package.json", '{"dependencies": {"jsonwebtoken": "9"}}\n')
        write(self.root, "notes.md", "we use jsonwebtoken here\n")
        _, hits = self.hits()
        libs = [h for h in hits if h["type"] == "LIBRARY"]
        self.assertEqual([h["file"] for h in libs], ["package.json"])

    def test_binary_and_keystore_files(self):
        with open(os.path.join(self.root, "blob.bin"), "wb") as fh:
            fh.write(b"\0\0rsa\0")
        with open(os.path.join(self.root, "site.p12"), "wb") as fh:
            fh.write(b"\x30\x82")
        _, hits = self.hits()
        self.assertEqual([h["type"] for h in hits], ["KEY-FILE"])

    def test_fail_on_find_exit_codes(self):
        write(self.root, "ok.txt", "nothing to see here\n")
        self.assertEqual(run(self.root, "--fail-on-find")[0], 0)
        write(self.root, "bad.py", "from cryptography.hazmat.primitives.asymmetric import rsa\n")
        self.assertEqual(run(self.root, "--fail-on-find")[0], 1)
        self.assertEqual(run(self.root)[0], 0)

    def test_only_informational_hits_do_not_fail(self):
        write(self.root, "README.md", "Kept for 7 years.\n")
        self.assertEqual(run(self.root, "--fail-on-find")[0], 0)

    def test_missing_path_returns_2(self):
        self.assertEqual(run(os.path.join(self.root, "nope"))[0], 2)

    def test_single_file_target(self):
        write(self.root, "one.py", "x = 'ecdsa'\n")
        code, out = run(os.path.join(self.root, "one.py"), "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)[0]["file"], "one.py")


if __name__ == "__main__":
    unittest.main()
