#!/usr/bin/env python3
"""tool_lint.py: lint tool definitions so each rule is stated once, in the interface.

Usage:
  python tool_lint.py tools.json [--system system.md] [--max-tools 20] [--json]

tools.json can be a list of tools or an object holding "tools" or "function_declarations".
Reads the Gemini, Anthropic (input_schema), OpenAI (type=function) and Interactions shapes.
Read-only, standard library only. Token counts are estimates (characters / 4).
Exit code 1 when a FAIL is found, 0 otherwise (warnings do not fail).
"""
import argparse, json, math, re, sys

ENUM_PROSE = re.compile(r"(one of|either|must be|can be|values?:|options?:|allowed|valid values)[^.]{0,60}['\"`][\w-]+['\"`][^.]{0,25}['\"`][\w-]+['\"`]", re.I)
RULE_WORDS = re.compile(r"\b(always|never|prefer|should|must|only|do not|don't)\b", re.I)


def toks(x):
    return int(math.ceil(len(x) / 4.0))


def normalise(raw):
    if isinstance(raw, dict):
        for k in ("tools", "function_declarations", "functionDeclarations"):
            if k in raw:
                raw = raw[k]
                break
        else:
            raw = [raw]
    out = []
    for t in raw:
        if not isinstance(t, dict):
            continue
        if "function_declarations" in t or "functionDeclarations" in t:
            out.extend(normalise(t))
            continue
        if t.get("type") == "function" and isinstance(t.get("function"), dict):
            t = t["function"]
        name = t.get("name")
        if not name:
            continue
        schema = t.get("input_schema") or t.get("parameters") or t.get("inputSchema") or {}
        out.append({"name": name, "description": t.get("description", "") or "", "schema": schema,
                    "examples": t.get("input_examples") or t.get("examples") or [], "raw": t})
    return out


def walk(schema, path=""):
    if not isinstance(schema, dict):
        return
    yield path, schema
    for k, v in (schema.get("properties") or {}).items():
        yield from walk(v, path + "." + k if path else k)
    if isinstance(schema.get("items"), dict):
        yield from walk(schema["items"], path + "[]")


def words(s):
    return set(re.findall(r"[a-z]{3,}", s.lower()))


def lint(tools, system, max_tools):
    findings = []  # (level, tool, message)
    for t in tools:
        n, d = t["name"], t["description"]
        if len(d.split()) < 6:
            findings.append(("WARN", n, "description under 6 words: the model has to guess when to use it"))
        if len(d.split()) > 150:
            findings.append(("WARN", n, "description over 150 words: long usage essays belong in a skill or a script"))
        sch = t["schema"] if isinstance(t["schema"], dict) else {}
        if sch and not sch.get("required") and sch.get("properties"):
            findings.append(("WARN", n, "no required fields declared"))
        for path, node in walk(sch):
            if node.get("type") == "object" and node.get("properties") and node.get("additionalProperties") is not False:
                findings.append(("INFO", n, "object '%s' allows extra fields (additionalProperties not false)" % (path or "root")))
            desc = node.get("description", "") or ""
            if node.get("type") == "string" and not node.get("enum") and ENUM_PROSE.search(desc):
                findings.append(("FAIL", n, "'%s' lists allowed values in prose; use an enum" % path))
            if path and not node.get("type") and "$ref" not in node and "enum" not in node and "anyOf" not in node:
                findings.append(("WARN", n, "'%s' has no type" % path))
        if t["examples"] or re.search(r"\bexamples?\s*:", d, re.I):
            size = toks(json.dumps(t["examples"])) if t["examples"] else toks(d)
            findings.append(("INFO", n, "carries examples (about %d tokens): test the tool without them" % size))
    for i in range(len(tools)):
        for j in range(i + 1, len(tools)):
            a, b = words(tools[i]["description"]), words(tools[j]["description"])
            if a and b:
                jac = len(a & b) / float(len(a | b))
                if jac >= 0.6:
                    findings.append(("WARN", tools[i]["name"] + " / " + tools[j]["name"],
                                     "descriptions overlap %.0f%%: merge the tools or say when each applies" % (100 * jac)))
    groups = {}
    for t in tools:
        groups.setdefault(re.split(r"[_\-.]", t["name"].lower())[0], []).append(t["name"])
    for g, names in groups.items():
        if len(names) >= 3 and g in ("search", "find", "grep", "read", "list", "query", "fetch", "get"):
            findings.append(("WARN", ", ".join(names), "%d tools share the verb '%s': overlapping tools make selection harder" % (len(names), g)))
    if len(tools) > max_tools:
        findings.append(("WARN", "all", "%d tools declared, above %d: defer the long tail (tool search) or split by task" % (len(tools), max_tools)))
    if system:
        sents = re.split(r"(?<=[.!?\n])\s+", system)
        for t in tools:
            for s in sents:
                if re.search(r"(?<![\w])`?%s`?(?![\w])" % re.escape(t["name"]), s) and RULE_WORDS.search(s):
                    findings.append(("WARN", t["name"], "rule repeated outside the interface: \"%s\"" % " ".join(s.split())[:110]))
    return findings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tools")
    ap.add_argument("--system")
    ap.add_argument("--max-tools", type=int, default=20)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        raw = json.load(open(a.tools, encoding="utf-8"))
    except (OSError, ValueError) as e:
        print("Cannot read %s: %s" % (a.tools, e))
        return 2
    tools = normalise(raw)
    if not tools:
        print("No tool definitions found in %s" % a.tools)
        return 2
    system = open(a.system, encoding="utf-8", errors="replace").read() if a.system else ""
    found = lint(tools, system, a.max_tools)
    total = sum(toks(json.dumps(t["raw"])) for t in tools)
    if a.json:
        print(json.dumps({"tools": len(tools), "tokens_estimate": total,
                          "findings": [{"level": l, "where": w, "message": m} for l, w, m in found]}, indent=2))
    else:
        print("%d tools, about %d tokens of definitions (estimate, characters / 4)" % (len(tools), total))
        for level in ("FAIL", "WARN", "INFO"):
            for l, w, m in found:
                if l == level:
                    print("%s  %s: %s" % (l, w, m))
        fails = sum(1 for f in found if f[0] == "FAIL")
        print("\n%d FAIL, %d WARN, %d INFO" % (fails, sum(1 for f in found if f[0] == "WARN"), sum(1 for f in found if f[0] == "INFO")))
    return 1 if any(f[0] == "FAIL" for f in found) else 0


if __name__ == "__main__":
    sys.exit(main())
