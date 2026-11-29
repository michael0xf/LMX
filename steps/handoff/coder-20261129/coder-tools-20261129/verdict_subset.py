"""Compare verdict files (rows_set.py layout: DIR/<name>.verdict) of two runs for the names of one row list only.

    python verdict_subset.py OLD_DIR NEW_DIR LIST.tsv [OUT.tsv]

Prints the counts (equal, changed, missing), then every changed row with its old and new line, and writes the table.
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
    old_dir, new_dir, list_path = sys.argv[1:4]
    out = sys.argv[4] if len(sys.argv) > 4 else None
    names = [line.split("\t")[0] for line in io.open(list_path, encoding="utf-8", errors="replace").read().splitlines()[1:] if line.strip()]
    equal, changed, missing, green = [], [], [], 0
    for name in names:
        old, new = load(old_dir, name), load(new_dir, name)
        if old is None or new is None:
            missing.append(name + (" (new)" if new is None else " (old)"))
        elif old == new:
            equal.append(name)
            if "interp=PASS native=PASS forced=PASS" in new and new.startswith("exit 0"):
                green += 1
        else:
            changed.append((name, old, new))
    red = len(equal) - green
    print("rows %d; equal %d (green %d, red %d); changed %d; missing %d" % (len(names), len(equal), green, red, len(changed), len(missing)))
    for name, old, new in changed:
        print("CHANGED %s\n   old: %s\n   new: %s" % (name, old[:170], new[:170]))
    if missing:
        print("MISSING " + " ".join(missing[:20]))
    if out:
        with io.open(out, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("name\tverdict\told\tnew\n")
            for name in equal:
                handle.write("%s\tequal\t\t\n" % name)
            for name, old, new in changed:
                handle.write("%s\tchanged\t%s\t%s\n" % (name, old, new))
    raise SystemExit(1 if missing else 0)


if __name__ == "__main__":
    main()
