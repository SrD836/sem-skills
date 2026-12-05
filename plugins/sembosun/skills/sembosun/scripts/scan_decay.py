#!/usr/bin/env python3
"""scan_decay.py: look for signs of decay in a folder (a repository, an agent workspace, a notes vault).

Standard library only (Python 3.8+). Read-only: it never writes, never follows links out of the folder, never prints file contents
beyond the matching line.

Usage:
    python scan_decay.py <folder> [--days 90] [--today YYYY-MM-DD] [--json]

It reports, using file modification times and plain-text patterns:
  1. age buckets of all files (30 days or less, 31 to 90, 91 to 365, over 365)
  2. "upkeep-bearing" files that are older than --days: skill and prompt files, agent instructions (SKILL.md, AGENTS.md, CLAUDE.md,
     *.prompt), scheduled jobs (cron, systemd timers, workflow files with a schedule), lock files, container files
  3. TODO / FIXME / HACK / XXX markers per file (top 10)
  4. dates next to words such as expires, valid until, renew, deadline, due that are in the past or within 30 days
Modification time is a weak signal (a checkout resets it). Treat the output as a list of places to look, not as a verdict.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".next", ".astro", ".cache"}
UPKEEP_NAMES = {"skill.md", "agents.md", "claude.md", "gemini.md", "crontab", "dockerfile", "package-lock.json", "poetry.lock",
                "pnpm-lock.yaml", "yarn.lock", "requirements.txt", "cargo.lock", "docker-compose.yml", "docker-compose.yaml"}
UPKEEP_SUFFIX = (".prompt", ".cron", ".timer", ".service", ".skill")
TEXT_SUFFIX = (".md", ".txt", ".py", ".js", ".ts", ".tsx", ".json", ".yml", ".yaml", ".toml", ".sh", ".cfg", ".ini", ".csv", ".mdx",
               ".html", ".css", ".prompt", ".cron", ".timer", ".service")
MARK = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b")
EXPIRY = re.compile(r"(expir\w*|valid until|valid through|renew\w*|deadline|due)\D{0,25}(\d{4}-\d{2}-\d{2})", re.I)
SCHEDULE = re.compile(r"^\s*(schedule\s*:|-?\s*cron\s*:|OnCalendar\s*=)", re.I | re.M)


def is_upkeep(path, rel):
    low = os.path.basename(path).lower()
    parts = rel.replace("\\", "/").lower().split("/")
    in_workflows = ".github/workflows/" in ("/".join(parts) + "/") and low.endswith((".yml", ".yaml"))
    return low in UPKEEP_NAMES or low.endswith(UPKEEP_SUFFIX) or in_workflows or "prompts" in parts[:-1]


def scan(root, days, today):
    buckets = {"<=30": 0, "31-90": 0, "91-365": 0, ">365": 0}
    upkeep, marks, expiries, scheduled = [], [], [], []
    total = 0
    root = os.path.abspath(root)
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            p = os.path.join(dirpath, fn)
            if os.path.islink(p):
                continue
            try:
                st = os.stat(p)
            except OSError:
                continue
            total += 1
            rel = os.path.relpath(p, root)
            age = (today - dt.date.fromtimestamp(st.st_mtime)).days
            key = "<=30" if age <= 30 else "31-90" if age <= 90 else "91-365" if age <= 365 else ">365"
            buckets[key] += 1
            up = is_upkeep(p, rel)
            if up and age > days:
                upkeep.append({"file": rel, "days_since_modified": age})
            if fn.lower().endswith(TEXT_SUFFIX) and st.st_size < 1_000_000:
                try:
                    with open(p, encoding="utf-8", errors="ignore") as fh:
                        text = fh.read()
                except OSError:
                    continue
                n = len(MARK.findall(text))
                if n:
                    marks.append({"file": rel, "markers": n, "days_since_modified": age})
                for m in EXPIRY.finditer(text):
                    try:
                        d = dt.datetime.strptime(m.group(2), "%Y-%m-%d").date()
                    except ValueError:
                        continue
                    left = (d - today).days
                    if left <= 30:
                        expiries.append({"file": rel, "date": m.group(2), "days_left": left, "context": m.group(0)[:80]})
                if SCHEDULE.search(text):
                    scheduled.append({"file": rel, "days_since_modified": age})
    marks.sort(key=lambda r: -r["markers"])
    upkeep.sort(key=lambda r: -r["days_since_modified"])
    expiries.sort(key=lambda r: r["days_left"])
    return {"root": root, "files": total, "age_buckets": buckets, "upkeep_files_stale": upkeep, "scheduled_jobs": scheduled,
            "marker_files": marks[:10], "marker_total": sum(m["markers"] for m in marks), "dates_due_or_past": expiries}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--today")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not os.path.isdir(a.folder):
        print("error: %s is not a folder" % a.folder, file=sys.stderr)
        return 2
    today = dt.datetime.strptime(a.today, "%Y-%m-%d").date() if a.today else dt.date.today()
    r = scan(a.folder, a.days, today)
    if a.json:
        print(json.dumps(r, indent=2))
        return 0
    print("%d files under %s" % (r["files"], r["root"]))
    print("age by last modification: " + ", ".join("%s days: %d" % (k, v) for k, v in r["age_buckets"].items()))
    print("\nUpkeep-bearing files not modified for more than %d days: %d" % (a.days, len(r["upkeep_files_stale"])))
    for u in r["upkeep_files_stale"][:15]:
        print("  %5d d  %s" % (u["days_since_modified"], u["file"]))
    print("\nFiles that declare a schedule: %d" % len(r["scheduled_jobs"]))
    for u in r["scheduled_jobs"][:15]:
        print("  %5d d since modified  %s" % (u["days_since_modified"], u["file"]))
    print("\nTODO/FIXME/HACK/XXX markers: %d in %d files (top 10)" % (r["marker_total"], len(r["marker_files"])))
    for m in r["marker_files"]:
        print("  %3d  %s  (%d d)" % (m["markers"], m["file"], m["days_since_modified"]))
    print("\nDates close to expiry or already past: %d" % len(r["dates_due_or_past"]))
    for e in r["dates_due_or_past"][:15]:
        print("  %s (%+d d)  %s: %s" % (e["date"], e["days_left"], e["file"], e["context"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
