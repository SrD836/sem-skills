#!/usr/bin/env python3
"""Run one skill's evals with Claude models, with and without the skill, then grade them blind.
Standard library only. Needs the Claude Code CLI on PATH.

Usage: python scripts/run_eval.py <skill> [--models haiku,sonnet] [--grader sonnet] [--round 1]

Reads evals/<skill>/scenarios (files named a-*.md, b-*.md ...) and evals/<skill>/criteria.md.
Writes evals/<skill>/round-N/<model>-<with|baseline>-<letter>.md and round-N/grades.md.
Every run happens in an empty temp folder with user settings, CLAUDE.md files and MCP servers switched
off, so the only difference between "with" and "baseline" is the plugin.
"""
import argparse, glob, json, os, random, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def claude(model, prompt, plugin=None, timeout=900):
    cmd = ["claude", "-p", "--model", model, "--setting-sources", "", "--strict-mcp-config",
           "--output-format", "text"]
    if plugin:
        # Headless runs deny the Skill tool unless it is allowed; without this the "with skill" runs never load it.
        cmd += ["--plugin-dir", plugin, "--allowedTools", "Skill", "Read"]
    # No claude.ai connectors in headless eval runs: hundreds of runs in a row would otherwise hit connector rate limits.
    env = dict(os.environ, CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", ENABLE_CLAUDEAI_MCP_SERVERS="false")
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=tmp, env=env,
                           timeout=timeout, encoding="utf-8",
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if r.returncode != 0 and not r.stdout.strip():
        raise RuntimeError("claude failed: " + r.stderr[:500])
    return r.stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill")
    ap.add_argument("--models", default="haiku,sonnet")
    ap.add_argument("--grader", default="sonnet")
    ap.add_argument("--round", default="1")
    ap.add_argument("--skip-runs", action="store_true", help="only regrade existing outputs")
    a = ap.parse_args()
    ev = os.path.join(ROOT, "evals", a.skill)
    plugin = os.path.join(ROOT, "plugins", a.skill)
    out = os.path.join(ev, "round-" + a.round)
    os.makedirs(out, exist_ok=True)
    scen = {}
    for p in sorted(glob.glob(os.path.join(ev, "[a-z]-*.md"))):
        scen[os.path.basename(p)[0]] = open(p, encoding="utf-8").read().strip()
    if not scen:
        sys.exit("no scenario files found in " + ev)
    models = a.models.split(",")

    jobs = []
    for m in models:
        for cond in ("with", "baseline"):
            for letter, text in scen.items():
                path = os.path.join(out, "%s-%s-%s.md" % (m, "with-skill" if cond == "with" else "baseline", letter))
                prompt = text + "\n\nAnswer in English only."
                if cond == "with":
                    prompt = "Use the %s skill for this request.\n\n%s" % (a.skill, prompt)
                jobs.append((m, cond, letter, path, prompt))

    def run(j):
        m, cond, letter, path, prompt = j
        if a.skip_runs and os.path.exists(path):
            return path
        err = RuntimeError("no output")
        for _ in range(2):
            try:
                txt = claude(m, prompt, plugin if cond == "with" else None)
                if txt:
                    open(path, "w", encoding="utf-8").write(txt + "\n")
                    return path
            except Exception as e:  # retry once
                err = e
        raise err

    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(run, jobs))

    # blind grading
    labels = ["K%d" % i for i in range(1, len(jobs) + 1)]
    random.shuffle(labels)
    key = {}
    blocks = []
    for lab, (m, cond, letter, path, _) in zip(labels, jobs):
        key[lab + "-" + letter.upper()] = "%s %s %s" % (m, "with skill" if cond == "with" else "baseline", letter)
        blocks.append("### Answer %s-%s\n\n%s\n" % (lab, letter.upper(), open(path, encoding="utf-8").read()))
    random.shuffle(blocks)
    criteria = open(os.path.join(ev, "criteria.md"), encoding="utf-8").read()
    scen_txt = "\n\n".join("### Scenario %s\n\n%s" % (k.upper(), v) for k, v in scen.items())
    gp = ("You are a strict grader. Below are scenarios, criteria and labelled answers. You do not know how each answer "
          "was produced. Score every answer on every check of the criteria: 1 if it fully meets the check, 0 if not. "
          "Check arithmetic against the scenario numbers. Reply with ONE JSON object and nothing else, shaped as "
          '{"K1-A": {"scores": [1,0,...], "notes": "one short sentence"}, ...} with one entry per answer label, '
          "scores in the order of the checks.\n\n## Criteria\n\n%s\n\n## Scenarios\n\n%s\n\n## Answers\n\n%s"
          % (criteria, scen_txt, "\n".join(blocks)))
    raw = claude(a.grader, gp)
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        sys.exit("grader returned no JSON: " + raw[:300])
    grades = json.loads(m.group(0))
    groups = {}
    for lab, who in key.items():
        g = grades.get(lab)
        if not g:
            continue
        groups.setdefault(who.rsplit(" ", 1)[0], []).append((lab, who, g))
    n_checks = max(len(g["scores"]) for v in groups.values() for _, _, g in v)
    lines = ["# Round %s grades: %s" % (a.round, a.skill), "",
             "Blind grading by `%s`. Each answer was scored 0 or 1 on %d checks (`criteria.md`). "
             "One run per cell, so expect spread." % (a.grader, n_checks), "",
             "| Model and condition | Mean score | Per scenario |", "|---|---|---|"]
    for name in sorted(groups):
        rows = groups[name]
        tot = sum(sum(g["scores"]) for _, _, g in rows) / len(rows)
        per = ", ".join("%s: %d/%d" % (w.rsplit(" ", 1)[1].upper(), sum(g["scores"]), len(g["scores"])) for _, w, g in sorted(rows, key=lambda r: r[1]))
        lines.append("| %s | %.1f / %d | %s |" % (name, tot, n_checks, per))
    lines += ["", "## Notes from the grader", ""]
    for name in sorted(groups):
        for lab, who, g in sorted(groups[name], key=lambda r: r[1]):
            lines.append("- **%s** (%s): %s" % (lab, who, g.get("notes", "")))
    lines += ["", "## Key (revealed after grading)", ""]
    for lab, who in sorted(key.items()):
        lines.append("- %s = %s" % (lab, who))
    open(os.path.join(out, "grades.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines[:12]))


if __name__ == "__main__":
    main()
