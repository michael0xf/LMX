"""Apply the nesting to the kernel draft (scratch tool). Dry run by default; WRITE=1 writes the changed files.

Inputs: the catalogue (fresh rows, read-only); the recount outputs (groups.tsv, calls-moved.tsv); the rename map of
rule 8 (a new last name when the caller declares the same name).
For each candidate declaration X (in its os: branch), its sibling caller Y (same parent block, same name) receives X
as its nested group, before Y's first block child that is not moved away. X is re-indented to Y's child level.
Rewrites, applied in the original positions: calls to X (relative path from the caller, as recounted), internal and
non-call references written with the full old name (absolute path, final names).
Checks: the P0 parser (bootstrap syntax.parse_source) accepts every output file; the multiset of stripped lines equals
the original multiset with the same rewrites (no line lost or duplicated).
usage: apply.py RECOUNT_DIR REPORT_TXT
"""
import hashlib
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4]) / "lmx-dev/bootstrap"))
from syntax import parse_source  # noqa: E402

ROOT = Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4]).resolve()
DB = Path(os.environ.get("LMX_NESTING_CATALOGUE") or ROOT / "build/lmx_dev/catalogue/catalogue.sqlite")
RECOUNT = Path(sys.argv[1])
REPORT = Path(sys.argv[2])
WRITE = os.environ.get("WRITE") == "1"
BS = chr(92)
FENCE = re.compile(r"^-{3,80}$")
RENAME = {"MemoryCheck" + BS + "arena": "arena_to_size_t", "Service" + BS + "letter_arena": "letter_arena_to_int",
          "Turn" + BS + "item": "item_to_int"}


def indent_of(text):
    return len(text) - len(text.lstrip(" "))


class Item:
    def __init__(self, header, indent, parent):
        self.header = header
        self.indent = indent
        self.parent = parent
        self.children = []
        self.end = header
        self.closing = None


def parse_items(lines):
    root = Item(-1, -1, None)
    stack = [root]
    items = {}
    for i, raw in enumerate(lines):
        text = raw.rstrip("\r")
        if text.strip() == "":
            continue
        ind = indent_of(text)
        if FENCE.match(text.strip()):
            while stack[-1].indent > ind:
                stack.pop()
            if stack[-1] is not root and stack[-1].indent == ind:
                top = stack.pop()
                top.closing = i
            for it in stack[1:]:
                it.end = i
            continue
        while stack[-1].indent >= ind:
            stack.pop()
        item = Item(i, ind, stack[-1])
        stack[-1].children.append(item)
        items[i] = item
        stack.append(item)
        for it in stack[1:]:
            it.end = i
    return root, items


def extent_end(item):
    return item.closing if item.closing is not None else item.end


