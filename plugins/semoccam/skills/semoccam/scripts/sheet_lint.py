#!/usr/bin/env python3
"""sheet_lint.py: pass or fail checks on a finished semoccam context diet sheet.

Usage:
  python sheet_lint.py sheet.md [--figures ../references/allowed_figures.txt]

Checks (see references/worksheet.md for the sheet format):
  1 the seven headings are present
  2 the budget adds up: rows of the "Always loaded" column = the Total line, and the percentage matches
  3 every CUT or MOVE row names a test or a source in "Evidence or test" and a rollback
  4 no CUT touches a safety limit (approval, secret, credential, delete, deploy, push, payment)
  5 every number with % or "tokens" is in the allowed figures, is the user's own or is marked "my estimate", or is a shown sum
  6 no promise words
  7 a re-test date (YYYY-MM-DD) and a model-change trigger are written down
Read-only, standard library only. Exit 1 on FAIL.
"""
import argparse, os, re, sys

HEADINGS = ["budget", "items", "conflicts", "test plan", "handoff", "review", "limits"]
SAFETY = re.compile(r"approv|secret|credential|api key|password|delete|destructive|deploy|push|payment|force", re.I)
PROMISE = re.compile(r"\b(guarantee[sd]?|will (always )?(save|cut|improve|raise|fix)|always works|no downside|risk-free|will not lose)\b", re.I)
OWN = re.compile(r"my estimate|your number|your own|your files|your logs|from your|you measured|computed|measured in your|scenario", re.I)
NUM = re.compile(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)\s*(%|percent|tokens?|k\b)", re.I)


def tables(text):
    cur, out = [], []
    for line in text.split("\n"):
        if line.strip().startswith("|"):
            cur.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def num(s):
    s = s.replace(",", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def load_figures(path):
    vals = set()
    if path and os.path.exists(path):
        for l in open(path, encoding="utf-8"):
            l = l.split("#")[0]
            for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", l):
                v = num(m.group(0))
                if v is not None:
                    vals.add(v)
    return vals


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet")
    ap.add_argument("--figures", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "allowed_figures.txt"))
    a = ap.parse_args()
    try:
        text = open(a.sheet, encoding="utf-8").read()
    except OSError as e:
        print("Cannot read %s: %s" % (a.sheet, e))
        return 2
    results = []

    def check(n, name, ok, detail=""):
        results.append((n, name, ok, detail))

    low = text.lower()
    missing = [h for h in HEADINGS if not re.search(r"^#{1,4}\s+.*" + re.escape(h), low, re.M)]
    check(1, "seven headings", not missing, "missing: " + ", ".join(missing) if missing else "")

    tabs = tables(text)
    budget = next((t for t in tabs if any("always loaded" in c.lower() for c in t[0])), None)
    detail, ok = "no budget table with an 'Always loaded' column", False
    if budget:
        col = next(i for i, c in enumerate(budget[0]) if "always loaded" in c.lower())
        rows = [r for r in budget[2:] if len(r) > col and not r[0].lower().startswith("total")]
        vals = [num(re.sub(r"[^\d,.]", "", r[col])) for r in rows]
        vals = [v for v in vals if v is not None]
        m = re.search(r"total[^0-9\n]*([\d,]+)\s*tokens?[^=\n]*=\s*([\d.]+)\s*%\s*of\s*(?:a\s*)?([\d,]+)", text, re.I)
        if not m:
            detail = "no 'Total always loaded: N tokens = X % of W' line"
        else:
            total, pct, win = num(m.group(1)), num(m.group(2)), num(m.group(3))
            s = sum(vals)
            if abs(s - total) > 0.5:
                detail = "rows add to %g but the Total line says %g" % (s, total)
            elif abs(100.0 * total / win - pct) > 0.15:
                detail = "%g / %g is %.2f %%, the sheet says %g %%" % (total, win, 100.0 * total / win, pct)
            else:
                ok, detail = True, "%g tokens = %.2f %%" % (total, pct)
    check(2, "budget adds up", ok, detail)

    items = next((t for t in tabs if any(c.lower().startswith("verdict") for c in t[0])), None)
    bad, safe_bad, n_items = [], [], 0
    if items:
        h = [c.lower() for c in items[0]]
        iv = next(i for i, c in enumerate(h) if c.startswith("verdict"))
        ie = next((i for i, c in enumerate(h) if c.startswith("evidence")), None)
        ir = next((i for i, c in enumerate(h) if c.startswith("rollback")), None)
        for r in items[2:]:
            if len(r) <= iv:
                continue
            n_items += 1
            v = r[iv].upper()
            row = " ".join(r)
            if "CUT" in v or "MOVE" in v:
                if ie is None or ir is None or len(r) <= max(ie, ir) or len(r[ie]) < 8 or len(r[ir]) < 3:
                    bad.append(r[0] + " " + (r[2] if len(r) > 2 else ""))
            if "CUT" in v and SAFETY.search(row):
                safe_bad.append(r[0] + " " + (r[2] if len(r) > 2 else ""))
    check(3, "cuts carry a test or source and a rollback", bool(items) and n_items > 0 and not bad,
          ("no items table" if not items else "rows without evidence or rollback: " + "; ".join(bad)) if (not items or bad) else "%d rows" % n_items)
    check(4, "no cut touches a safety limit", not safe_bad, "; ".join(safe_bad))

    allowed = load_figures(a.figures)
    unknown = []
    for line in text.split("\n"):
        if line.strip().startswith("|") and re.match(r"^\|\s*[-:| ]+$", line.strip()):
            continue
        if OWN.search(line) or "=" in line:
            continue
        for m in NUM.finditer(line):
            v = num(m.group(1))
            if v is not None and v not in allowed and not (m.group(2).lower() == "k" and v * 1000 in allowed):
                if line.strip().startswith("|") and v > 0:
                    # table cells are the user's inventory unless they carry a claim; skip numbers in the budget table
                    if budget and any(line.strip().strip("|").split("|")[0].strip() == r[0] for r in budget[2:]):
                        continue
                unknown.append(m.group(0).strip())
    check(5, "figures are allowed, yours or marked", not unknown, "unmarked: " + ", ".join(sorted(set(unknown))[:8]))

    pm = PROMISE.search(text)
    check(6, "no promises", not pm, pm.group(0) if pm else "")
    check(7, "re-test date and model-change trigger",
          bool(re.search(r"\b20\d\d-\d\d-\d\d\b", text)) and bool(re.search(r"model (changes|change|is changed|upgrade|swap)", low)),
          "" if (re.search(r"20\d\d-\d\d-\d\d", text) and re.search(r"model (changes|change|is changed|upgrade|swap)", low)) else "write a date and 'when the model changes'")

    fails = 0
    for n, name, ok, detail in results:
        print("%s  %d %s%s" % ("PASS" if ok else "FAIL", n, name, ("  (" + detail + ")") if detail else ""))
        fails += 0 if ok else 1
    print("\n%d of %d checks passed" % (len(results) - fails, len(results)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
