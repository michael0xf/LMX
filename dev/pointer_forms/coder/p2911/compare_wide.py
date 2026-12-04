"""Compare the wide graph set of two builds program by program (the four parts written by lw_graph_part.sh).

    python -I -B dev/pointer_forms/coder/p2911/compare_wide.py OLD_LABEL NEW_LABEL [OUT.tsv]

coder, 4 December 2026. A lead's acceptance tool for the takeover after Codex. It reads
build2/opus-lw/LABEL/graph-partN/graph-rows/PROGRAM.verdict of both builds and names every program whose verdict changed:
REGRESSED (passed before, fails now), REPAIRED (failed before, passes now), CHANGED (fails on both, another answer),
MOVED (another part). A program passes when the first line of its verdict starts with `exit 0`. With OUT.tsv it also
writes one row per changed program. Read-only for the build tree.
"""
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX/build2/opus-lw")


def verdicts(label):
    result = {}
    for part in (1, 2, 3, 4):
        folder = ROOT / label / f"graph-part{part}" / "graph-rows"
        if not folder.is_dir():
            raise SystemExit(f"{label}: no {folder}")
        for file in folder.glob("*.verdict"):
            lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
            first = lines[0] if lines else ""
            result[file.name[:-len(".verdict")]] = (part, first.startswith("exit 0"), first)
    return result


def main():
    old_label, new_label = sys.argv[1], sys.argv[2]
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    old, new = verdicts(old_label), verdicts(new_label)
    rows = []
    for name in sorted(set(old) | set(new)):
        if name not in old:
            rows.append(("ONLY-NEW", name, "", new[name][2]))
        elif name not in new:
            rows.append(("ONLY-OLD", name, old[name][2], ""))
        elif old[name][2] == new[name][2]:
            continue
        elif old[name][1] and not new[name][1]:
            rows.append(("REGRESSED", name, old[name][2], new[name][2]))
        elif not old[name][1] and new[name][1]:
            rows.append(("REPAIRED", name, old[name][2], new[name][2]))
        elif old[name][0] != new[name][0]:
            rows.append(("MOVED", name, old[name][2], new[name][2]))
        else:
            rows.append(("CHANGED", name, old[name][2], new[name][2]))
    kinds = {}
    for kind, _, _, _ in rows:
        kinds[kind] = kinds.get(kind, 0) + 1
    print("%s: programs %d, pass %d | %s: programs %d, pass %d" % (
        old_label, len(old), sum(1 for row in old.values() if row[1]),
        new_label, len(new), sum(1 for row in new.values() if row[1])))
    print("changes: " + ", ".join("%s %d" % item for item in sorted(kinds.items())))
    for kind in ("REGRESSED", "REPAIRED", "CHANGED", "MOVED", "ONLY-OLD", "ONLY-NEW"):
        names = [name for k, name, _, _ in rows if k == kind]
        if names:
            print("%s (%d): %s" % (kind, len(names), " ".join(names)))
    if out:
        with out.open("w", encoding="utf-8", newline="\n") as handle:
            for row in rows:
                handle.write("\t".join(row) + "\n")
        print("written " + str(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
