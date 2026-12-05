#!/usr/bin/env python3
"""exposure_score.py: score how exposed a software or subscription business is to AI, on seven axes.

Standard library only (Python 3.8+). Read-only.

Usage:
    python exposure_score.py business.json [--json] [--sensitivity]
    python exposure_score.py --set rebuild_weeks=10 --set seat_revenue_pct=100 --set agent_task_share_pct=60 ...

Inputs (all optional; a missing input means that axis is "not measured"):
  rebuild_weeks          person-weeks one engineer with coding agents needs to rebuild what 80 % of customers use
  migration_days         person-days a typical customer needs today to move off the product
  migration_ai_cut_pct   share of that effort an AI agent can take over (0-100)
  seat_revenue_pct       share of revenue that is priced per human seat (0-100)
  agent_task_share_pct   share of the seat users' time spent on tasks agents already do acceptably (0-100)
  ui_value_pct           share of the value customers get through human screens, not through data, an API, a record or a rule (0-100)
  gatekeeper_pct         share of new customers that arrive through search, marketplaces, app stores or AI answers (0-100)
  platform_proximity     0 nobody ships anything close ... 4 the big platforms bundle an equivalent for free
  proprietary_data       0-3   data nobody else can get
  network_effects        0-3   each user makes it better for the others
  physical_or_licence    0-3   physical assets, a licence or a liability others cannot copy

Every axis becomes 0 (safe) to 4 (exposed) with the thresholds in THRESHOLDS below, then a weighted sum gives 0-100.
This is a heuristic designed for Semanalia, not a validated model: it forces the inputs into the open and ranks the drivers.
With fewer than 5 of 7 axes measured it prints a range, not a band.
Exit code: 0 ok, 2 bad input.
"""
import argparse
import json
import sys

WEIGHTS = {"build": 20, "lockin": 15, "seats": 15, "interface": 10, "gatekeeper": 10, "platform": 15, "protection": 15}
LABELS = {
    "build": "Build cost (rebuild time)",
    "lockin": "Lock-in (switching effort after AI)",
    "seats": "Seat exposure (per-seat revenue x agent-doable work)",
    "interface": "Interface dependence (value through screens)",
    "gatekeeper": "Gatekeeper dependence (how customers arrive)",
    "platform": "Platform proximity (labs ship it as a feature)",
    "protection": "Missing protection (data, network, assets, licence)",
}
BANDS = [(75, "severe"), (50, "high"), (25, "moderate"), (0, "low")]


def band(score):
    for lim, name in BANDS:
        if score >= lim:
            return name
    return "low"


def descending(value, cuts):
    """cuts = [(limit, score), ...] checked in order: value <= limit gives score; otherwise 0."""
    for lim, sc in cuts:
        if value <= lim:
            return sc
    return 0


def ascending(value, cuts):
    """cuts = [(limit, score), ...] checked in order: value >= limit gives score; otherwise 0."""
    for lim, sc in cuts:
        if value >= lim:
            return sc
    return 0


def num(d, k):
    v = d.get(k)
    if v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        raise ValueError("%s must be a number, got %r" % (k, v))


def axes(d):
    """Return {axis: (score or None, note)}."""
    out = {}
    rw = num(d, "rebuild_weeks")
    out["build"] = (None, "no rebuild estimate") if rw is None else (
        descending(rw, [(2, 4), (8, 3), (26, 2), (104, 1)]), "%g person-weeks" % rw)
    md, cut = num(d, "migration_days"), num(d, "migration_ai_cut_pct")
    if md is None:
        out["lockin"] = (None, "no migration estimate")
    else:
        cut = 0.0 if cut is None else cut
        eff = md * (1 - cut / 100.0)
        out["lockin"] = (descending(eff, [(1, 4), (5, 3), (20, 2), (60, 1)]), "%g days x (1 - %g %%) = %.1f days" % (md, cut, eff))
    sr, ts = num(d, "seat_revenue_pct"), num(d, "agent_task_share_pct")
    if sr is None or ts is None:
        out["seats"] = (None, "needs seat_revenue_pct and agent_task_share_pct")
    else:
        e = sr * ts / 100.0
        out["seats"] = (ascending(e, [(60, 4), (40, 3), (20, 2), (5, 1)]), "%g %% x %g %% = %.1f %% of revenue" % (sr, ts, e))
    ui = num(d, "ui_value_pct")
    out["interface"] = (None, "no estimate") if ui is None else (
        ascending(ui, [(80, 4), (60, 3), (40, 2), (20, 1)]), "%g %% of value through screens" % ui)
    gk = num(d, "gatekeeper_pct")
    out["gatekeeper"] = (None, "no estimate") if gk is None else (
        ascending(gk, [(70, 4), (50, 3), (30, 2), (10, 1)]), "%g %% of new customers via a gatekeeper" % gk)
    pp = num(d, "platform_proximity")
    if pp is None:
        out["platform"] = (None, "no estimate")
    else:
        if not 0 <= pp <= 4:
            raise ValueError("platform_proximity must be 0-4")
        out["platform"] = (int(pp), "proximity %d of 4" % pp)
    parts = [num(d, k) for k in ("proprietary_data", "network_effects", "physical_or_licence")]
    if all(p is None for p in parts):
        out["protection"] = (None, "no estimate")
    else:
        for p in parts:
            if p is not None and not 0 <= p <= 3:
                raise ValueError("data, network and licence scores are 0-3")
        s = sum(p or 0 for p in parts)
        miss = 0 if s >= 7 else 1 if s >= 5 else 2 if s >= 3 else 3 if s >= 1 else 4
        out["protection"] = (miss, "protection points %g of 9" % s)
    return out


