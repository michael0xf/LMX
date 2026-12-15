# Compare two `failures.tsv` of the tool's suite by row identity: class, program with mode and root, expectation
# and actual cause (the log path is not part of the identity). Prints the counts and the rows only one side has.
#   python -I red_compare.py BASE_FAILURES NEW_FAILURES OUT_FILE
import io
import sys


def rows(path):
    result = {}
    for line in io.open(path, encoding="utf-8", errors="replace").read().split("\n"):
        if not line.strip():
            continue
        cells = line.split("\t")
        key = "\t".join(cells[:4])
        result[key] = result.get(key, 0) + 1
    return result


def main():
    base, new, out = rows(sys.argv[1]), rows(sys.argv[2]), sys.argv[3]
    only_new = sorted(k for k in new if k not in base)
    only_base = sorted(k for k in base if k not in new)
    common = [k for k in new if k in base]
    names_new = sorted(set(k.split("\t")[1] for k in only_new))
    handle = io.open(out, "w", encoding="utf-8", newline="\n")
    for title, keys in (("only in the new run (regressions)", only_new), ("only in the base run (no longer red)", only_base)):
        handle.write("== %s: %d rows, %d programs\n" % (title, len(keys), len(set(k.split("\t")[1] for k in keys))))
        for key in keys:
            handle.write(key + "\n")
    handle.close()
    print("base rows %d | new rows %d | common %d | only new %d (%d programs) | only base %d" % (
        len(base), len(new), len(common), len(only_new), len(names_new), len(only_base)))
    for name in names_new:
        print("  NEW RED:", name)
    for key in only_base:
        print("  no longer red:", key[:150])


if __name__ == "__main__":
    main()
