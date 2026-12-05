#!/usr/bin/env python3
"""Check that every absolute link in the Markdown files answers. Standard library only.

- Links into this repository (github.com/SrD836/sem-skills/blob|tree/<branch>/<path> and the raw.githubusercontent.com
  equivalent) are checked against the files in the working tree, so a pull request is not blocked by files that
  only exist on its branch.
- Every other http(s) link gets a HEAD request, then a GET if the server refuses HEAD.
- 403, 405 and 429 are tolerated: many sites block bots or rate-limit them, and the page may be fine. They are
  listed so you can look at them by hand.
- Placeholders (<...>, {...}, localhost, example.com, *.test) and email links are skipped.

Usage:
    python scripts/check_links.py              check everything
    python scripts/check_links.py --offline    only the links into this repository
Exit code 1 if any link is dead.
"""
import os
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", "template"}  # template links are placeholders
TOLERATED = {403, 405, 429}
REPO = "SrD836/sem-skills"
URL = re.compile(r"https?://[^\s\]>\"'`<]+")
USER_AGENT = "Mozilla/5.0 (compatible; sem-skills-link-check; +https://github.com/%s)" % REPO


def markdown_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name.lower().endswith(".md"):
                yield os.path.join(dirpath, name)


def clean(url):
    url = url.rstrip(".,;:!?*_")
    while url.endswith(")") and url.count("(") < url.count(")"):
        url = url[:-1]
    return url


def skipped(url):
    host = urllib.parse.urlparse(url).hostname or ""
    return (any(ch in url for ch in "{}$") or "..." in url or host in ("localhost", "127.0.0.1", "0.0.0.0")
            or host == "example.com" or host.endswith(".example.com") or host.endswith(".test") or "<" in url)


def collect():
    """Return {url: [relative files that contain it]}."""
    found = {}
    for path in markdown_files():
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for match in URL.finditer(text):
            url = clean(match.group(0))
            if not skipped(url):
                found.setdefault(url, []).append(rel)
    return found


def repo_path(url):
    """If the URL points into this repository, return the path inside it (possibly empty), else None."""
    parsed = urllib.parse.urlparse(url)
    parts = [urllib.parse.unquote(p) for p in parsed.path.split("/") if p]
    if parsed.hostname == "github.com" and len(parts) >= 2 and "/".join(parts[:2]).lower() == REPO.lower():
        if len(parts) >= 4 and parts[2] in ("blob", "tree", "raw"):
            return "/".join(parts[4:])
        return "" if len(parts) == 2 else None
    if parsed.hostname == "raw.githubusercontent.com" and len(parts) >= 3 and "/".join(parts[:2]).lower() == REPO.lower():
        return "/".join(parts[3:])
    return None


def fetch(url, method, timeout):
    request = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as exc:
        return exc.code


def probe(url, timeout=20):
    """Return (status, note). status is an int HTTP code or 0 for a network failure."""
    last = (0, "no answer")
    for attempt in range(2):
        try:
            status = fetch(url, "HEAD", timeout)
            if status >= 400 and status != 404 and status != 410:
                status = fetch(url, "GET", timeout)
            return status, ""
        except (urllib.error.URLError, socket.timeout, ConnectionError, OSError) as exc:
            last = (0, str(getattr(exc, "reason", exc)))
    return last


def main(argv):
    offline = "--offline" in argv
    links = collect()
    dead, tolerated, checked = [], [], 0
    remote = []
    for url, files in sorted(links.items()):
        inside = repo_path(url)
        if inside is not None:
            checked += 1
            if inside and not os.path.exists(os.path.join(ROOT, inside.split("#")[0])):
                dead.append((url, files, "no such file in the repository: " + inside))
        elif not offline:
            remote.append(url)
    with ThreadPoolExecutor(max_workers=8) as pool:
        for url, (status, note) in zip(remote, pool.map(probe, remote)):
            checked += 1
            if status in TOLERATED:
                tolerated.append((url, links[url], "HTTP %d (tolerated)" % status))
            elif status == 0 or status >= 400:
                dead.append((url, links[url], "HTTP %d" % status if status else "no answer: " + note))
    print("%d links checked, %d dead, %d tolerated" % (checked, len(dead), len(tolerated)))
    for url, files, why in tolerated:
        print("  ~ %s  (%s; %s)" % (url, why, files[0]))
    for url, files, why in dead:
        print("  - %s  (%s; in %s)" % (url, why, ", ".join(sorted(set(files))[:3])))
    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