def score(d):
    ax = axes(d)
    measured = {k: v[0] for k, v in ax.items() if v[0] is not None}
    wsum = sum(WEIGHTS[k] for k in measured)
    pts = {k: WEIGHTS[k] * s / 4.0 for k, s in measured.items()}
    point = (sum(pts.values()) * 100.0 / wsum) if wsum else None
    lo = sum(pts.values())
    hi = lo + sum(WEIGHTS[k] for k in WEIGHTS if k not in measured)
    return {"axes": ax, "points": pts, "measured": len(measured), "score": point, "lo": lo, "hi": hi}


def sensitivity(d, res):
    """What the score would be if each measured axis improved by one step (score - 1)."""
    out = []
    wsum = sum(WEIGHTS[k] for k, v in res["axes"].items() if v[0] is not None)
    for k, (s, _) in res["axes"].items():
        if s is not None and s > 0:
            out.append((k, WEIGHTS[k] / 4.0 * 100.0 / wsum))
    return sorted(out, key=lambda x: -x[1])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sensitivity", action="store_true")
    a = ap.parse_args(argv)
    d = {}
    try:
        if a.file:
            with open(a.file, encoding="utf-8") as fh:
                d = json.load(fh)
        for kv in a.set:
            k, _, v = kv.partition("=")
            d[k.strip()] = v.strip()
        res = score(d)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    if not isinstance(d, dict) or res["measured"] == 0:
        print("error: no usable input. Give at least one of the inputs listed in --help.", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps({"name": d.get("name"), "score": res["score"], "range": [res["lo"], res["hi"]], "coverage": res["measured"],
                          "band": band(res["score"]) if res["measured"] >= 5 else None,
                          "axes": {k: {"score": v[0], "note": v[1], "weight": WEIGHTS[k]} for k, v in res["axes"].items()}}, indent=2))
        return 0
    print("Exposure scorecard%s" % (": " + str(d["name"]) if d.get("name") else ""))
    print("%-52s %5s %6s %7s  %s" % ("axis", "score", "weight", "points", "input"))
    for k in WEIGHTS:
        s, note = res["axes"][k]
        if s is None:
            print("%-52s %5s %6d %7s  %s" % (LABELS[k], "n/m", WEIGHTS[k], "-", note))
        else:
            print("%-52s %5d %6d %7.2f  %s" % (LABELS[k], s, WEIGHTS[k], res["points"][k], note))
    print()
    print("coverage: %d of 7 axes measured" % res["measured"])
    if res["measured"] >= 5:
        print("Exposure: %.1f / 100 (%s), computed on the measured axes (weights rescaled to 100)" % (res["score"], band(res["score"])))
    else:
        print("Exposure: not enough axes for a band. Range %.1f to %.1f / 100 (unmeasured axes set to 0 and to 4)." % (res["lo"], res["hi"]))
    drivers = sorted(((res["points"][k], k) for k in res["points"]), reverse=True)[:3]
    print("Biggest drivers: " + ", ".join("%s (%.1f points)" % (k, p) for p, k in drivers))
    if a.sensitivity:
        print("\nIf one axis improved by one step, the score would drop by:")
        for k, delta in sensitivity(d, res):
            print("  %-12s -%.1f points" % (k, delta))
    print("\nHeuristic by Semanalia, not a validated model and not investment advice. Inputs are estimates unless the user measured them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
