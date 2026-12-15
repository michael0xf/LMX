# Probes of the proposed slice 1a (a compact call body on one line): eleven sources and the expectations recorded
# BEFORE the run (DESIGN-G1.md section 8), then the answer of two Graph producers (P0 parse code or tree).
#   python -I slice1a_probes.py OUT_DIR GRAPH_A GRAPH_B
import io
import os
import subprocess
import sys

PROBES = [
    ("p01_close_bracket", "y: f(a ] b)\n", "error 33 at 1:8 (unmatched closing bracket)"),
    ("p02_unclosed", "y: f(a\n", "error 5 at 1:5 (unclosed parenthesized form)"),
    ("p03_comment_swallows", "y: f(a # note)\n", "error 5 at 1:5"),
    ("p04_frame_inside", "y: f(a: b)\n", "tree unchanged"),
    ("p05_nested_call", "y: f(g(x))\n", "tree unchanged"),
    ("p06_trailing_comma", "y: f(a, )\n", "tree unchanged"),
    ("p07_call_then_index", "y: f(a) [1]\n", "tree unchanged"),
    ("p08_string_with_paren", "y: f(\"x)y\")\n", "tree unchanged"),
    ("p09_mix_with_paren", "y: f(`x)y`)\n", "tree unchanged"),
    ("p10_two_statements", "y: f(a); g(b)\n", "tree unchanged"),
    ("p11_semicolon_inside", "y: f(a; b)\n", "tree unchanged"),
]


def main():
    out, graph_a, graph_b = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    with io.open(os.path.join(out, "EXPECTATIONS.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Slice 1a probes: expectations written before the run (DESIGN-G1.md, section 8)\n\n")
        for name, text, expectation in PROBES:
            handle.write("| %s | `%s` | %s |\n" % (name, text.strip(), expectation))
    same = 0
    for name, text, expectation in PROBES:
        source = os.path.join(out, name + ".lmx")
        io.open(source, "w", encoding="utf-8", newline="\n").write(text)
        answers = []
        for tag, graph in (("A", graph_a), ("B", graph_b)):
            done = subprocess.run([graph, "0", "entry", "0", "--", "p0", source], capture_output=True, text=True, errors="replace")
            lines = [line for line in done.stdout.split("\n") if line.startswith(("P0 parse error", "structure", "frame", "  ", "atom")) or "cannot read" in line]
            answers.append((done.returncode, " | ".join(line.strip() for line in lines[:6])))
        mark = "SAME" if answers[0] == answers[1] else "DIFFERENT"
        same += answers[0] == answers[1]
        print("%s %s: exit %d | %s" % (mark, name, answers[0][0], answers[0][1][:230]))
        if mark == "DIFFERENT":
            print("     B: exit %d | %s" % (answers[1][0], answers[1][1][:230]))
    print("probes %d | SAME %d | DIFFERENT %d" % (len(PROBES), same, len(PROBES) - same))


if __name__ == "__main__":
    main()
