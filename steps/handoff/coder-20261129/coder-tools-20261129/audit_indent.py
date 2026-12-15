"""Audit LMX/L2 sources for the P0 rule behind "parse error 13: source level decrease must be one step unless a tail
cutter is used" (p0_parser.lm2:4858-4867). Between two consecutive code lines (blank lines and `#` comment lines skipped)
the indentation may decrease by more than one step of 4 columns only to a tail cutter `---` (it closes every level down
to its own) or to a line of column 0.

    python audit_indent.py FILE [FILE ...]

Exit 1 when a decrease of more than one step (or a non-multiple-of-4 indent of a code line) is found.
"""
import io
import sys

STEP = 4


def audit(path):
    bad = []
    previous = None  # (line number, indent)
    with io.open(path, "r", encoding="utf-8", newline="") as handle:
        for number, line in enumerate(handle, 1):
            line = line.rstrip("\r\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            indent = len(line) - len(line.lstrip(" "))
            if indent % STEP != 0:
                bad.append((number, "indent %d is not a multiple of %d" % (indent, STEP)))
                previous = (number, indent)
                continue
            # p0_parser.lm2:4863 -- a decrease of more than one level is refused unless the line is a tail cutter. A line
            # of column 0 closes every open level as well (the accepted sources end six functions of lmx_graph.lm2 with a
            # `return:` at column 0; the generated L1 keeps it inside the function).
            cutter = line.strip() == "---" or indent == 0
            if previous is not None and indent < previous[1] and previous[1] - indent > STEP and not cutter:
                bad.append((number, "decrease %d -> %d from line %d without a tail cutter" % (previous[1], indent, previous[0])))
            if previous is not None and indent > previous[1] and indent - previous[1] > STEP:
                bad.append((number, "increase %d -> %d from line %d of more than one step" % (previous[1], indent, previous[0])))
            previous = (number, indent)
    return bad


def main():
    failed = 0
    for path in sys.argv[1:]:
        bad = audit(path)
        print("%s: %d suspicious lines" % (path.rsplit("/", 1)[-1] + "/" + path.rsplit("/", 2)[-2], len(bad)))
        for number, why in bad[:40]:
            print("   :%d %s" % (number, why))
        failed += len(bad)
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
