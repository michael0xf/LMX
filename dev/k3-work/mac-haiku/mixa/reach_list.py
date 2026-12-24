#!/usr/bin/env python3
# dev/k3-work/mac-haiku/mixa/reach_list.py (mac-haiku, 24 December 2026): for each part of mac-finder's list (dev/k3-work/mac-finder/ASTRA-DRAFTS-PARTS.tsv),
# whether the checks of this round reach it. A method (Structure\group\method) is reached by a check when the product C of that check holds its C
# name (coverage.py's rule); a group is reached when one of its methods is. The list still names the files under mixamanager; the parts are looked up
# under their new folder, lmx_commander. A part that names a type, not a method, is marked as such. Prints every part with its status per check, and
# the parts that no check reaches.
#   python3 -B dev/k3-work/mac-haiku/mixa/reach_list.py <list.tsv> <check name=lmx.c> [<check name=lmx.c> ...] -- <file.lm2> [<file.lm2> ...]
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import coverage  # noqa: E402  (methods() and is_reached() of the same folder)

OLD, NEW = "docs/com.mtk.map/mixamanager/", "docs/com.mtk.map/lmx_commander/"


def main(argv):
    split = argv.index("--")
    list_path, checks, rest = argv[0], argv[1:split], argv[split + 1:]
    lm2 = []
    for item in rest:
        if item.startswith("@"):  # a file that lists the .lm2 paths, one a line
            lm2 += [line.strip() for line in open(item[1:], encoding="utf-8") if line.strip()]
        else:
            lm2.append(item)
    texts = {}
    for item in checks:
        name, _, path = item.partition("=")
        texts[name] = open(path, encoding="utf-8", errors="replace").read()
    methods = []
    for f in lm2:
        methods.extend(coverage.methods(f))
    reached = {name: set() for name in texts}
    for s, g, n in methods:
        for name, text in texts.items():
            if coverage.is_reached(text, s, g, n):
                reached[name].add((s, g, n))
    overall = set().union(*reached.values()) if reached else set()
    rows = [line.split("\t") for line in open(list_path, encoding="utf-8").read().split("\n")[1:] if line.strip()]
    lines, unreached = [], []
    counts = {}
    for r in rows:
        part, kind, where = r[0], r[1], r[2].replace(OLD, NEW)
        p = part.split("\\")
        if kind.startswith("метод"):
            if len(p) != 3:
                status = "type or group path, not a method"
            elif (p[0], p[1], p[2]) not in {(s, g, n) for s, g, n in methods}:
                status = "not a method of the given files"
            else:
                by = [c for c in texts if (p[0], p[1], p[2]) in reached[c]]
                status = ("reached by " + ", ".join(by)) if by else "NOT REACHED"
        else:  # группа
            inside = [(s, g, n) for s, g, n in methods if s == p[0] and (len(p) == 1 or g == p[1])]
            if not inside:
                status = "no method under it"
            else:
                by = [c for c in texts if any(m in reached[c] for m in inside)]
                status = ("reached by " + ", ".join(by)) if by else "NOT REACHED"
        counts[status.split(" by ")[0] if status.startswith("reached") else status] = counts.get(
            status.split(" by ")[0] if status.startswith("reached") else status, 0) + 1
        lines.append(f"{part}\t{kind}\t{where}\t{status}")
        if status == "NOT REACHED":
            unreached.append(f"{part}\t{kind}\t{where}")
    for line in lines:
        print(line)
    print("--- summary:")
    for k in sorted(counts):
        print(f"  {k}: {counts[k]}")
    print(f"  parts no check reaches: {len(unreached)}")
    print(f"  methods of the given files: {len(methods)}; reached by some check: {len(overall)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
