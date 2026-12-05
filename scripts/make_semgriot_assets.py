#!/usr/bin/env python3
"""Builds the semgriot card (assets/skills/semgriot.svg) and cover (assets/covers/semgriot.svg).
Reuses the helpers of make_assets.py without running its writes, so it never touches the other skills' artwork.
Run from anywhere: python scripts/make_semgriot_assets.py"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_assets.py"), encoding="utf-8").read()
cut = src.index('write(OUT + "/logo.svg"')
ns = {"__file__": os.path.join(HERE, "make_assets.py"), "__name__": "make_assets_helpers"}
exec(compile(src[:cut], "make_assets.py", "exec"), ns)

OUT = ns["OUT"]
head, titlebar, logo_s, pixel_text, mono, runs = (ns[k] for k in ("head", "titlebar", "logo_s", "pixel_text", "mono", "runs"))
BG, TEXT, GREEN, AMBER, BLUE, VIOLET, MUTED, EDGE, ADV = (ns[k] for k in ("BG", "TEXT", "GREEN", "AMBER", "BLUE", "VIOLET", "MUTED", "EDGE", "ADV"))

# Round 1 (blind grading, 14 checks x 3 scenarios = 42; one run per cell).
RESULTS = [("Haiku", 12, 40), ("Sonnet", 17, 41)]

CARD = dict(kind="Thinking", col=VIOLET, post="013", slug="013-tuan-le-addictive-storytelling",
            ptitle="Is There Real Science Behind Addictive Storytelling?",
            desc="Checks a story that has to grip and be shared: five jobs, evidence tags, claim ledger and a five-test honesty gate.",
            steps="brief › stop › stay › feel › finish › send › honesty gate › test",
            max=42, rows=RESULTS, note="Round 1, 1 run per case, 3 cases, graded blind")


def make_cover():
    W, H = 1280, 640
    svg = head(W, H, "semgriot cover", "A dark terminal window with the Semanalia pixel S logo, the name semgriot, the line A story that grips. And stays true., the five steps stop, stay, feel, finish and send, the scores of the blind test and the command /plugin install semgriot@sem-skills.", blink=True)
    svg += '<defs><radialGradient id="g" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="%s" stop-opacity=".16"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>' % (VIOLET, VIOLET)
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += titlebar(40, 40, 1200, 560, "~/sem-skills/plugins/semgriot", size=18, r=14, bar=48)
    svg += '<circle cx="210" cy="360" r="230" fill="url(#g)"/>'
    svg += logo_s(100, 250, 220)
    X = 390
    svg += runs(X, 170, 24, [("~/semgriot", BLUE), (" $ ", MUTED), ("/semgriot:review script.txt", GREEN)])
    svg += pixel_text(X, 196, "semgriot", 12, TEXT)
    svg += '<rect x="%d" y="318" width="228" height="8" fill="%s"/>' % (X, AMBER)
    svg += mono(X, 382, 34, "A story that grips. And stays true.", GREEN, bold=True)
    cw = 22 * ADV
    x = X
    for i, n in enumerate(["stop", "stay", "feel", "finish", "send"]):
        svg += mono(x, 438, 22, n, VIOLET)
        x += len(n) * cw
        if i < 4:
            svg += mono(x + cw, 438, 22, "›", AMBER)
            x += 3 * cw
    svg += '<rect x="%d" y="452" width="%g" height="3" fill="%s"/>' % (X, x - X, VIOLET)
    svg += mono(X, 478, 16, "five jobs of a story, every tip tagged A to D by how strong its evidence is", MUTED)
    svg += runs(X, 512, 20, [("blind test, 14 checks x 3 cases: ", MUTED), ("Haiku 12", AMBER), (" › ", MUTED), ("40", GREEN), ("  Sonnet 17", AMBER), (" › ", MUTED), ("41", GREEN)])
    svg += '<rect x="%d" y="536" width="790" height="48" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (X, BG, EDGE)
    svg += runs(X + 24, 568, 24, [("$ ", GREEN), ("/plugin install ", TEXT), ("semgriot@sem-skills", BLUE)])
    cx = X + 24 + len("$ /plugin install semgriot@sem-skills") * 24 * ADV + 10
    svg += '<rect class="c" x="%g" y="548" width="14" height="26" fill="%s"/>' % (cx, AMBER)
    svg += "</svg>"
    return svg


os.makedirs(OUT + "/covers", exist_ok=True)
ns["write"](OUT + "/skills/semgriot.svg", ns["make_card"]("semgriot", CARD))
ns["write"](OUT + "/covers/semgriot.svg", make_cover())
print("ok")
