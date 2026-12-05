#!/usr/bin/env python3
"""review_sample.py: pick which agent-written changes a human must read in depth.

Standard library only (Python 3.8+). Read-only.

Usage:
    python review_sample.py changes.csv [--high 1.0] [--medium 0.5] [--low 0.2] [--big 400] [--seed 1]

CSV columns (header required):
    id        pull request or change id
    risk      low, medium or high (set it by what breaks if the change is wrong, not by size)
    lines     lines changed
    agent     y or n (only agent-written changes are sampled; human-written ones are skipped)
    title     optional

Rules
    - every change with risk high is picked (rate --high, default 1.0);
    - a share of the medium and of the low ones is picked at random (defaults 0.5 and 0.2), rounded up and at least one
      per class that has any;
    - any change with at least --big lines (default 400) is picked whatever its risk;
    - the draw is reproducible: same file and same --seed, same picks. Write the seed down.
The rates and the 400 lines are choices of this skill, not research results: a human who reads every diff
of an agent factory is a different design from one who samples, and the essay "Resisting Cognitive Surrender"
(Kunal, 2026) says that for systems that matter you spend your own time. The point is to make the sample explicit,
repeatable and weighted by risk, so "I looked at a few" becomes a rule.
Exit code: 0 ok, 2 input error.
"""
import argparse
import csv
import math
import random
import sys


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError("the file has no rows")
    need = {"id", "risk", "lines", "agent"}
    if need - set(rows[0].keys()):
        raise ValueError("missing columns: " + ", ".join(sorted(need - set(rows[0].keys()))))
    out = []
    for i, r in enumerate(rows, start=2):
        risk = r["risk"].strip().lower()
        if risk not in ("low", "medium", "high"):
            raise ValueError("line %d: risk must be low, medium or high" % i)
        try:
            lines = int(r["lines"])
        except ValueError:
            raise ValueError("line %d: lines must be a whole number" % i)
        agent = r["agent"].strip().lower() in ("y", "yes", "s", "si", "sí", "true", "1")
        out.append({"id": r["id"].strip(), "risk": risk, "lines": lines, "agent": agent, "title": (r.get("title") or "").strip()})
    return out


def pick(items, high=1.0, medium=0.5, low=0.2, big=400, seed=1):
    rng = random.Random(seed)
    pool = [i for i in items if i["agent"]]
    rate = {"high": high, "medium": medium, "low": low}
    chosen, reason = {}, {}
    for i in pool:
        if i["lines"] >= big:
            chosen[i["id"]] = i
            reason[i["id"]] = "big change (%d lines)" % i["lines"]
    for cls in ("high", "medium", "low"):
        group = sorted((i for i in pool if i["risk"] == cls), key=lambda x: x["id"])
        if not group:
            continue
        want = max(1, math.ceil(rate[cls] * len(group))) if rate[cls] > 0 else 0
        already = [i for i in group if i["id"] in chosen]
        rest = [i for i in group if i["id"] not in chosen]
        need = max(0, want - len(already))
        for i in rng.sample(rest, min(need, len(rest))):
            chosen[i["id"]] = i
            reason[i["id"]] = "risk %s, drawn at rate %g" % (cls, rate[cls])
    return pool, [(chosen[k], reason[k]) for k in sorted(chosen)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("changes")
    ap.add_argument("--high", type=float, default=1.0)
    ap.add_argument("--medium", type=float, default=0.5)
    ap.add_argument("--low", type=float, default=0.2)
    ap.add_argument("--big", type=int, default=400)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args(argv)
    for name in ("high", "medium", "low"):
        if not 0 <= getattr(a, name) <= 1:
            print("error: --%s must be between 0 and 1" % name, file=sys.stderr)
            return 2
    try:
        items = load(a.changes)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    pool, picked = pick(items, a.high, a.medium, a.low, a.big, a.seed)
    skipped = len(items) - len(pool)
    print("agent-written changes: %d of %d rows (%d human-written skipped); seed %d" % (len(pool), len(items), skipped, a.seed))
    for i, why in picked:
        print("  READ %-8s %-6s %5d lines  %s  [%s]" % (i["id"], i["risk"], i["lines"], i["title"][:40], why))
    if pool:
        print("a human reads %d of %d = %.1f %%" % (len(picked), len(pool), 100.0 * len(picked) / len(pool)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
