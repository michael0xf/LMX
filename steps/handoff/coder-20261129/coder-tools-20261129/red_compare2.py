# Compare two `failures.tsv` of the tool's suite by row (program, mode, root) and by class: prints the rows only one
# side has and the rows whose class changed.
#   python -I red_compare2.py BASE_FAILURES NEW_FAILURES
import io
import sys


def rows(path):
    result = {}
    for line in io.open(path, encoding="utf-8", errors="replace").read().split("\n"):
        if not line.strip():
            continue
        cells = line.split("\t")
        result[cells[1]] = (cells[0], cells[3] if len(cells) > 3 else "")
    return result


def main():
    base, new = rows(sys.argv[1]), rows(sys.argv[2])
    only_new = sorted(k for k in new if k not in base)
    only_base = sorted(k for k in base if k not in new)
    changed = sorted(k for k in new if k in base and new[k][0] != base[k][0])
    moved = sorted(k for k in new if k in base and new[k][0] == base[k][0] and new[k][1] != base[k][1])
    print("base rows %d | new rows %d | same rows %d" % (len(base), len(new), len(set(base) & set(new))))
    print("only new (%d):" % len(only_new))
    for key in only_new:
        print("   ", new[key][0], key, "|", new[key][1])
    print("only base (%d):" % len(only_base))
    for key in only_base:
        print("   ", base[key][0], key, "|", base[key][1])
    print("class changed (%d):" % len(changed))
    for key in changed:
        print("   ", key, "|", base[key][0], "->", new[key][0], "|", base[key][1], "->", new[key][1])
    print("cause changed, class same (%d):" % len(moved))
    for key in moved:
        print("   ", key, "|", base[key][1], "->", new[key][1])


if __name__ == "__main__":
    main()
