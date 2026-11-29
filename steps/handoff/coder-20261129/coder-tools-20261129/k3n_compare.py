"""Compare the regression verdicts of the two sets row by row.

    python k3n_compare.py LIST.tsv OUT_ROOT

A verdict file holds: `exit N | interp=.. native=.. forced=.. | <driver lines> | interp:<after> native:<after>
forced:<after>`. Two rows agree when the tool exit, the verdict of each mode, the interpreter's exit letter and the
AFTER blocks of the three modes are equal. (The driver line of an image says `42 checks, 0 roots` before the line
`lmx: R0 was stopped: its turn failed` of a refused launch: it is not read.) Rows are grouped: green on both, red on
both with the same answers (the known reds of the accepted set), the rows of this slice (red on the baseline only),
different. Writes OUT_ROOT/compare.tsv.
"""
import io
import re
import sys

GREEN = "exit 0 | interp=PASS native=PASS forced=PASS"


def load(path):
    with io.open(path, encoding="utf-8") as handle:
        return handle.read().strip()


def letter(root, which, name):
    """The exit letter of the interpreter: `exit N` of a refused launch, `ok` of a completed one."""
    path = "%s/%s/%s/interp.log" % (root, which, name)
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        text = handle.read()
    match = re.search(r"l2_eternal_driver: exit (\d+), expected", text)
    if match:
        return "exit" + match.group(1)
    return "ok" if "42 checks, 0 roots" in text else "?"


def main():
    rows = [line.split("\t") for line in io.open(sys.argv[1], encoding="utf-8").read().splitlines()[1:] if line.strip()]
    root = sys.argv[2]
    kinds = dict((name, kind) for name, kind, source, pin, entry in rows)
    groups = {"green both": [], "red both, same": [], "rows of the slice": [], "different": []}
    table = ["name\tclass\tpin\tgroup\tbaseline\tcandidate"]
    for name, kind, source, pin, entry in rows:
        b = load("%s/baseline/%s.verdict" % (root, name))
        c = load("%s/candidate/%s.verdict" % (root, name))
        parts_b, parts_c = b.split(" | "), c.split(" | ")
        # exit and verdicts; the AFTER blocks
        key_b = (parts_b[0], parts_b[1], letter(root, "baseline", name), parts_b[3])
        key_c = (parts_c[0], parts_c[1], letter(root, "candidate", name), parts_c[3])
        agree = key_b == key_c
        green_b, green_c = b.startswith(GREEN), c.startswith(GREEN)
        if green_b and green_c:
            group = "green both" if agree else "different"
        elif not green_b and not green_c:
            group = "red both, same" if agree else "different"
        elif green_c and kind.startswith("K3n"):
            group = "rows of the slice"
        else:
            group = "different"
        groups[group].append(name)
        table.append("\t".join([name, kind, pin, group, b, c]))
    for group, names in groups.items():
        print("%s: %d%s" % (group, len(names), (" " + " ".join(names)) if group in ("rows of the slice", "different") else ""))
    with io.open(root + "/compare.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(table) + "\n")
    for title, key in (("green", "green both"), ("red", "red both, same")):
        by_kind = {}
        for name in groups[key]:
            by_kind[kinds[name]] = by_kind.get(kinds[name], 0) + 1
        print("%s by class: %s" % (title, sorted(by_kind.items(), key=lambda item: -item[1])))
    print("letters of the rows red on both (interp):")
    red = {}
    for name in groups["red both, same"]:
        red.setdefault(letter(root, "candidate", name), []).append(name)
    for key, names in sorted(red.items()):
        print("   %s: %d %s" % (key, len(names), " ".join(names)))


if __name__ == "__main__":
    main()
