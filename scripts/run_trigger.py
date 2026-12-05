#!/usr/bin/env python3
"""Trigger test: does the assistant pick a skill from a plain request? Standard library only.

Every plugin in plugins/ is loaded at the same time, as a real user would have them, and each query is sent
to Claude Haiku with no instruction to use any skill. A query counts as "fired" when the model calls the Skill
tool for the skill under test. This measures discovery (the description), not what the skill does afterwards;
run_eval.py measures that. See docs/how-we-test.md.

Usage:
    python scripts/run_trigger.py semqcrypt semdynamo            queries from evals/<skill>/trigger_eval.json
    python scripts/run_trigger.py --all --limit 3                3 queries that should fire and 3 that should not, per skill
    python scripts/run_trigger.py semqcrypt --query "Are we quantum-safe?" --expect yes
    python scripts/run_trigger.py semqcrypt --queries my_queries.json --out some/folder

A queries file has the same shape as trigger_eval.json: [{"query": "...", "should_trigger": true}, ...].
Needs the Claude Code CLI on PATH. Results go to evals/<skill>/trigger_results.json (or --out/<skill>/...);
an earlier file is kept as a summary under "history", so you can compare before and after a description change.
"""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGINS = os.path.join(ROOT, "plugins")


def installed_plugins():
    """Plugin folders that have a manifest and at least one SKILL.md."""
    found = []
    for name in sorted(os.listdir(PLUGINS)):
        base = os.path.join(PLUGINS, name)
        if not os.path.isfile(os.path.join(base, ".claude-plugin", "plugin.json")):
            continue
        skills = os.path.join(base, "skills")
        if os.path.isdir(skills) and any(os.path.isfile(os.path.join(skills, d, "SKILL.md")) for d in os.listdir(skills)):
            found.append(name)
    return found


def skills_called(stream):
    """Names of the skills the model called, read from `claude -p --output-format stream-json` output."""
    called = []
    for line in stream.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") != "assistant":
            continue
        for block in event.get("message", {}).get("content", []) or []:
            if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Skill":
                value = (block.get("input") or {}).get("skill") or (block.get("input") or {}).get("name") or ""
                called.append(str(value).split(":")[-1])
    return called


def ask(model, query, plugin_names, timeout=240):
    claude = shutil.which("claude") or "claude"
    cmd = [claude, "-p", "--model", model, "--setting-sources", "", "--strict-mcp-config",
           "--output-format", "stream-json", "--verbose", "--max-turns", "3", "--allowedTools", "Skill"]
    for name in plugin_names:
        cmd += ["--plugin-dir", os.path.join(PLUGINS, name)]
    env = dict(os.environ, CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", ENABLE_CLAUDEAI_MCP_SERVERS="false")
    with tempfile.TemporaryDirectory() as tmp:
        run = subprocess.run(cmd, input=query, capture_output=True, text=True, cwd=tmp, env=env,
                             timeout=timeout, encoding="utf-8",
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if run.returncode != 0 and not run.stdout.strip():
        raise RuntimeError("claude failed: " + run.stderr[:300])
    return skills_called(run.stdout)


def load_queries(skill, args):
    if args.query:
        return [{"query": args.query, "should_trigger": args.expect == "yes"}]
    path = args.queries or os.path.join(ROOT, "evals", skill, "trigger_eval.json")
    with open(path, encoding="utf-8") as fh:
        cases = json.load(fh)
    if args.limit:
        yes = [c for c in cases if c["should_trigger"]][:args.limit]
        no = [c for c in cases if not c["should_trigger"]][:args.limit]
        cases = yes + no
    return cases


def summarise(rows):
    should = [r for r in rows if r["should_trigger"]]
    should_not = [r for r in rows if not r["should_trigger"]]
    return {"should": len(should), "fired": sum(r["fired"] for r in should),
            "should_not": len(should_not), "false_fires": sum(r["fired"] for r in should_not)}


def write_results(path, skill, model, plugin_names, rows, label):
    history = []
    if os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as fh:
                old = json.load(fh)
            history = old.get("history", [])
            history.append({"label": old.get("label"), "date": old.get("date"), "model": old.get("model"),
                            "summary": old.get("summary")})
        except ValueError:
            pass
    data = {"skill": skill, "label": label, "date": datetime.date.today().isoformat(), "model": model,
            "plugins_loaded": len(plugin_names), "summary": summarise(rows), "results": rows, "history": history}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skills", nargs="*", help="skills to test")
    ap.add_argument("--all", action="store_true", help="test every skill")
    ap.add_argument("--model", default="haiku")
    ap.add_argument("--limit", type=int, help="only this many should-fire and should-not-fire queries per skill")
    ap.add_argument("--query", help="one ad hoc query (needs exactly one skill and --expect)")
    ap.add_argument("--expect", choices=["yes", "no"], default="yes", help="should the ad hoc query fire the skill")
    ap.add_argument("--queries", help="JSON file shaped like trigger_eval.json (needs exactly one skill)")
    ap.add_argument("--out", help="write results under this folder instead of evals/")
    ap.add_argument("--label", default="", help="free text stored in the file, for example 'before' or 'after'")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    plugin_names = installed_plugins()
    skills = plugin_names if args.all else args.skills
    if not skills:
        ap.error("name at least one skill or use --all")
    if (args.query or args.queries) and len(skills) != 1:
        ap.error("--query and --queries need exactly one skill")
    for skill in skills:
        if skill not in plugin_names:
            ap.error("unknown skill or plugin without a SKILL.md: " + skill)

    jobs = [(skill, case) for skill in skills for case in load_queries(skill, args)]

    def run(job):
        skill, case = job
        for attempt in range(2):
            try:
                called = ask(args.model, case["query"], plugin_names)
                return skill, case, called
            except Exception as exc:  # retry once, then record the failure
                last = exc
        return skill, case, "error: %s" % last

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        outcomes = list(pool.map(run, jobs))

    today = datetime.date.today().isoformat()
    by_skill = {}
    failures = 0
    for skill, case, called in outcomes:
        if isinstance(called, str):
            failures += 1
            print("%s: %s" % (skill, called))
            continue
        by_skill.setdefault(skill, []).append({
            "query": case["query"], "should_trigger": case["should_trigger"],
            "fired": skill in called, "fired_skills": sorted(set(called)),
            "date": today, "model": args.model})
    for skill, rows in by_skill.items():
        folder = os.path.join(args.out, skill) if args.out else os.path.join(ROOT, "evals", skill)
        write_results(os.path.join(folder, "trigger_results.json"), skill, args.model, plugin_names, rows, args.label)
        s = summarise(rows)
        print("%-12s fired %d/%d should-fire, %d/%d false fires" % (
            skill, s["fired"], s["should"], s["false_fires"], s["should_not"]))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
