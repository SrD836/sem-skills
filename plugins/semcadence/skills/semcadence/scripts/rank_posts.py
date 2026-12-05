#!/usr/bin/env python3
"""Rank your posts by bookmarks per 100 views.

Usage:
  python rank_posts.py posts.csv [--min-views 500] [--format md|json]
  cat posts.csv | python rank_posts.py - --min-views 300

Input: one post per line, CSV with or without a header. Columns, in this order:
title, views, bookmarks [, replies]. A "|" or a tab also works as separator.
Numbers may use thousands separators (2,400 or 2.400 are read as 2400).

Output: a table sorted by bookmarks per 100 views, the top 3, the lowest post and
a warning for every post with fewer views than --min-views, because a ratio from
a few hundred views can move a lot. Standard library only.
"""
import argparse
import csv
import io
import json
import re
import statistics
import sys


def to_int(s):
    s = s.strip().replace(" ", "")
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", s):
        s = re.sub(r"[.,]", "", s)
    if not re.fullmatch(r"\d+", s):
        raise ValueError("not a whole number: %r" % s)
    return int(s)


def read_rows(text):
    sep = "|" if "|" in text.splitlines()[0] else ("\t" if "\t" in text.splitlines()[0] else ",")
    rows = []
    for rec in csv.reader(io.StringIO(text), delimiter=sep, skipinitialspace=True):
        rec = [c.strip() for c in rec]
        if not any(rec):
            continue
        if len(rec) < 3:
            raise ValueError("need at least title, views, bookmarks: %r" % rec)
        title, views_s, bm_s = rec[0], rec[1], rec[2]
        if not re.search(r"\d", views_s):  # header line
            continue
        views, bm = to_int(views_s), to_int(bm_s)
        if views <= 0:
            raise ValueError("views must be above 0: %r" % title)
        if bm > views:
            raise ValueError("bookmarks cannot exceed views: %r" % title)
        rows.append({"title": title, "views": views, "bookmarks": bm, "per_100": round(100.0 * bm / views, 2)})
    if not rows:
        raise ValueError("no posts found")
    return rows


def rank(rows, min_views):
    rows = sorted(rows, key=lambda r: (-r["per_100"], -r["views"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
        r["low_views"] = r["views"] < min_views
    return rows


def render_md(rows, min_views):
    out = ["| # | Post | Views | Bookmarks | Bookmarks per 100 views | Note |", "|---|---|---|---|---|---|"]
    for r in rows:
        note = "few views, may be luck" if r["low_views"] else ""
        out.append("| %d | %s | %s | %d | %.2f | %s |" % (r["rank"], r["title"], format(r["views"], ","), r["bookmarks"], r["per_100"], note))
    top = ", ".join("#%d %s (%.2f)" % (r["rank"], r["title"], r["per_100"]) for r in rows[:3])
    out += ["", "Top 3: " + top, "Lowest: %s (%.2f)" % (rows[-1]["title"], rows[-1]["per_100"])]
    med = statistics.median(r["per_100"] for r in rows)
    out.append("Median: %.2f bookmarks per 100 views over %d posts." % (med, len(rows)))
    few = [r for r in rows if r["low_views"]]
    if few:
        out.append("Warning: %d post(s) have fewer than %d views. Treat the ranking as a first guess to test, not as proof." % (len(few), min_views))
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="CSV file, or - for stdin")
    ap.add_argument("--min-views", type=int, default=500)
    ap.add_argument("--format", choices=["md", "json"], default="md")
    a = ap.parse_args()
    try:
        text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
        rows = rank(read_rows(text), a.min_views)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(rows, indent=2, ensure_ascii=False) if a.format == "json" else render_md(rows, a.min_views))
    return 0


if __name__ == "__main__":
    sys.exit(main())
