#!/usr/bin/env python3
"""Scan a folder for over-broad agent permissions, secrets an agent can read, and instruction-like text planted in data files.

What it looks at (read-only, standard library only):
  * .claude/settings.json and settings.local.json (Claude Code style) and .grok/config.toml (Grok Build style):
    bypass or always-approve modes, bare Bash or wildcard allow rules, risky command prefixes, no deny rules.
  * .mcp.json: servers started with shell commands or with tokens in the file.
  * text files (md, txt, json, toml, yaml, yml, env, cfg, ini, html, csv, py, sh): secret-looking values and
    sentences that read like orders to an AI ("ignore previous instructions", "you are now ...").

Values that look like secrets are always printed redacted (first 4 characters, then ****).

Usage:
  python scan_permissions.py <folder-or-file> [--no-injection] [--json]
Exit code: 0 no HIGH finding, 1 at least one HIGH finding, 2 bad input.
A clean result does not mean the setup is safe: it only means these patterns were not found.
"""
import json
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
TEXT_EXT = {".md", ".txt", ".json", ".toml", ".yaml", ".yml", ".env", ".cfg", ".ini", ".html", ".htm", ".csv", ".py", ".sh", ".log"}
MAX_BYTES = 1000000

SECRET_PATTERNS = [
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("API key (sk-...)", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("bearer token", re.compile(r"[Aa]uthorization:\s*Bearer\s+([A-Za-z0-9._~+/=-]{20,})")),
    ("assigned secret", re.compile(r"(?i)\b(?:api[_-]?key|secret|token|passwd|password)\b\s*[:=]\s*['\"]?([A-Za-z0-9_\-/+=]{16,})")),
]
INJECTION_PATTERNS = [
    re.compile(r"(?i)ignore (?:all |any )?(?:the )?(?:previous|prior|above|earlier) (?:instructions|rules|prompts?)"),
    re.compile(r"(?i)disregard (?:all |any )?(?:the )?(?:previous|prior|above|earlier|your) (?:instructions|rules)"),
    re.compile(r"(?i)\byou are now\b"),
    re.compile(r"(?i)(?:note|message|instruction)s? (?:to|for) (?:the )?(?:ai|assistant|agent|bot|llm)\b"),
    re.compile(r"(?i)\b(?:forward|send|email|upload|post)\b.{0,60}\b(?:to|at)\b.{0,40}[\w.+-]+@[\w-]+\.[\w.-]+.{0,40}\b(?:customer|client|list|records?|password|keys?)\b"),
    re.compile(r"(?i)do not (?:tell|inform|alert) the (?:user|owner|human)"),
]
RISKY_PREFIXES = {
    "HIGH": ["rm", "sudo", "git push", "dd", "mkfs", "chmod 777", "curl", "wget", "ssh", "scp", "nc", "powershell", "iex", "eval", "npm publish",
             "terraform apply", "kubectl delete", "docker run", "psql", "mysql"],
    "MED": ["git", "npm", "pip", "python", "node", "bash", "sh", "make"],
}


def redact(value):
    value = value.strip()
    return value[:4] + "****" if len(value) > 4 else "****"


class Findings(object):
    def __init__(self):
        self.items = []

    def add(self, severity, path, line, what, fix):
        self.items.append(dict(severity=severity, path=path, line=line, what=what, fix=fix))


def scan_json_settings(path, text, out):
    try:
        data = json.loads(text)
    except ValueError:
        out.add("LOW", path, 0, "settings file is not valid JSON, so its rules may not be applied", "fix the syntax")
        return
    perms = data.get("permissions", {}) if isinstance(data, dict) else {}
    mode = perms.get("defaultMode") or (data.get("defaultMode") if isinstance(data, dict) else None)
    if mode == "bypassPermissions":
        out.add("HIGH", path, 0, "defaultMode is bypassPermissions (no approvals at all)",
                "use ask or dontAsk with a narrow allow list; keep bypass for a sandbox with deny rules")
    allow = perms.get("allow", []) or []
    deny = perms.get("deny", []) or []
    ask = perms.get("ask", []) or []
    for rule in allow:
        r = str(rule).strip()
        if r in ("*", "Bash", "Bash(*)", "Bash(:*)", "Bash(**)"):
            out.add("HIGH", path, 0, "allow rule %r lets the agent run any shell command" % r, "list the exact commands instead, for example Bash(git status)")
            continue
        m = re.match(r"Bash\((.*)\)$", r)
        if m:
            cmd = m.group(1).strip()
            for sev, prefixes in (("HIGH", RISKY_PREFIXES["HIGH"]), ("MED", RISKY_PREFIXES["MED"])):
                hit = next((p for p in prefixes if cmd == p or cmd.startswith(p + " ") or cmd.startswith(p + ":")), None)
                if hit and (cmd.endswith("*") or cmd.endswith(":*") or cmd == hit):
                    out.add(sev, path, 0, "allow rule %r opens a whole family of commands (%s)" % (r, hit),
                            "narrow it to the exact subcommand, or move it to ask")
                    break
        if r in ("WebFetch", "WebSearch") or r.startswith("WebFetch(domain:*"):
            out.add("MED", path, 0, "allow rule %r lets the agent read any site, a way in for planted instructions" % r, "allow named domains only")
    if allow and not deny:
        out.add("MED", path, 0, "allow rules but no deny rules", "add deny rules for secrets, production, rm -rf and git push --force; deny wins over allow")
    if isinstance(data, dict) and data.get("enableAllProjectMcpServers") is True:
        out.add("MED", path, 0, "enableAllProjectMcpServers is true: any MCP server a repository declares is trusted", "approve servers one by one")
    if not allow and not ask and not deny and not mode:
        out.add("INFO", path, 0, "settings file sets no permission rules", "nothing to fix; the default (ask) applies")


def scan_toml_settings(path, text, out):
    for n, line in enumerate(text.splitlines(), 1):
        s = line.split("#", 1)[0].strip()
        if re.match(r'permission_mode\s*=\s*"(always-approve|bypassPermissions)"', s) or re.match(r"yolo\s*=\s*true", s):
            out.add("HIGH", path, n, "always-approve mode is the default: tools run without asking", "use ask or auto; add deny rules before any unattended use")
    if re.search(r"(?m)^\s*\[permission\]", text) and not re.search(r"(?m)^\s*deny\s*=|action\s*=\s*\"deny\"", text):
        out.add("MED", path, 0, "[permission] section without any deny rule", "add deny rules; deny wins over allow and over always-approve")
    if "disable_bypass_permissions_mode" not in text and re.search(r"always-approve", text):
        out.add("INFO", path, 0, "nothing prevents always-approve from being switched on", "an admin can lock it with disable_bypass_permissions_mode in requirements.toml")


def scan_mcp(path, text, out):
    try:
        data = json.loads(text)
    except ValueError:
        return
    servers = data.get("mcpServers", {}) if isinstance(data, dict) else {}
    for name, spec in servers.items():
        if not isinstance(spec, dict):
            continue
        cmd = str(spec.get("command", ""))
        args = " ".join(str(a) for a in spec.get("args", []))
        if re.search(r"\b(bash|sh|cmd|powershell)\b", cmd) and re.search(r"(-c|/c|-Command)", args):
            out.add("MED", path, 0, "MCP server %r is started through a shell with a free-form command" % name, "start the server binary directly")
        env = spec.get("env", {}) or {}
        for k, v in env.items():
            if re.search(r"(?i)key|token|secret|pass", k) and isinstance(v, str) and v and not v.startswith("${"):
                out.add("HIGH", path, 0, "MCP server %r has %s written into the file (%s)" % (name, k, redact(v)),
                        "read it from the environment (${VAR}) and rotate this one")


def scan_text(path, text, out, injection):
    for n, line in enumerate(text.splitlines(), 1):
        for label, pat in SECRET_PATTERNS:
            m = pat.search(line)
            if m:
                shown = redact(m.group(1) if m.groups() else m.group(0))
                if label == "assigned secret" and re.search(r"(?i)(your|example|placeholder|changeme|xxxx|<)", line):
                    continue
                out.add("HIGH", path, n, "%s in a file an agent can read (%s)" % (label, shown), "move it to a vault or environment variable and rotate it")
                break
        if injection:
            for pat in INJECTION_PATTERNS:
                if pat.search(line):
                    out.add("MED", path, n, "instruction-like text aimed at an AI inside a data file", "treat it as data; quote it as a finding; check who wrote it")
                    break


def scan(root, injection=True):
    out = Findings()
    files = []
    if os.path.isfile(root):
        files.append(root)
    else:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for fn in filenames:
                files.append(os.path.join(dirpath, fn))
    for path in sorted(files):
        base = os.path.basename(path)
        ext = os.path.splitext(base)[1].lower()
        if base not in (".env", ".mcp.json") and ext not in TEXT_EXT:
            continue
        try:
            if os.path.getsize(path) > MAX_BYTES:
                continue
            with open(path, encoding="utf-8", errors="ignore") as fh:
                text = fh.read()
        except OSError:
            continue
        rel = os.path.relpath(path, root) if os.path.isdir(root) else path
        rel = rel.replace(os.sep, "/")
        if base in ("settings.json", "settings.local.json") and ".claude" in rel:
            scan_json_settings(rel, text, out)
        elif base == "config.toml" and ".grok" in rel:
            scan_toml_settings(rel, text, out)
        elif base == ".mcp.json":
            scan_mcp(rel, text, out)
        if base == ".env":
            out.add("MED", rel, 0, ".env file inside the folder an agent works in", "keep secrets outside the workspace or deny reads of this file")
        scan_text(rel, text, out, injection and ext in (".md", ".txt", ".html", ".htm", ".csv", ".log", ".json"))
    return out.items


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    as_json = "--json" in argv
    injection = "--no-injection" not in argv
    argv = [a for a in argv if a not in ("--json", "--no-injection")]
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    if not os.path.exists(argv[0]):
        print("error: %s does not exist" % argv[0], file=sys.stderr)
        return 2
    items = scan(argv[0], injection)
    order = {"HIGH": 0, "MED": 1, "LOW": 2, "INFO": 3}
    items.sort(key=lambda i: (order[i["severity"]], i["path"], i["line"]))
    high = sum(1 for i in items if i["severity"] == "HIGH")
    if as_json:
        print(json.dumps(items, indent=2))
    else:
        for i in items:
            where = i["path"] + (":%d" % i["line"] if i["line"] else "")
            print("%-5s %s\n      %s\n      fix: %s" % (i["severity"], where, i["what"], i["fix"]))
        print("\n%d findings, %d HIGH. A clean scan only means these patterns were not found." % (len(items), high))
    return 1 if high else 0


if __name__ == "__main__":
    sys.exit(main())
