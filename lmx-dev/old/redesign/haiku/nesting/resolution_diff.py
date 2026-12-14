"""Resolution diff of the nesting (scratch tool): the same worker exports before and after the moves.

Each reference is keyed by its enclosing declaration (innermost group or method), its kind (via), and its target
declaration, with names mapped by the nesting (old full name -> new full name). The keys of the old export, mapped,
must equal the keys of the new export as multisets; the declarations (name, role, type) must agree the same way.
usage: resolution_diff.py EXPORT_BEFORE_JSON EXPORT_AFTER_JSON RECOUNT_DIR
"""
import json
import sys
from collections import Counter
from pathlib import Path

BS = chr(92)
RENAME = {"MemoryCheck" + BS + "arena": "arena_to_size_t", "Service" + BS + "letter_arena": "letter_arena_to_int",
          "Turn" + BS + "item": "item_to_int"}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))["export"]


def index(export):
    node_parent, decl_node = {}, {}
    decls = {}
    for f in export["files"]:
        for n in f["nodes"]:
            node_parent[n["id"]] = n["parent"]
        for d in f["decls"]:
            decls[d["id"]] = d
            if d["role"] in ("group", "method"):
                decl_node[d["node"]] = d["id"]
    refs = []
    for f in export["files"]:
        for r in f["refs"]:
            refs.append(r)
    return node_parent, decl_node, decls, refs


def enclosing(node, node_parent, decl_node):
    current = node
    while current is not None:
        if current in decl_node:
            return decl_node[current]
        current = node_parent.get(current)
    return None


def main():
    before = load(sys.argv[1])
    after = load(sys.argv[2])
    recount = Path(sys.argv[3])
    candidate = {}
    for line in (recount / "groups.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        name, status, count, caller, external, internal, where = line.split("\t")
        if status == "candidate":
            candidate[name] = caller

    def last(name):
        return name.split(BS)[-1]

    old_groups = {d["name"] for f in before["files"] for d in f["decls"] if d["role"] == "group"}
    memo = {}

    def final(name):
        if name in memo:
            return memo[name]
        if name in candidate:
            value = final(candidate[name]) + BS + RENAME.get(name, last(name))
        elif BS not in name:
            value = name
        else:
            value = final(name.rsplit(BS, 1)[0]) + BS + last(name)
        memo[name] = value
        return value

    def mapped(name):
        if name is None:
            return None
        best = None
        for g in old_groups:
            if (name == g or name.startswith(g + BS)) and (best is None or len(g) > len(best)):
                best = g
        if best is None:
            return name
        return final(best) + name[len(best):]

    bnp, bdn, bdecls, brefs = index(before)
    anp, adn, adecls, arefs = index(after)
    before_keys = Counter()
    for r in brefs:
        enc = enclosing(r["node"], bnp, bdn)
        enc_name = mapped(bdecls[enc]["name"]) if enc is not None else None
        target = bdecls.get(r["decl"]) if r["decl"] is not None else None
        before_keys[(enc_name, r["via"], mapped(target["name"]) if target else None)] += 1
    after_keys = Counter()
    for r in arefs:
        enc = enclosing(r["node"], anp, adn)
        enc_name = adecls[enc]["name"] if enc is not None else None
        target = adecls.get(r["decl"]) if r["decl"] is not None else None
        after_keys[(enc_name, r["via"], target["name"] if target else None)] += 1
    only_before = before_keys - after_keys
    only_after = after_keys - before_keys
    print("references before:", sum(before_keys.values()), "after:", sum(after_keys.values()))
    print("keys only before:", sum(only_before.values()), "keys only after:", sum(only_after.values()))
    for key, count in list(only_before.items())[:15]:
        print("  BEFORE-ONLY", count, key)
    for key, count in list(only_after.items())[:15]:
        print("  AFTER-ONLY", count, key)

    def decl_keys(decls, is_before):
        out = Counter()
        for d in decls.values():
            name = mapped(d["name"]) if is_before else d["name"]
            out[(name, d["role"], d["type"])] += 1
        return out

    dec_before = decl_keys(bdecls, True)
    dec_after = decl_keys(adecls, False)
    print("declarations before:", sum(dec_before.values()), "after:", sum(dec_after.values()),
          "only before:", sum((dec_before - dec_after).values()), "only after:", sum((dec_after - dec_before).values()))
    for key, count in list((dec_before - dec_after).items())[:10]:
        print("  DECL-BEFORE-ONLY", count, key)
    for key, count in list((dec_after - dec_before).items())[:10]:
        print("  DECL-AFTER-ONLY", count, key)


if __name__ == "__main__":
    main()
