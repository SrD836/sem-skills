#!/usr/bin/env python3
"""Builds the semcadence card (assets/skills/semcadence.svg) and its cover (assets/covers/semcadence.svg).
Reuses the helpers of make_assets.py without running its writes, so other skills' artwork is untouched.
Run from anywhere: python scripts/make_assets_semcadence.py. Edit RESULTS when the eval numbers change."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_assets.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(HERE, "make_assets.py"), "__name__": "make_assets_helpers"}
exec(compile(src.split('\nwrite(OUT + "/logo.svg"')[0], "make_assets.py", "exec"), ns)
g = ns.__getitem__

# checks passed out of 45 (3 scenarios x 15 checks): (baseline, with skill), sums of the three scenario scores
RESULTS = {"Haiku": (0, 0), "Sonnet": (0, 0)}
if len(sys.argv) == 5:
    RESULTS = {"Haiku": (int(sys.argv[1]), int(sys.argv[2])), "Sonnet": (int(sys.argv[3]), int(sys.argv[4]))}

CARD = dict(kind="Technical", col=g("BLUE"), post="010", slug="010-growing-on-x-open-code",
            ptitle="Is X's Open Code the Key to Growing There?",
            desc="Checks growth advice for X against the published code, ranks your posts by bookmarks per view and plans the week.",
            steps="claims > ranking > pillar idea > packaging > week > test".replace(" > ", " › "),
            max=45, rows=[(m, a, b) for m, (a, b) in RESULTS.items()], note="Graded blind, 3 cases x 15 checks, 1 run each")


def cover():
    W, H = 1280, 640
    BG, PANEL, EDGE, TEXT, MUTED = g("BG"), g("PANEL"), g("EDGE"), g("TEXT"), g("MUTED")
    GREEN, AMBER, BLUE = g("GREEN"), g("AMBER"), g("BLUE")
    mono, runs, pixel_text, pixel_width, head, titlebar, ADV = (g(k) for k in ("mono", "runs", "pixel_text", "pixel_width", "head", "titlebar", "ADV"))
    svg = head(W, H, "semcadence", "A dark terminal window with the pixel name semcadence, the line Read the code before you copy the hack, "
               "three claim checks with their verdicts, the eval result and the install command /plugin install semcadence@sem-skills.", blink=True)
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += '<rect x="40" y="40" width="1200" height="560" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (PANEL, EDGE)
    svg += titlebar(40, 40, 1200, 560, "~/sem-skills/plugins/semcadence", size=18, r=14, bar=48)
    svg += pixel_text(100, 126, "semcadence", 9, BLUE)
    tw = len("Technical") * ADV * 20 + 30
    svg += '<rect x="%g" y="132" width="%g" height="36" rx="6" fill="none" stroke="%s" stroke-width="2"/>' % (1180 - tw, tw, BLUE)
    svg += mono(1180 - tw / 2, 157, 20, "Technical", BLUE, anchor="middle")
    svg += '<rect x="100" y="230" width="210" height="6" fill="%s"/>' % AMBER
    svg += mono(100, 282, 32, "Read the code before you copy the hack.", GREEN, bold=True)
    # three claim checks with their verdicts, from the dated evidence
    svg += '<rect x="100" y="312" width="1080" height="150" rx="10" fill="%s" stroke="%s" stroke-width="2"/>' % (BG, EDGE)
    rows = [("one report cancels 468 likes", "contradicted", AMBER), ("posts leave For You after 48 hours", "in the code", GREEN),
            ("post at 8am, reply in 30 minutes", "not found", BLUE)]
    for i, (claim, verdict, col) in enumerate(rows):
        y = 354 + i * 40
        svg += runs(128, y, 22, [("$ ", GREEN), ("claim ", MUTED), ('"%s"' % claim, TEXT)])
        svg += mono(1152, y, 22, verdict, col, bold=True, anchor="end")
    # eval line and install line
    (hb, hw), (sb, sw) = RESULTS["Haiku"], RESULTS["Sonnet"]
    svg += runs(100, 500, 22, [("evals ", MUTED), ("Haiku %d → %d" % (hb, hw), TEXT), ("  ", TEXT), ("Sonnet %d → %d" % (sb, sw), TEXT), (" of 45 checks, graded blind", MUTED)])
    svg += '<rect x="100" y="524" width="880" height="48" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (BG, EDGE)
    svg += runs(124, 556, 24, [("$ ", GREEN), ("/plugin install ", TEXT), ("semcadence@sem-skills", BLUE)])
    cx = 124 + len("$ /plugin install semcadence@sem-skills") * 24 * ADV + 10
    svg += '<rect class="c" x="%g" y="534" width="13" height="28" fill="%s"/>' % (cx, AMBER)
    svg += "</svg>"
    return svg


def main():
    out = os.path.dirname(HERE) + "/assets"
    os.makedirs(out + "/covers", exist_ok=True)
    ns["write"](out + "/skills/semcadence.svg", ns["make_card"]("semcadence", CARD))
    ns["write"](out + "/covers/semcadence.svg", cover())
    print("ok", RESULTS)


if __name__ == "__main__":
    main()
