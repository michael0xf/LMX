"""H22 group table for the parser port, version 3: the frozen set (the freeze record and P0-SCOPE section 1).

Read-only for the sources. Writes two tables into OUT_DIR, for the four frozen P0 files:
  dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2      -> root Parser; the method prefix lm_p0_ is dropped
  dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2     -> root Scan;    the method prefix lm_p0_ is dropped
  dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2  -> root Text;    the method prefix lm_p0_ is dropped
  selfbuild/src/l2src/p0_own.lm2                        -> the lm_own_ allocators: root Arena when their DATA holds an arena
                                                           (c.LmOwnArena@), otherwise root Memory; the prefix lm_own_ is dropped.
                                                           A definition that is not an lm_own_ allocator would go to Parser (none here).

  definitions.tsv: every definition with file, line, end, kind, name, and the group, step and label of its entry in
                   P0-SCOPE section 3 (lmx-dev/redesign/sonnet/parser-port/P0-SCOPE.md). The run fails unless the join is
                   exact both ways, the end lines agree, and the totals equal the totals line of P0-SCOPE.
  groups.tsv:      the H22 groups of the same definitions (rules below); members as file:line, the key to definitions.tsv.

Rule 8 reads its words from the frozen lmx_language_words.lm2 (layer s5/sonnet).

DATA of a definition: the ordered inputs (qualifier, type, name) and the declared result (qualifier, type).
Groups: identical DATA within one root (rule 3). A method is a definition whose body has CODE (rule 9).

Names (GROUP-NAMES.md):
  rule 2: no qualifier-free rule change: the input names in written order, joined by '_'.
  rule 5: no inputs: the result type name.
  rule 4a: groups of one root with the same input names: '_to_<result type>' for each group with a declared result.
  rule 4b: names still equal: the types of the inputs in which the members differ, after the input names and before '_to_'.
  rule 4q (#decisions-parser): a qualifier written on a type enters the name directly before that type: const_ref_LmP0Node.
  rule 8: a group name equal to a language word, or to a method name of its group, is resolved as rule 4 or opened.
Anything the rules do not decide is listed as open, never fitted.

usage: python -I -B groups_p0.py OUT_DIR [--ignore-const]
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
WORDS = ROOT / "dev" / "pointer_forms" / "sonnet" / "s5" / "src" / "l2src" / "lmx_language_words.lm2"
SCOPE = ROOT / "lmx-dev" / "redesign" / "sonnet" / "parser-port" / "P0-SCOPE.md"
FILES = [
    ("parser", "dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2"),
    ("scan", "dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2"),
    ("text", "dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2"),
    ("own", "selfbuild/src/l2src/p0_own.lm2"),
]
FILE_ORDER = {key: i for i, (key, _) in enumerate(FILES)}
FILE_NAME = {"parser": "p0_parser", "scan": "p0_scan", "text": "p0_text", "own": "p0_own"}
ROOT_ORDER = ["Parser", "Scan", "Text", "Arena", "Memory"]
HEAD = re.compile(r"^(fn|sub): ([A-Za-z_][A-Za-z0-9_]*) \(")
IGNORE_CONST = "--ignore-const" in sys.argv
CODE = re.compile(r":=|\b(if|else|while|return|case|switch|break|continue)\b:|[A-Za-z_][A-Za-z0-9_.]*\(")
SCOPE_BULLET = re.compile(r"^\*\*(Переносится|Переписывается|Удаляется)\*\*(?:, шаг (\d+))? \((\d+)\): (.*)$")
SCOPE_ITEM = re.compile(r"^(\w+)\s+(?:(text|scan|own):)?(\d+)[–-](\d+)$")
SCOPE_LABEL = {"Переносится": "carried", "Переписывается": "rewritten", "Удаляется": "deleted"}
SCOPE_FILE = {None: "parser", "text": "text", "scan": "scan", "own": "own"}
SCOPE_TOTALS = re.compile(r"\*\*переносится (\d+)\*\*, \*\*переписывается (\d+)\*\*, \*\*удаляется (\d+)\*\*")
DEFINITION_COLUMNS = ["file", "line", "end", "kind", "name", "group", "step", "label", "scope_line"]
GROUP_COLUMNS = ["group_id", "root", "group_name", "inputs", "result", "methods", "rule_name", "resolved_by",
                 "open", "method_names", "members"]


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
    """Type name as rule 4 writes it: pointer T@ -> ref_T, bare @ -> ref, door prefix c. dropped."""
    if t == "@":
        return "ref"
    if t.endswith("@"):
        return "ref_" + tname(t[:-1])
    if t.startswith("c."):
        t = t[2:]
    return t


def typename(qual, t):
    """Qualifier written on a type enters the name directly before it (rule 4q)."""
    return (qual + "_" if qual else "") + tname(t)


def language_words():
    lines = WORDS.read_text(encoding="utf-8").replace("\r", "").split("\n")
    words = set()
    for line in lines[9:20]:
        m = re.search(r'return: "([^"]*)"', line)
        if m:
            words.update(m.group(1).split())
    return words


def parse_definitions(path):
    lines = path.read_text(encoding="utf-8").replace("\r", "").split("\n")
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
        end_marker = re.compile(r"^end: " + re.escape(name) + r"\s*$")
        explicit = next((j + 1 for j in range(i + 1, stop) if end_marker.match(lines[j])), None)
        # closing by indentation: the last body line before the next column-zero line that is not a comment
        below = next((j for j in range(i + 1, len(lines))
                      if lines[j] and not lines[j][0].isspace() and not lines[j].startswith("#")), None)
        upper = (below if below is not None else len(lines)) - 1
        indented = next((j + 1 for j in range(upper, i - 1, -1)
                         if lines[j].strip() and not (not lines[j][0].isspace() and lines[j].startswith("#"))), None)
        defs.append({"line": i + 1, "kind": kind, "name": name, "params": params, "result": result,
                     "has_code": any(CODE.search(b) for b in body),
                     "end_marker": explicit, "end_indent": indented})
    return defs


def root_of(key, d):
    if key == "parser":
        return "Parser"
    if key == "scan":
        return "Scan"
    if key == "text":
        return "Text"
    if key == "own":
        if d["name"].startswith("lm_own_"):
            return "Arena" if any(p["type"] == "c.LmOwnArena@" for p in d["params"]) else "Memory"
        return "Parser"
    raise ValueError(key)


def method_of(key, d):
    prefix = "lm_own_" if key == "own" else "lm_p0_"
    name = d["name"]
    return name[len(prefix):] if name.startswith(prefix) else name


def dkey(d):
    inputs = tuple(((None if IGNORE_CONST else p["qual"]), p["type"], p["name"]) for p in d["params"])
    if d["result"] is None:
        res = None
    else:
        res = ((None if IGNORE_CONST else d["result"]["qual"]), d["result"]["type"])
    return (inputs, res)


def build():
    defs = []
    for key, rel in FILES:
        for d in parse_definitions(ROOT / rel):
            d["file"] = key
            d["root"] = root_of(key, d)
            d["method"] = method_of(key, d)
            d["file_path"] = rel
            defs.append(d)
    words = language_words()

    groups = {}
    for d in defs:
        gk = (d["root"], dkey(d))
        g = groups.setdefault(gk, {"root": d["root"], "key": dkey(d), "members": []})
        g["members"].append(d)
    glist = list(groups.values())
    for g in glist:
        inputs, res = g["key"]
        g["inputs"] = inputs
        g["res"] = res
        g["resolved_by"] = []
        g["open"] = []
        if inputs:
            g["base"] = "_".join(n for (_, _, n) in inputs)
            g["rule_base"] = "2"
        else:
            g["base"] = typename(*res)
            g["rule_base"] = "5"
        g["name"] = g["base"]

    for root in ROOT_ORDER:
        rgroups = [g for g in glist if g["root"] == root]
        by_base = defaultdict(list)
        for g in rgroups:
            by_base[g["base"]].append(g)
        # rule 4a: groups of one root with the same input names; each group with a declared result gets _to_
        for members in by_base.values():
            if len(members) < 2:
                continue
            for g in members:
                if g["res"] is not None:
                    g["name"] = g["base"] + "_to_" + typename(*g["res"])
                    g["resolved_by"].append("4a")
        # rule 4b: names still equal: the types of the inputs in which the members differ, before _to_
        clusters = defaultdict(list)
        for g in rgroups:
            clusters[g["name"]].append(g)
        for name, members in clusters.items():
            if len(members) < 2:
                continue
            lengths = {len(m["inputs"]) for m in members}
            if len(lengths) != 1:
                for m in members:
                    m["open"].append("rule 4b: members with different input counts share a name")
                continue
            positions = [i for i in range(lengths.pop())
                         if len({(m["inputs"][i][0], m["inputs"][i][1]) for m in members}) > 1]
            if not positions:
                for m in members:
                    m["open"].append("rule 4b: no input differs although the names coincide")
                continue
            for m in members:
                tags = "".join("_" + typename(m["inputs"][i][0], m["inputs"][i][1]) for i in positions)
                m["name"] = m["base"] + tags + ("_to_" + typename(*m["res"]) if m["res"] is not None else "")
                m["resolved_by"].append("4b")
        # rule 8: a language word, or a method name of the group, is resolved as rule 4: the suffix _to_<result>,
        # then the input types. A group without a result has no suffix; the rule then names the input types
        # (read as all of them, since the clash is with the method, not with a sibling group: flagged as open reading).
        for g in rgroups:
            methods = {m["method"] for m in g["members"]}
            if g["name"] in words or g["name"] in methods:
                g["resolved_by"].append("8")
                if g["res"] is not None and "_to_" not in g["name"]:
                    g["name"] = g["name"] + "_to_" + typename(*g["res"])
                if g["name"] in words or g["name"] in methods:
                    all_types = "".join("_" + typename(q, t) for (q, t, _) in g["inputs"])
                    # confirmed by the lead (90fb3be1c): no sibling group to compare, so all input types are added
                    g["name"] = g["base"] + all_types + ("_to_" + typename(*g["res"]) if g["res"] is not None else "")
                if g["name"] in words or g["name"] in methods:
                    g["open"].append("rule 8: the name still equals a word or a method name")
            names_in_group = [m["method"] for m in g["members"]]
            if len(set(names_in_group)) != len(names_in_group):
                g["open"].append("method names collide after the prefix is dropped")
        # uniqueness within the root
        seen = defaultdict(list)
        for g in rgroups:
            seen[g["name"]].append(g)
        for name, members in seen.items():
            if len(members) > 1:
                for g in members:
                    g["open"].append("the name is shared with another group of the root: " + name)

    order = {r: i for i, r in enumerate(ROOT_ORDER)}
    glist.sort(key=lambda g: (order[g["root"]], g["name"], str(g["key"])))
    for idx, g in enumerate(glist, start=1):
        g["id"] = "G%03d" % idx
    return defs, glist, words


def scope_entries():
    """P0-SCOPE section 3: group, label, step and end of each definition, keyed by (file, start line); and its totals."""
    lines = SCOPE.read_text(encoding="utf-8").replace("\r", "").split("\n")
    entries, totals, group, in_section = {}, None, None, False
    for number, raw in enumerate(lines, 1):
        line = raw.strip()
        found = SCOPE_TOTALS.search(line)
        if found:
            totals = tuple(int(x) for x in found.groups())
        if line.startswith("## 3."):
            in_section = True
            continue
        if line.startswith("## 4."):
            in_section = False
        if not in_section:
            continue
        if line.startswith("### 3."):
            group = line[4:].strip()
            continue
        bullet = SCOPE_BULLET.match(line)
        if not bullet:
            continue
        text = bullet.group(4).strip()
        if text.endswith("."):
            text = text[:-1]
        listed = 0
        for item in (part.replace("`", "").strip() for part in text.split(" · ")):
            m = SCOPE_ITEM.match(item)
            assert m, "P0-SCOPE line %d: cannot read %r" % (number, item)
            key = (SCOPE_FILE[m.group(2)], int(m.group(3)))
            assert key not in entries, "P0-SCOPE line %d: %s:%d listed twice" % (number, key[0], key[1])
            entries[key] = {"name": m.group(1), "end": int(m.group(4)), "group": group,
                            "label": SCOPE_LABEL[bullet.group(1)], "step": bullet.group(2),
                            "scope_line": number}
            listed += 1
        assert listed == int(bullet.group(3)), "P0-SCOPE line %d declares %s and lists %d" % (
            number, bullet.group(3), listed)
    assert totals is not None, "P0-SCOPE has no totals line"
    return entries, totals


def definition_rows(defs, entries, totals):
    """The definitions.tsv rows. The join must be exact both ways; the end lines and the totals must agree."""
    rows, counts = [], Counter()
    for d in defs:
        entry = entries.pop((d["file"], d["line"]), None)
        assert entry is not None, "no P0-SCOPE entry for %s:%d %s" % (d["file"], d["line"], d["name"])
        if entry["label"] == "deleted":
            assert entry["step"] is None, "P0-SCOPE gives a step to the deleted %s" % d["name"]
            step = "-"
        else:
            assert entry["step"] is not None, "P0-SCOPE gives no step to %s" % d["name"]
            step = entry["step"]
        end = d["end_marker"] if d["end_marker"] is not None else d["end_indent"]
        assert end == entry["end"], "end differs for %s:%d: source %s, P0-SCOPE %d" % (
            d["file"], d["line"], end, entry["end"])
        counts[entry["label"]] += 1
        rows.append((FILE_ORDER[d["file"]], d["line"], [
            FILE_NAME[d["file"]], str(d["line"]), str(entry["end"]), d["kind"], d["name"], entry["group"], step,
            entry["label"], str(entry["scope_line"])]))
    assert not entries, "P0-SCOPE entries without a definition: %s" % sorted(entries)
    assert (counts["carried"], counts["rewritten"], counts["deleted"]) == totals, (
        "totals differ from P0-SCOPE: counted %s, P0-SCOPE says %s" % (dict(counts), totals))
    rows.sort(key=lambda r: (r[0], r[1]))
    return [r[2] for r in rows]


def main(out_dir):
    defs, glist, words = build()
    entries, totals = scope_entries()
    rows = definition_rows(defs, entries, totals)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    gid = {}
    for g in glist:
        for d in g["members"]:
            gid[(d["file"], d["line"])] = g
    with (out / "groups.tsv").open("w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(GROUP_COLUMNS) + "\n")
        for g in glist:
            inputs = ", ".join(((q + ": ") if q else "") + t + " " + n for (q, t, n) in g["inputs"]) or "-"
            res = "-" if g["res"] is None else (("const: " if g["res"][0] else "") + g["res"][1])
            methods = [m["method"] for m in g["members"]]
            members = "; ".join("%s:%d" % (FILE_NAME[d["file"]], d["line"]) for d in g["members"])
            f.write("\t".join([
                g["id"], g["root"], g["name"], inputs, res, str(len(methods)), g["rule_base"],
                ",".join(sorted(set(g["resolved_by"]))) or "-", "; ".join(g["open"]) or "-",
                ", ".join(methods), members]) + "\n")
    with (out / "definitions.tsv").open("w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(DEFINITION_COLUMNS) + "\n")
        for row in rows:
            f.write("\t".join(row) + "\n")
    print("P0-SCOPE totals (carried, rewritten, deleted):", totals, "| definitions.tsv rows:", len(rows))
    print("ignore-const:", IGNORE_CONST)
    print("definitions:", len(defs), "fn:", sum(d["kind"] == "fn" for d in defs),
          "sub:", sum(d["kind"] == "sub" for d in defs), "without CODE:", sum(not d["has_code"] for d in defs))
    for root in ROOT_ORDER:
        rg = [g for g in glist if g["root"] == root]
        if not rg:
            continue
        rd = [d for d in defs if root_of(d["file"], d) == root]
        print("root %-7s definitions %3d groups %3d merged %3d by2 %3d by5 %3d 4a %3d 4b %3d 4q %3d 8 %d open groups %d" % (
            root, len(rd), len(rg), sum(len(g["members"]) > 1 for g in rg),
            sum(g["rule_base"] == "2" for g in rg), sum(g["rule_base"] == "5" for g in rg),
            sum("4a" in g["resolved_by"] for g in rg), sum("4b" in g["resolved_by"] for g in rg),
            sum("const_" in g["name"] for g in rg), sum("8" in g["resolved_by"] for g in rg),
            sum(bool(g["open"]) for g in rg)))
    print("groups:", len(glist), "definitions:", len(defs), "open definitions:",
          sum(1 for d in defs if gid[(d["file"], d["line"])]["open"]))
    for g in glist:
        if g["open"]:
            print("OPEN", g["id"], g["root"], g["name"], [m["method"] for m in g["members"]], "|", g["open"][0][:90])


if __name__ == "__main__":
    main(sys.argv[1])
