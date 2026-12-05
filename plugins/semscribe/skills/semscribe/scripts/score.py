#!/usr/bin/env python3
"""Score eval results with their noise and apply the keep/discard rule.

Input: a CSV with the columns  case,version,run,pass  (pass is 1 or 0).
Optional columns: heldout (1 for held-out cases), cost, seconds.

  python score.py results.csv                      # first version in the file is the baseline
  python score.py results.csv --baseline v1 --candidate v2
  python score.py results.csv --json

For each version it prints passes out of runs with a 95 % Wilson range, and the number of cases
that pass in a majority of their runs. For the pair baseline/candidate it compares case by case:
a case counts as improved when its pass rate across runs went up and as worse when it went down.
The decision uses an exact two-sided sign test on those counts: KEEP only when improved > worse
and p < 0.05 (6-0, 8-1, 10-2, 12-3 and better). Held-out cases are reported separately and
are never part of the decision.

Standard library only. Exit code: 0 for KEEP, 1 for DISCARD (no evidence), 2 for bad input.
"""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def sign_p(wins, losses):
    n = wins + losses
    if n == 0:
        return 1.0
    m = min(wins, losses)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(m + 1)) / 2 ** n)


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        need = {"case", "version", "run", "pass"}
        if not reader.fieldnames or not need <= set(reader.fieldnames):
            sys.exit("score.py: the CSV needs the columns case,version,run,pass")
        for i, r in enumerate(reader, start=2):
            if r["pass"] not in ("0", "1"):
                print("score.py: line %d: pass must be 0 or 1" % i, file=sys.stderr)
                sys.exit(2)
            rows.append(r)
    if not rows:
        sys.exit("score.py: the CSV has no rows")
    return rows


def summarise(rows, version, heldout):
    sel = [r for r in rows if r["version"] == version and (r.get("heldout", "0") == "1") == heldout]
    per_case = defaultdict(list)
    for r in sel:
        per_case[r["case"]].append(int(r["pass"]))
    k = sum(sum(v) for v in per_case.values())
    n = sum(len(v) for v in per_case.values())
    majority = sum(1 for v in per_case.values() if sum(v) * 2 > len(v))
    lo, hi = wilson(k, n)
    cost = sum(float(r.get("cost") or 0) for r in sel)
    secs = sum(float(r.get("seconds") or 0) for r in sel)
    return {"version": version, "heldout": heldout, "cases": len(per_case), "runs": n, "passes": k,
            "share": k / n if n else 0.0, "low": lo, "high": hi, "majority_cases": majority,
            "cost": cost, "seconds": secs, "per_case": {c: sum(v) / len(v) for c, v in per_case.items()}}


def compare(a, b):
    improved = worse = same = 0
    for case, pa in a["per_case"].items():
        pb = b["per_case"].get(case)
        if pb is None:
            continue
        if pb > pa:
            improved += 1
        elif pb < pa:
            worse += 1
        else:
            same += 1
    p = sign_p(improved, worse)
    return {"improved": improved, "worse": worse, "same": same, "p": p,
            "keep": improved > worse and p < 0.05}


def fmt(s):
    line = "%-12s %d of %d runs (%d cases)  %.0f %%  range %.0f to %.0f %%  cases passing in most runs: %d" % (
        s["version"], s["passes"], s["runs"], s["cases"], 100 * s["share"], 100 * s["low"], 100 * s["high"],
        s["majority_cases"])
    if s["cost"] or s["seconds"]:
        line += "  cost %.2f  time %.0f s" % (s["cost"], s["seconds"])
    return line


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--baseline")
    ap.add_argument("--candidate")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    rows = load(a.csv)
    versions = []
    for r in rows:
        if r["version"] not in versions:
            versions.append(r["version"])
    base = a.baseline or versions[0]
    cand = a.candidate or (versions[1] if len(versions) > 1 else None)
    for v in (base, cand):
        if v and v not in versions:
            sys.exit("score.py: version %r not in the file (found: %s)" % (v, ", ".join(versions)))
    out = {"tuning": [summarise(rows, v, False) for v in versions],
           "heldout": [summarise(rows, v, True) for v in versions
                       if any(r["version"] == v and r.get("heldout", "0") == "1" for r in rows)]}
    decision = None
    if cand:
        tb = next(s for s in out["tuning"] if s["version"] == base)
        tc = next(s for s in out["tuning"] if s["version"] == cand)
        decision = compare(tb, tc)
        out["decision"] = dict(decision, baseline=base, candidate=cand)
        hb = next((s for s in out["heldout"] if s["version"] == base), None)
        hc = next((s for s in out["heldout"] if s["version"] == cand), None)
        if hb and hc:
            out["heldout_compare"] = compare(hb, hc)
    if a.json:
        for group in ("tuning", "heldout"):
            for s in out[group]:
                s.pop("per_case", None)
        print(json.dumps(out, indent=2))
    else:
        print("Tuning cases")
        for s in out["tuning"]:
            print("  " + fmt(s))
        if out["heldout"]:
            print("Held-out cases (not used for the decision)")
            for s in out["heldout"]:
                print("  " + fmt(s))
                if s["cases"] < 8:
                    print("    only %d held-out cases: one case is worth %.0f points" % (s["cases"], 100 / s["cases"]))
        if decision:
            print("\nCase by case, %s against %s: %d improved, %d worse, %d unchanged, p = %.3f" % (
                cand, base, decision["improved"], decision["worse"], decision["same"], decision["p"]))
            print("Decision: " + ("KEEP %s" % cand if decision["keep"] else
                                  "DISCARD %s (no evidence it is better; keep the simpler version)" % cand))
            hc = out.get("heldout_compare")
            if hc:
                print("Held-out, %s against %s: %d improved, %d worse, %d unchanged (report only)" % (
                    cand, base, hc["improved"], hc["worse"], hc["same"]))
    sys.exit(0 if (decision and decision["keep"]) else 1)


if __name__ == "__main__":
    main()
