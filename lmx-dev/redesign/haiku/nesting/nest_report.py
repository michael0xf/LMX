"""H19 nesting recount, by group name (scratch tool). Reads the catalogue read-only; fresh files only.

The rule and the statuses are those of nest_recount.py. Here the unit is the group NAME: a name declared in several
os: branches is one unit; its variants must agree, else the unit is 'variant conflict'. Calls are de-duplicated by
source position and written name. For each candidate the report also lists the references that must be rewritten
(internal calls and non-call references written with the full group path) and the files touched.

usage: nest_report.py OUT_DIR
"""
import hashlib
import sqlite3
import sys
from collections import Counter, defaultdict
import os
from pathlib import Path

ROOT = Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4]).resolve()
DB = ROOT / "build/lmx_dev/catalogue/catalogue.sqlite"
OUT = Path(sys.argv[1])
BS = chr(92)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect("file:" + DB.as_posix() + "?mode=ro", uri=True)
    fresh = {}
    for fid, path, sha in con.execute("SELECT id, path, sha256 FROM file"):
        disk = ROOT / path
        fresh[fid] = path if disk.exists() and hashlib.sha256(disk.read_bytes()).hexdigest() == sha else None
    decls = {}
    for did, node, name, typ, scope, role in con.execute("SELECT id, node, name, type, scope, role FROM decl"):
        decls[did] = {"id": did, "node": node, "name": name, "type": typ, "scope": scope, "role": role}
    node_file, node_parent, node_line, node_col = {}, {}, {}, {}
    for nid, fid, parent, line, col in con.execute("SELECT id, file, parent, line, col FROM node"):
        node_file[nid], node_parent[nid], node_line[nid], node_col[nid] = fid, parent, line, col
    decl_by_node = {d["node"]: d["id"] for d in decls.values() if d["role"] in ("group", "method")}

    def file_of_node(nid):
        return fresh.get(node_file.get(nid))

    def parent_of(did):
        scope = decls[did]["scope"]
        return decl_by_node.get(scope) if scope is not None else None

    def ancestors(did):
        out, current = [], parent_of(did)
        while current is not None:
            out.append(current)
            current = parent_of(current)
        return out

    def chain(nid):
        out = []
        while nid is not None:
            if nid in decl_by_node:
                out.append(decl_by_node[nid])
            nid = node_parent.get(nid)
        return out

    formed, transitions, refs_other = set(), [], []
    for rid, node, name, decl, via in con.execute("SELECT r.id, r.node, r.name, r.decl, r.via FROM ref r"):
        if file_of_node(node) is None:
            continue
        if via == "formed":
            formed.add(decl)
        elif via == "transition":
            transitions.append((node, name, decl))
        elif via in ("atom", "value"):
            refs_other.append((node, name, decl, via))

    methods_under = defaultdict(set)
    for d in decls.values():
        if d["role"] == "method":
            for g in ancestors(d["id"]):
                if decls[g]["role"] == "group":
                    methods_under[g].add(d["id"])
    calls_of = defaultdict(list)
    seen_calls = set()
    for node, name, callee in transitions:
        if decls.get(callee, {}).get("role") != "method":
            continue
        key = (node, name, callee)
        if key in seen_calls:
            continue
        seen_calls.add(key)
        caller = chain(node)
        for g in ancestors(callee):
            if decls[g]["role"] == "group":
                calls_of[g].append({"node": node, "name": name, "callee": callee, "caller": caller,
                                    "file": file_of_node(node), "line": node_line[node], "col": node_col[node]})

    status_of = {}
    detail_of = {}
    moved_of = {}
    internal_abs = defaultdict(int)
    internal_files = defaultdict(set)
    groups = [d for d in decls.values() if d["role"] == "group"]
    for g in groups:
        gid = g["id"]
        p = parent_of(gid)
        calls = calls_of.get(gid, [])
        external = [c for c in calls if gid not in c["caller"]]
        internal = [c for c in calls if gid in c["caller"]]
        sibling_calls = defaultdict(list)
        other = []
        for c in external:
            s = next((el for el in c["caller"] if parent_of(el) == p and el != gid), None)
            if s is None or decls[s]["role"] != "group":
                other.append(c)
            else:
                sibling_calls[s].append(c)
        formed_below = sorted(m for m in methods_under.get(gid, ()) if m in formed)
        last = g["name"].split(BS)[-1]
        for c in internal:
            if c["name"].startswith(g["name"] + BS):
                internal_abs[gid] += 1
                internal_files[gid].add(c["file"])
        if not external:
            status, detail = "nowhere", f"internal {len(internal)}"
        elif formed_below:
            status, detail = "stay: formed", "formed below: " + ", ".join(decls[m]["name"] for m in formed_below[:3])
        elif other:
            status, detail = "stay: caller outside sibling groups", f"{len(other)} external calls from the parent level or another scope"
        elif len(sibling_calls) >= 2:
            status, detail = "stay: several sibling callers", "; ".join(f"{decls[s]['name']} ({len(v)})" for s, v in sibling_calls.items())
        else:
            (s, here), = sibling_calls.items()
            if p is None:
                status = "module (decision)"
            elif any(parent_of(x) == s and decls[x]["name"].split(BS)[-1] == last
                     for x in decls if decls[x]["role"] in ("group", "method") and x != gid):
                status = "stay: name collision"
            else:
                status = "candidate"
            detail = f"caller {decls[s]['name']} ({len(here)} calls)"
            moved_of[gid] = (decls[s]["name"], here, last)
        status_of[gid] = status
        detail_of[gid] = detail

    by_name = defaultdict(list)
    for g in groups:
        by_name[g["name"]].append(g["id"])
    unit_rows = []
    unit_status = Counter()
    moved_rows = {}
    for name, ids in sorted(by_name.items()):
        statuses = {status_of[i] for i in ids}
        status = statuses.pop() if len(statuses) == 1 else "variant conflict: " + " / ".join(sorted({status_of[i] for i in ids}))
        unit_status[status] += 1
        callers = sorted({moved_of[i][0] for i in ids if i in moved_of})
        external = sum(len([c for c in calls_of.get(i, []) if i not in c["caller"]]) for i in ids)
        internal_n = sum(internal_abs.get(i, 0) for i in ids)
        files = set()
        for i in ids:
            if i in moved_of:
                for c in moved_of[i][1]:
                    files.add(c["file"])
            if file_of_node(decls[i]["node"]):
                files.add(file_of_node(decls[i]["node"]))
            files |= internal_files.get(i, set())
        if status == "candidate":
            for i in ids:
                if i in moved_of:
                    sib, here, last = moved_of[i]
                    for c in here:
                        callee = decls[c["callee"]]["name"]
                        rest = callee[len(name) + 1:] if callee.startswith(name + BS) else callee
                        key = (c["file"], c["line"], c["col"], c["name"])
                        moved_rows[key] = (c["file"], c["line"], c["col"], name, sib, c["name"], last + BS + rest)
        unit_rows.append((name, status, len(ids), ", ".join(callers) or "-", external, internal_n,
                          ", ".join(sorted(files)) if status == "candidate" else ""))

    print("group names:", len(by_name), "declarations:", len(groups))
    for status, count in unit_status.most_common():
        print(f"  {count:4} {status}")
    with (OUT / "groups.tsv").open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("group\tstatus\tdeclarations\tcaller\texternal_calls\tinternal_absolute\tfiles_touched\n")
        for row in unit_rows:
            handle.write("\t".join(str(x) for x in row) + "\n")
    with (OUT / "calls-moved.tsv").open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("file\tline\tcol\tgroup\tcaller\twritten_now\twritten_after\n")
        for row in sorted(moved_rows.values()):
            handle.write("\t".join(str(x) for x in row) + "\n")
    print("calls to rewrite (deduplicated):", len(moved_rows))
    cand = [r for r in unit_rows if r[1] == "candidate"]
    print("candidate names:", len(cand), "moved calls:", sum(r[4] for r in cand))
    chained = sum(1 for r in cand if r[3] in {c[0] for c in cand})
    print("candidates whose caller is also a candidate:", chained)


if __name__ == "__main__":
    main()
