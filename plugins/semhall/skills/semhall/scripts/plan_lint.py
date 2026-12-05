#!/usr/bin/env python3
"""plan_lint.py: check a written exposure sheet for the parts that make it misleading.

Standard library only (Python 3.8+). Read-only.

Usage:
    python plan_lint.py sheet.md [--allowed references/allowed_figures.txt]

The sheet is the output of the semhall skill (see references/worksheets.md, "Exposure sheet"). Keep its headings:
Headline, Scorecard, Seat squeeze, Lock-in, Margin and value, Claims, What stays scarce, Tripwires, Limits.
Checks (each prints PASS or FAIL):
  1  a Headline line "Exposure: NN / 100 (band)" or "Exposure range LO to HI / 100", with "coverage n of 7"
  2  a Scorecard table with the 7 axes, each with a score from 0 to 4
  3  coverage and band agree: 5 or more axes measured gives a band; fewer gives only a range
  4  no investment advice: no buy / sell / hold calls, price targets or "undervalued" / "overvalued"
  5  no promises or dates for a business's fate ("will die", "guaranteed", "by 2030 it will")
  6  every percentage and multiple is allowed (references/allowed_figures.txt), marked "(your data)" or "(my estimate)", or shown as arithmetic ("=")
  7  Tripwires: at least 4 rows, each with a metric, a number and a date (YYYY-MM-DD)
  8  Limits section that says it is a heuristic and not investment advice; and if the sheet judges a third party's text, it states what that author owns or sells (or that it was not checked)
Exit code: 0 all pass, 1 any fail, 2 input error.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ALLOWED = os.path.join(os.path.dirname(HERE), "references", "allowed_figures.txt")
AXES = ["build", "lock-in", "seat", "interface", "gatekeeper", "platform", "protection"]


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^\s{0,3}#{1,4}\s+(.*?)\s*#*\s*$", line)
        if m:
            cur = m.group(1).strip().lower()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def find(secs, word):
    for k, v in secs.items():
        if word in k:
            return v
    return None


def table_rows(body):
    rows = []
    for line in (body or "").splitlines():
        if line.strip().startswith("|") and not re.match(r"^\s*\|[\s:\-|]+\|\s*$", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[1:] if rows else []


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet")
    ap.add_argument("--allowed", default=DEFAULT_ALLOWED)
    a = ap.parse_args(argv)
    try:
        text = open(a.sheet, encoding="utf-8").read()
    except OSError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    allowed = set()
    if os.path.exists(a.allowed):
        for line in open(a.allowed, encoding="utf-8"):
            line = line.split("#")[0].strip()
            if line:
                allowed.add(line)
    secs = sections(text)
    results = []

    def check(n, ok, msg):
        results.append((n, ok, msg))

    head = find(secs, "headline") or text[:600]
    m1 = re.search(r"exposure\s*:?\s*(\d+(?:[.,]\d+)?)\s*/\s*100\s*\(?\s*(low|moderate|high|severe)?", head, re.I)
    m1r = re.search(r"exposure\s+range\s*:?\s*(\d+(?:[.,]\d+)?)\s*(?:to|-)\s*(\d+(?:[.,]\d+)?)\s*/\s*100", head, re.I)
    cov = re.search(r"coverage\s*:?\s*(\d)\s*(?:of|/)\s*7", head + text, re.I)
    check(1, bool((m1 or m1r) and cov), "Headline has 'Exposure: NN / 100 (band)' or 'Exposure range LO to HI / 100' and 'coverage n of 7'")
    sc = find(secs, "scorecard")
    rows = table_rows(sc)
    got = set()
    ok2 = True
    for r in rows:
        first = r[0].lower() if r else ""
        for ax in AXES:
            if ax.replace("-", "") in first.replace("-", "").replace(" ", ""):
                got.add(ax)
    for r in rows:
        if not any(re.fullmatch(r"[0-4]|n/m|not measured", c.strip(), re.I) for c in r[1:]):
            ok2 = False
    check(2, len(got) >= 7 and ok2, "Scorecard table covers all 7 axes, each with a score 0-4 or n/m (found %d of 7 axes)" % len(got))
    if cov and (m1 or m1r):
        n = int(cov.group(1))
        has_band = bool(m1 and m1.group(2))
        check(3, (n >= 5 and has_band) or (n < 5 and bool(m1r) and not has_band),
              "coverage %d of 7 and %s" % (n, "a band is given" if has_band else "only a range is given"))
    else:
        check(3, False, "coverage and band cannot be compared (headline missing)")
    adv = re.compile(r"\b(?:you should (?:buy|sell|hold|invest)|buy rating|sell rating|price target|target price|undervalued|overvalued|strong buy|a buy\b|worth buying)\b", re.I)
    bad = [l.strip()[:70] for l in text.splitlines() if adv.search(l) and not re.search(r"\b(?:not|no|never|without)\b", l, re.I)]
    check(4, not bad, "no investment advice" + ("" if not bad else " -> " + "; ".join(bad[:2])))
    prom = re.compile(r"\b(?:will (?:die|be dead|collapse|disappear|vanish)|guarantee[ds]?|certain to|is doomed|will definitely|inevitabl[ey])\b|\bby (?:20\d\d),? (?:it|they|the company) will\b", re.I)
    bp = [l.strip()[:70] for l in text.splitlines() if prom.search(l) and not re.search(r"\b(?:not|no|never|does not|cannot)\b", l, re.I)]
    check(5, not bp, "no promises or fates" + ("" if not bp else " -> " + "; ".join(bp[:2])))
    badf = []
    for line in text.splitlines():
        if re.match(r"^\s*\|[\s:\-|]+\|\s*$", line):
            continue
        for m in re.finditer(r"(\d+(?:[.,]\d+)?)\s*(%|x\b|×|times\b)", line, re.I):
            val = m.group(1).replace(",", ".")
            if val in allowed or re.search(r"your data|my estimate|=|weight|coverage|score|points", line, re.I):
                continue
            badf.append("%s%s in: %s" % (val, m.group(2), line.strip()[:60]))
    check(6, not badf, "every percentage and multiple is allowed, marked or shown as arithmetic" + ("" if not badf else " -> " + "; ".join(badf[:3])))
    tw = find(secs, "tripwire")
    trs = table_rows(tw)
    good = [r for r in trs if re.search(r"\d{4}-\d{2}-\d{2}", " ".join(r)) and re.search(r"\d", " ".join(r[:-1] if len(r) > 1 else r))]
    check(7, len(good) >= 4, "Tripwires: %d row(s) with a metric, a number and a date (need 4)" % len(good))
    lim = find(secs, "limit") or ""
    third = re.search(r"\b(?:essay|thread|article|post by|written by|according to)\b", text, re.I)
    ok8 = bool(re.search(r"heuristic", lim, re.I) and re.search(r"not (?:an? )?(?:investment|financial) advice", lim, re.I))
    if third and re.search(r"\b(?:essay|thread|article)\b", text, re.I):
        ok8 = ok8 and bool(re.search(r"\b(?:owns?|sells?|interest|holds?|not checked|did not check|conflict)\b", text, re.I))
    check(8, ok8, "Limits say heuristic and not investment advice; a judged text states its author's interest or that it was not checked")
    for n, ok, msg in results:
        print("%d  %s  %s" % (n, "PASS" if ok else "FAIL", msg))
    fails = sum(1 for _, ok, _ in results if not ok)
    print("\n%d of %d checks passed." % (len(results) - fails, len(results)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