def main():
    con = sqlite3.connect("file:" + DB.as_posix() + "?mode=ro", uri=True)
    files = {}
    for fid, path, sha in con.execute("SELECT id, path, sha256 FROM file"):
        disk = ROOT / path
        files[fid] = path if disk.exists() and hashlib.sha256(disk.read_bytes()).hexdigest() == sha else None
    nodes = {nid: (fid, line, col) for nid, fid, line, col in con.execute("SELECT id, file, line, col FROM node")}
    decls = {did: {"node": node, "name": name, "role": role, "scope": scope}
             for did, node, name, role, scope in con.execute("SELECT id, node, name, role, scope FROM decl")}
    group_decls = [d for d in decls.values() if d["role"] == "group"]
    old_group_names = {d["name"] for d in group_decls}
    decl_header = {}   # (file, header0) -> decl name (groups)
    for d in group_decls:
        fid, line, col = nodes[d["node"]]
        decl_header[(files.get(fid), line - 1)] = d["name"]

    groups = []
    for line in (RECOUNT / "groups.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        name, status, count, caller, external, internal, where = line.split("\t")
        groups.append({"name": name, "status": status, "caller": caller})
    candidate = {g["name"]: g["caller"] for g in groups if g["status"] == "candidate"}

    def last_of(name):
        return name.split(BS)[-1]

    new_last = {n: RENAME.get(n, last_of(n)) for n in candidate}
    for n in RENAME:
        assert n in candidate, n

    memo = {}

    def final(name):
        if name in memo:
            return memo[name]
        parent = name.rsplit(BS, 1)[0] if BS in name else None
        if name in candidate:
            base = final(candidate[name])
            value = base + BS + new_last[name]
        elif parent is None:
            value = name
        else:
            value = final(parent) + BS + last_of(name)
        memo[name] = value
        return value

    final_of = {n: final(n) for n in old_group_names}

    def rewrite_absolute(text):
        best = None
        for g in old_group_names:
            if (text == g or text.startswith(g + BS)) and (best is None or len(g) > len(best)):
                best = g
        if best is None or final_of[best] == best:
            return text
        return final_of[best] + text[len(best):]

    # Per-file: rewrites (line0, col0, old, new) and header renames.
    rewrites = defaultdict(list)
    problems = []
    node_parent = {nid: parent for nid, parent in con.execute("SELECT id, parent FROM node")}
    decl_by_node = {d["node"]: did for did, d in decls.items() if d["role"] in ("group", "method")}
    names_in_scope = defaultdict(set)
    for d in decls.values():
        if d["role"] in ("CODE", "DATA") and d["scope"] is not None:
            names_in_scope[d["scope"]].add(last_of(d["name"]))
    call_info = {}
    for node, name, callee, fid, line, col in con.execute(
            "SELECT r.node, r.name, r.decl, n.file, n.line, n.col FROM ref r JOIN node n ON n.id = r.node "
            "WHERE r.via = 'transition'"):
        if files.get(fid):
            call_info[(files[fid], line - 1, col - 1)] = (node, decls[callee]["name"] if callee in decls else None)

    def shadowed(node, caller_name, first):
        """True when a local or DATA of a scope below the caller (on the call's chain) declares the first segment."""
        current = node
        while current is not None:
            if current in decl_by_node:
                did = decl_by_node[current]
                if decls[did]["name"] == caller_name:
                    return False
                if first in names_in_scope.get(current, ()):
                    return True
            current = node_parent.get(current)
        return False

    calls_rows = (RECOUNT / "calls-moved.tsv").read_text(encoding="utf-8").splitlines()[1:]
    moved_positions = set()
    absolute_calls = []
    for row in calls_rows:
        f, line, col, group, caller, now, after = row.split("\t")
        moved_positions.add((f, int(line) - 1, int(col) - 1))
        if group in candidate and group in new_last and last_of(group) != new_last[group]:
            old_last = last_of(group)
            if after.startswith(old_last + BS):
                after = new_last[group] + after[len(old_last):]
        info = call_info.get((f, int(line) - 1, int(col) - 1))
        if info is not None and info[1] is not None and "\\" in after:
            first = after.split(BS)[0]
            if shadowed(info[0], caller, first):
                after = rewrite_absolute(info[1])
                absolute_calls.append((f, int(line), group, now, after))
        rewrites[(f, int(line) - 1)].append((int(col) - 1, now, after))
    internal = []
    atoms = []
    for rid, node, name, did, via in con.execute("SELECT r.id, r.node, r.name, r.decl, r.via FROM ref r"):
        fid, line, col = nodes[node]
        f = files.get(fid)
        if f is None or via not in ("transition", "atom", "value", "indirect"):
            continue
        if (f, line - 1, col - 1) in moved_positions:
            continue
        prefix_hit = any(name == g or name.startswith(g + BS) for g in candidate)
        if not prefix_hit:
            continue
        new = rewrite_absolute(name)
        if new == name:
            continue
        if via == "transition":
            internal.append((f, line - 1, col - 1, name, new))
        else:
            atoms.append((f, line - 1, col - 1, name, new, via))
    for f, l0, c0, name, new in internal:
        rewrites[(f, l0)].append((c0, name, new))
    for f, l0, c0, name, new, via in atoms:
        rewrites[(f, l0)].append((c0, name, new))

    line_cache = {}

    def open_line_cache(f, l0):
        if f not in line_cache:
            line_cache[f] = (ROOT / f).read_text(encoding="utf-8").split("\n")
        return line_cache[f][l0]

    # Header renames for the rule-8 candidates (each variant).
    for d in group_decls:
        if d["name"] in RENAME:
            fid, line, col = nodes[d["node"]]
            f = files.get(fid)
            old = last_of(d["name"])
            rewrites[(f, line - 1)].append((indent_of(open_line_cache(f, line - 1)), old, RENAME[d["name"]]))

    by_file = defaultdict(list)
    for (f, l0), rules in rewrites.items():
        by_file[f].append(l0)

    moves_by_file = defaultdict(list)
    for d in group_decls:
        if d["name"] not in candidate:
            continue
        fid, line, col = nodes[d["node"]]
        f = files.get(fid)
        lines = line_cache.setdefault(f, (ROOT / f).read_text(encoding="utf-8").split("\n"))
        root, items = parse_items(lines)
        x = items.get(line - 1)
        if x is None:
            problems.append(("no item for candidate header", d["name"], f, line))
            continue
        siblings = [c for c in x.parent.children if decl_header.get((f, c.header)) == candidate[d["name"]]]
        if len(siblings) != 1:
            problems.append(("caller variant not unique", d["name"], f, line, len(siblings)))
            continue
        moves_by_file[f].append({"name": d["name"], "x": x, "y": siblings[0], "file": f})

    report = []
    summary = Counter()
    for f in sorted(set(list(moves_by_file) + list(by_file))):
        original = (ROOT / f).read_text(encoding="utf-8").split("\n")
        root, items = parse_items(original)
        moves = moves_by_file.get(f, [])
        away = {}
        ins = defaultdict(list)
        moved_ids = set()
        for m in moves:
            x, y = m["x"], m["y"]
            away[x.header] = extent_end(x)
            moved_ids.add(x.header)
        for m in moves:
            y = m["y"]
            child = next((c for c in y.children if c.header not in moved_ids and c.children), None)
            if child is None:
                problems.append(("no block child in caller", m["name"], f))
                continue
            m["insert_at"] = child.header
            m["dest_child_indent"] = child.indent
            ins[child.header].append(m)

        def rewrite_line(i, text):
            rules = sorted(rewrites.get((f, i), []), key=lambda r: -r[0])
            for c0, old, new in rules:
                assert text[c0:c0 + len(old)] == old, (f, i + 1, c0, old, text[:100])
                text = text[:c0] + new + text[c0 + len(old):]
            return text

        def shift(text, amount):
            if amount == 0 or text.strip() == "":
                return text
            if amount > 0:
                return " " * amount + text
            assert indent_of(text) >= -amount, (f, text[:60])
            return text[-amount:]

        def emit(a, b, s, out, own=None):
            i = a
            while i <= b:
                for m in ins.get(i, []):
                    target = m["dest_child_indent"] + s
                    x = m["x"]
                    m["delta"] = target - x.indent
                    emit(x.header, extent_end(x), m["delta"], out, own=x.header)
                if i in away and i != own:
                    i = away[i] + 1
                    continue
                out.append(shift(rewrite_line(i, original[i].rstrip("\r")) + ("\r" if original[i].endswith("\r") else ""), s))
                i += 1

        out = []
        emit(0, len(original) - 1, 0, out)
        for m in moves:
            if "delta" not in m:
                problems.append(("move not placed", m["name"], f))
        text = "\n".join(out)
        # Checks
        try:
            parse_source(text, f)
        except Exception as error:  # noqa: BLE001
            problems.append(("P0 refuses output", f, str(error)[:200]))
        expected = [rewrite_line(i, original[i].rstrip("\r")).strip() for i in range(len(original)) if original[i].strip()]
        actual = [t.strip() for t in out if t.strip()]
        if Counter(expected) != Counter(actual):
            missing = list((Counter(expected) - Counter(actual)).items())[:3]
            extra = list((Counter(actual) - Counter(expected)).items())[:3]
            problems.append(("line multiset differs", f, missing, extra))
        summary["files written" if WRITE else "files planned"] += 1
        summary["moves"] += len(moves)
        if WRITE and not problems:
            (ROOT / f).write_text(text, encoding="utf-8", newline="")
        report.append(f"{f}: moves {len(moves)}, rewritten lines {len([k for k in rewrites if k[0] == f])}")

    REPORT.write_text("\n".join(report + ["problems: %d" % len(problems)] + [repr(p)[:400] for p in problems]) + "\n",
                      encoding="utf-8", newline="\n")
    print(dict(summary), "problems:", len(problems), "WRITE" if WRITE else "dry run")
    print("calls written absolute because a local or DATA shadows the first segment:", len(absolute_calls))
    for item in absolute_calls:
        print("  ABS", item)
    for p in problems[:12]:
        print("  PROBLEM", repr(p)[:300])
    print("renames:", {k: v for k, v in RENAME.items()}, "final names sample:", [final_of[n] for n in list(candidate)[:2]])


if __name__ == "__main__":
    main()
