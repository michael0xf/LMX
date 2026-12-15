# How the common P0 reads calls whose arguments span lines today: the sources and the answer of one Graph producer
# (the diagnostic, or the tree with the ledger of the bounded forms). An inventory for the design of the next slice
# (the body of a call that spans lines read by return); no expectation is claimed here -- the answers are measured.
#   python -I multiline_probes.py GRAPH OUT_DIR
import io
import os
import re
import subprocess
import sys

SOURCES = [
    ("m01_args_next_line", "y: f(a,\n    b)\n"),
    ("m02_open_at_line_end", "y: f(\n    a\n    b)\n"),
    ("m03_open_at_line_end_dots", "y: f(\n    . a\n    . b\n    )\n"),
    ("m04_group_tail_call", "y: (\n    f(a,\n      b)\n    )\n"),
    ("m05_group_tail_first_line", "y: (f(a,\n      b)\n    )\n"),
    ("m06_nested_multiline", "y: f(g(a,\n        b),\n    c)\n"),
    ("m07_in_mark", "y: {f(a,\n      b)}\n"),
    ("m08_string_across_lines", "y: f(\"a\n    b\")\n"),
    ("m09_comment_line_inside", "y: f(\n    a\n    # note\n    b\n    )\n"),
    ("m10_index_multiline", "y: x[a,\n      b]\n"),
    ("m11_close_on_own_line_same_indent", "y: f(\n    a\n)\n"),
    ("m12_bare_paren_line", "y: f(a\n)\n"),
]


def run(graph, path, *words):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n")
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n")
    diag = [line for line in err if "P0 parse error" in line or "cannot read" in line]
    return done.returncode, out, diag


def main():
    graph, out = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    for name, text in SOURCES:
        path = os.path.join(out, name + ".lmx")
        io.open(path, "w", encoding="utf-8", newline="\n").write(text)
        code, lines, diag = run(graph, path, "boundaries")
        tree = [line for line in lines if line.startswith(("structure", "frame", "atom", "Square", "  "))]
        rows = [line for line in lines if re.match(r"^(ROUND|SQUARE|MIX) ", line)]
        print("== %s | %s" % (name, text.strip().replace("\n", " / ")))
        print("   exit %d | %s" % (code, diag[0] if diag else "tree, %d lines" % len(tree)))
        for line in tree[:14]:
            print("   " + line)
        for line in rows:
            print("   ledger: " + line)


if __name__ == "__main__":
    main()
