# The positional form of the norm (LMX_grammar.ru.md:61: «(a b c) := f()», «(a b) := (copy(Pair))») and neighbours as
# the common P0 reads them today: measured, no expectation claimed. An observation for Sol (Sol named
# `(a b) := f()` a control of slice 1c: "the group keeps its places").
#   python -I probes_assign.py GRAPH OUT_DIR
import io
import os
import re
import subprocess
import sys

SOURCES = [
    ("a01_two_places_call", "(a b) := f()\n"),
    ("a02_three_places_call", "(a b c) := f()\n"),
    ("a03_three_places_group", "(a b c) := (c, a, b)\n"),
    ("a04_two_places_call_spaced", "(a b)  :=  f()\n"),
    ("a05_in_body", "y:\n    (a b) := f()\n"),
    ("a06_in_body_three", "y:\n    (a b c) := f()\n"),
    ("a07_group_value", "(a b)\n"),
    ("a08_head_then_group", "y: (a b)\n"),
]

DIAG = re.compile(r"P0 parse error (\d+) at (\d+):(\d+): (.*)")


def main():
    graph, out = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    for name, text in SOURCES:
        path = os.path.join(out, name + ".lmx")
        io.open(path, "w", encoding="utf-8", newline="\n").write(text)
        done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        lines = done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n")
        err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")
        found = DIAG.search(err)
        tree = [line.strip() for line in lines if line.startswith(("structure", "frame", "atom", "Square", "  "))]
        answer = ("%s@%s:%s %s" % found.groups()) if found else " ; ".join(tree)
        print("%-28s | %-22s | %s" % (name, text.strip().replace("\n", " / "), answer))


if __name__ == "__main__":
    main()
