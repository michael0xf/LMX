# Probes of slice 1a, set B (the cases Sol asked to run on both bases, Request ID CODER-SOL-DESIGN-G1A-20261128-01):
# the sources and the expectations are written BEFORE the run, from the reading of the pre-scan path; then the
# answer of every Graph producer given on the command line (P0 parse code or tree).
#   python -I slice1a_probes_b.py OUT_DIR GRAPH [GRAPH ...]
import io
import os
import subprocess
import sys

PROBES = [
    ("q01_bracket_no_close", "y: f(a ]\n", "error 5 at 1:5 (the look for the parenthesis finds none: measured on the pre-scan path)"),
    ("q02_nested_bracket", "y: f(g(a ] b))\n", "error 33 at 1:10 (the bracket inside the inner body)"),
    ("q03_index_inside", "y: f(x[1])\n", "tree (the index consumes its own bracket)"),
    ("q04_token_after_call", "y: f(a) + b\n", "tree"),
    ("q05_two_calls", "y: f(a) g(b)\n", "tree"),
    ("q06_bracket_in_string", "y: f(a \"]\" b)\n", "tree"),
    ("q07_bracket_only", "y: f(])\n", "error 33 at 1:6"),
    ("q08_call_in_index", "y: x[f(a)]\n", "tree"),
    ("q09_bracket_then_close", "y: f(a ])\n", "error 33 at 1:8"),
    ("q10_bracket_in_frame_body", "y: f(a: b ] c)\n", "error 33 at 1:11"),
    ("q11_bracket_in_mark", "y: f(a {b ] c} d)\n", "tree"),
    ("q12_comment_after_call", "y: f(a) # note\n", "tree"),
    ("q13_empty_call", "y: f()\n", "tree"),
    ("q14_empty_call_tail", "y: f()g\n", "tree or a refusal: measured"),
    ("q15_call_in_group", "y: (f(a) b)\n", "tree or a refusal: measured"),
]


def answer(graph, source):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", source], capture_output=True, text=True, errors="replace")
    lines = [line for line in done.stdout.split("\n") if line.startswith(("P0 parse error", "structure", "frame", "  ", "atom")) or "cannot read" in line]
    return (done.returncode, " | ".join(line.strip() for line in lines[:8]))


def main():
    out = sys.argv[1]
    graphs = sys.argv[2:]
    os.makedirs(out, exist_ok=True)
    with io.open(os.path.join(out, "EXPECTATIONS.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Slice 1a probes, set B: expectations written before the run\n\n")
        for name, text, expectation in PROBES:
            handle.write("| %s | `%s` | %s |\n" % (name, text.strip(), expectation))
    same = 0
    for name, text, expectation in PROBES:
        source = os.path.join(out, name + ".lmx")
        io.open(source, "w", encoding="utf-8", newline="\n").write(text)
        answers = [answer(graph, source) for graph in graphs]
        mark = "SAME" if all(item == answers[0] for item in answers) else "DIFFERENT"
        same += mark == "SAME"
        print("%s %s: exit %d | %s" % (mark, name, answers[0][0], answers[0][1][:200]))
        if mark == "DIFFERENT":
            for index, item in enumerate(answers[1:], 2):
                print("     %d: exit %d | %s" % (index, item[0], item[1][:200]))
    print("probes %d | SAME %d | DIFFERENT %d" % (len(PROBES), same, len(PROBES) - same))


if __name__ == "__main__":
    main()
