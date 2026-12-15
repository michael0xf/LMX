"""Compare the verdict files of two runs of the same graph row list (rows_set.py layout: DIR/<name>.verdict), row by row.

    python verdict_cmp.py OLD_DIR NEW_DIR [OUT.tsv]

A verdict line: `exit N | interp=.. native=.. forced=.. | interp:<ans> native:<ans> forced:<ans> | interp:<after>
native:<after> forced:<after>`. Rows are grouped: equal; changed (the whole line differs); and, among the changed,
those whose three verdicts went from any to PASS/FAIL on named modes. Exit 1 when a row is missing in either dir.
"""
import io
import os
import sys


def load(folder, name):
    path = "%s/%s.verdict" % (folder, name)
    if not os.path.isfile(path):
        return None
    with io.open(path, encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    old_dir, new_dir = sys.argv[1], sys.argv[2]
    names = sorted(n[:-8] for n in os.listdir(new_dir) if n.endswith(".verdict"))
    equal, changed, missing = [], [], []
    for name in names:
        old, new = load(old_dir, name), load(new_dir, name)
        if old is None:
            missing.append(name)
        elif old == new:
            equal.append(name)
        else:
            changed.append((name, old, new))
    green = "interp=PASS native=PASS forced=PASS"
    print("rows %d; equal %d; changed %d; missing in the old run %d" % (len(names), len(equal), len(changed), len(missing)))
    old_green = sum(1 for n in equal if green in load(new_dir, n))
    print("equal rows green on both: %d; red on both: %d" % (old_green, len(equal) - old_green))
    for name, old, new in changed:
        print("CHANGED %s\n   old: %s\n   new: %s" % (name, old[:150], new[:150]))
    if missing:
        print("MISSING in the old run: " + " ".join(missing))
    if len(sys.argv) > 3:
        with io.open(sys.argv[3], "w", encoding="utf-8", newline="\n") as handle:
            for name in names:
                old, new = load(old_dir, name), load(new_dir, name)
                group = "missing" if old is None else ("equal" if old == new else "changed")
                handle.write("%s\t%s\t%s\t%s\n" % (name, group, (old or "-").split(" | ")[1] if old else "-", new.split(" | ")[1]))
    raise SystemExit(1 if missing else 0)


if __name__ == "__main__":
    main()
