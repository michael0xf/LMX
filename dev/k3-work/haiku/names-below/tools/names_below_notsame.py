# names_below_notsame.py (haiku, 29 December 2026; no run, no WSL): for each row of the names-below reports with action not-same-parent, prints the naming
# lines of its name (the candidates) with the chain of their ancestor headers (and whether each block on the chain is a METHOD by the mover's rule), and the
# declarations of the name in the file with their chains. Mix and Commander from the working tree (= HEAD); kernel from refs/opus/232L. Read only.
import os
import subprocess
import sys

sys.path.insert(0, r"C:\Nyasha_Planet\LMX\dev\k3-work\haiku\names-below\tools")
import names_below_mover8 as m  # the mover of moved4 (same parser, same method rule)

REPO = r"C:\Nyasha_Planet\LMX"
NB = r"C:\Nyasha_Planet\LMX\dev\k3-work\haiku\names-below"


def load(rel, base):
    if base:
        data = subprocess.run(["git", "-C", REPO, "show", base + ":" + rel], capture_output=True, check=True).stdout
        return data.decode("utf-8", "surrogateescape").split("\n")
    with open(os.path.join(REPO, rel.replace("/", os.sep)), encoding="utf-8", errors="surrogateescape", newline="") as f:
        return f.read().split("\n")


def chain_text(lines, parent, children, node):
    out = []
    p = node
    while p is not None:
        flag = "METHOD" if m.is_method(lines, children, p) else "data"
        out.append("%d[%s]%s" % (p + 1, flag, m.norm(lines[p])[:48]))
        p = parent.get(p)
    return " <- ".join(out)


def main():
    targets = []
    for root, _, files in os.walk(os.path.join(NB, "moved4")):
        for fn in files:
            if fn.endswith(".report.tsv"):
                rel = os.path.relpath(os.path.join(root, fn[: -len(".report.tsv")]), os.path.join(NB, "moved4")).replace("\\", "/")
                targets.append(("working", rel))
    for root, _, files in os.walk(os.path.join(NB, "kernel-232L-moved")):
        for fn in files:
            if fn.endswith(".report.tsv"):
                rel = os.path.relpath(os.path.join(root, fn[: -len(".report.tsv")]), os.path.join(NB, "kernel-232L-moved")).replace("\\", "/")
                targets.append(("232L", rel))
    for base, rel in sorted(targets):
        rp = os.path.join(NB, "moved4" if base == "working" else "kernel-232L-moved", rel.replace("/", os.sep) + ".report.tsv")
        header = None
        rows = []
        with open(rp, encoding="utf-8", errors="replace") as f:
            for line in f:
                if header is None:
                    if line.startswith("#"):
                        header = line[1:].strip().split("\t")
                    continue
                d = dict(zip(header, line.rstrip("\n").split("\t")))
                if d.get("action") == "not-same-parent":
                    rows.append(d)
        if not rows:
            continue
        lines = load(rel, None if base == "working" else "refs/opus/232L")
        content, parent, children, end = m.parse(lines)
        print("== %s (%s): %d rows" % (rel, base, len(rows)))
        for d in rows:
            name, text = d["name"], d["text"]
            key = m.norm(text)[:40]
            cands = [i for i in content if name in m.TOKEN.findall(lines[i]) and m.decl_name(lines[i]) != name and key and key in m.norm(lines[i])]
            decls = [i for i in content if m.decl_name(lines[i]) == name]
            print("  row name=%s text=%r" % (name, key))
            for c in cands[:3]:
                print("    naming line %d: %s" % (c + 1, m.norm(lines[c])[:80]))
                print("      chain: %s" % chain_text(lines, parent, children, c))
            for dd in decls[:4]:
                print("    declaration %d: %s" % (dd + 1, m.norm(lines[dd])[:60]))
                print("      chain: %s" % chain_text(lines, parent, children, parent.get(dd)) if parent.get(dd) is not None else "      chain: (top level)")
        print()


if __name__ == "__main__":
    main()
