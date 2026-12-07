"""H22: group table for the 311 definitions of selfbuild/src/l2src/p0_parser.lm2.

Read-only. Writes definitions.tsv (one row per definition) and groups.tsv (one row per group) to the output folder.

Method
- Each definition is a method (rule 9). Its DATA is the ordered inputs (qualifier, type, name) and the declared result.
- Definitions with identical DATA share one group (rule 3).
- Group name, GROUP-NAMES.md:
  rule 2: the input names in written order, joined with '_';
  rule 5: no inputs but a declared result: the result type name (door prefix dropped, pointer @T -> ref_T, bare @ -> ref);
  rule 4: groups of one parent with the same name: '_to_<result type>' for each group with a declared result;
          if the names still coincide, the types of the inputs in which the groups differ, after the input names;
  rule 8: a name equal to a language word is resolved as rule 4; a name equal to a DATA name of the parent is
          checked against the module-level declarations (none in this file).
- Whatever the rules do not decide is reported as open, never fitted.

Options
- --ignore-const: the qualifier `const:` is not part of the DATA (a variant for the open question; the default keeps it).

usage: python -I -B groups_p0.py OUT_DIR [--ignore-const]
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "selfbuild" / "src" / "l2src" / "p0_parser.lm2"
WORDS = ROOT / "selfbuild" / "src" / "l2src" / "lmx_language_words.lm2"
HEAD = re.compile(r"^(fn|sub): ([A-Za-z_][A-Za-z0-9_]*) \(")
PARENT = "P0Parser"
IGNORE_CONST = "--ignore-const" in sys.argv
CODE = re.compile(r":=|\b(if|else|while|return|case|switch|break|continue)\b:|[A-Za-z_][A-Za-z0-9_.]*\(")


def match_paren(s, start):
    depth = 0
    for i in range(start, len(s)):
        if s[i] == "(":
            depth += 1
        elif s[i] == ")":
            depth -= 1
            if depth == 0:
                return i
    raise ValueError("unbalanced parentheses: " + s)


def split_top(s, sep=";"):
    parts, depth, cur = [], 0, []
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == sep and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        parts.append("".join(cur))
    return [p.strip() for p in parts if p.strip()]


def parse_type(text):
    qual = None
    if text.startswith("const: "):
        qual = "const"
        text = text[len("const: "):].strip()
    return qual, text


def parse_param(p):
    qual, rest = parse_type(p)
    if rest.startswith("(") and rest.endswith(")") and match_paren(rest, 0) == len(rest) - 1:
        rest = rest[1:-1].strip()
    m = re.match(r"^(.+?): ([A-Za-z_][A-Za-z0-9_]*)$", rest)
    if not m:
        raise ValueError("parameter not understood: " + p)
    return {"qual": qual, "type": m.group(1), "name": m.group(2)}


def tname(t):
    """Type name as rule 4 writes it: pointer @T -> ref_T, bare @ -> ref, door prefix c. dropped."""
    if t == "@":
        return "ref"
    if t.endswith("@"):
        return "ref_" + tname(t[:-1])
    if t.startswith("c."):
        t = t[2:]
    return t


def language_words():
    lines = WORDS.read_text(encoding="utf-8").replace("\r", "").split("\n")
    words = set()
    for line in lines[9:20]:
        m = re.search(r'return: "([^"]*)"', line)
        if m:
            words.update(m.group(1).split())
    return words


def parse_definitions():
    lines = SRC.read_text(encoding="utf-8").replace("\r", "").split("\n")
    starts = [i for i, line in enumerate(lines) if HEAD.match(line)]
    defs = []
    for n, i in enumerate(starts):
        line = lines[i]
        m = HEAD.match(line)
        kind, name = m.group(1), m.group(2)
        start = m.end() - 1
        end = match_paren(line, start)
        params = [parse_param(p) for p in split_top(line[start + 1:end])]
        rest = line[end + 1:].strip()
        result = None
        if rest:
            rqual, rtype = parse_type(rest)
            result = {"qual": rqual, "type": rtype}
        if kind == "sub" and result is not None:
            raise ValueError("sub with result: " + line)
        if kind == "fn" and result is None:
            raise ValueError("fn without result: " + line)
        stop = starts[n + 1] if n + 1 < len(starts) else len(lines)
        body = [b for b in lines[i + 1:stop] if b.strip() and not b.startswith("#")]
        body = [b for b in body if not re.match(r"^-{3,80}\s*$", b.strip())]
        has_code = any(CODE.search(b) for b in body)
        defs.append({"line": i + 1, "kind": kind, "name": name, "params": params, "result": result,
                     "has_code": has_code, "body_lines": len(body)})
    return defs


def dkey(d):
    inputs = tuple(((None if IGNORE_CONST else p["qual"]), p["type"], p["name"]) for p in d["params"])
    if d["result"] is None:
        res = None
    else:
        res = ((None if IGNORE_CONST else d["result"]["qual"]), d["result"]["type"])
    return (inputs, res)


def build():
    defs = parse_definitions()
    words = language_words()
    groups = {}
    for d in defs:
        g = groups.setdefault(dkey(d), {"key": dkey(d), "members": []})
        g["members"].append(d)
    glist = list(groups.values())
    for idx, g in enumerate(glist, start=1):
        g["id"] = "G%03d" % idx
        inputs, res = g["key"]
        g["inputs"] = inputs
        g["res"] = res
        if inputs:
            g["base"] = "_".join(n for (_, _, n) in inputs)
            g["rule_base"] = "2"
        else:
            g["base"] = tname(res[1])
            g["rule_base"] = "5"
        g["resolved_by"] = []
        g["open"] = []
        g["name"] = g["base"]

    by_base = defaultdict(list)
    for g in glist:
        by_base[g["base"]].append(g)

    def rebuild(g, add_types):
        name = g["base"]
        if add_types:
            name = name + "".join("_" + tname(t) for t in add_types)
        if g["res"] is not None:
            name = name + "_to_" + tname(g["res"][1])
        return name

    # rule 4: groups of one parent with the same name
    for members in by_base.values():
        if len(members) < 2:
            continue
        names = {id(g): rebuild(g, []) for g in members}
        for g in members:
            if g["res"] is not None:
                g["resolved_by"].append("4a")
        if len(set(names.values())) == len(members):
            for g in members:
                g["name"] = names[id(g)]
            continue
        positions = defaultdict(set)
        for g in members:
            for i, (_, t, _) in enumerate(g["inputs"]):
                positions[i].add(t)
        differing = sorted(i for i, ts in positions.items() if len(ts) > 1)
        for g in members:
            add = [g["inputs"][i][1] for i in differing]
            g["name"] = rebuild(g, add)
            g["type_tags"] = add
            if add:
                g["resolved_by"].append("4b")
        counts = defaultdict(int)
        for g in members:
            counts[g["name"]] += 1
        for g in members:
            if counts[g["name"]] > 1:
                g["open"].append("same name as another group of the parent after rule 4 (the groups differ only by a qualifier)")

    # rule 8: language words
    for g in glist:
        if g["name"] in words:
            g["resolved_by"].append("8")
            if g["res"] is not None:
                g["name"] = g["name"] + "_to_" + tname(g["res"][1])
            if g["name"] in words:
                g["open"].append("name is a language word after rule 8")

    seen = defaultdict(list)
    for g in glist:
        seen[g["name"]].append(g)
    for name, members in seen.items():
        if len(members) > 1:
            for g in members:
                if not any("same name as another group" in o for o in g["open"]):
                    g["open"].append("final name shared with another group: " + name)
    return defs, glist, words


def main(out_dir):
    defs, glist, words = build()
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    gid = {}
    for g in glist:
        for d in g["members"]:
            gid[d["line"]] = g
    with (out / "groups.tsv").open("w", encoding="utf-8", newline="\n") as f:
        f.write("group_id\tgroup_name\tinputs\tresult\tmethods\trule_name\tresolved_by\topen\tmethod_names\n")
        for g in sorted(glist, key=lambda x: x["name"]):
            inputs = ", ".join(
                ((q + ": ") if q else "") + t + " " + n for (q, t, n) in g["inputs"]) or "-"
            res = "-" if g["res"] is None else (("const: " if g["res"][0] else "") + g["res"][1])
            methods = [d["name"] for d in g["members"]]
            f.write("\t".join([
                g["id"], g["name"], inputs, res, str(len(methods)), g["rule_base"],
                ",".join(sorted(set(g["resolved_by"]))) or "-", "; ".join(g["open"]) or "-",
                ", ".join(methods)]) + "\n")
    with (out / "definitions.tsv").open("w", encoding="utf-8", newline="\n") as f:
        f.write("line\tkind\told_name\tinputs\tresult\tgroup_id\tgroup_name\tnew_path\trule\topen\n")
        for d in defs:
            g = gid[d["line"]]
            inputs = ", ".join(
                ((p["qual"] + ": ") if p["qual"] else "") + p["type"] + " " + p["name"]
                for p in d["params"]) or "-"
            res = "-" if d["result"] is None else (
                ("const: " if d["result"]["qual"] else "") + d["result"]["type"])
            rule = ["9", g["rule_base"]] + g["resolved_by"]
            if len(g["members"]) > 1:
                rule.append("3")
            rule_text = ",".join(dict.fromkeys(rule))
            path = PARENT + "\\" + g["name"] + "\\" + d["name"]
            f.write("\t".join([
                str(d["line"]), d["kind"], d["name"], inputs, res, g["id"], g["name"], path,
                rule_text, "; ".join(g["open"]) or "-"]) + "\n")
    open_groups = [g for g in glist if g["open"]]
    no_code = [d for d in defs if not d["has_code"]]
    print("ignore-const:", IGNORE_CONST)
    print("definitions:", len(defs), "fn:", sum(d["kind"] == "fn" for d in defs),
          "sub:", sum(d["kind"] == "sub" for d in defs))
    print("groups:", len(glist), "merged (>1 method):", sum(len(g["members"]) > 1 for g in glist))
    print("groups by rule 2:", sum(g["rule_base"] == "2" for g in glist),
          "by rule 5:", sum(g["rule_base"] == "5" for g in glist))
    print("groups renamed by rule 4:", sum(any(x.startswith("4") for x in g["resolved_by"]) for g in glist),
          "of them with a type step (input types added):", sum(bool(g.get("type_tags")) for g in glist),
          "by rule 8:", sum("8" in g["resolved_by"] for g in glist))
    print("rule 9 check: definitions without CODE in the body:", len(no_code), [d["name"] for d in no_code][:5])
    print("input names that are language words:",
          sorted({n for g in glist for (_, _, n) in g["inputs"] if n in words}))
    print("open groups:", len(open_groups), "open definitions:",
          sum(len(gid[d["line"]]["open"]) > 0 for d in defs))
    for g in open_groups:
        print("OPEN", g["id"], g["name"], [d["name"] for d in g["members"]], "|", g["open"][0][:70])


if __name__ == "__main__":
    main(sys.argv[1])
