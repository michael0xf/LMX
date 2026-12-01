# The graph-set rows of П1.2, written BEFORE the code from the controls of p12_rows.py (DESIGN-P1-2-rev2.md §3): for
# each pinned row a fixture NAME.lm3 (the same program) and NAME.expected, the print after the run. The print of the
# graph is taken from today's tool (the structure of the source does not depend on the slice). Only the root value
# Observed\seen is the norm's: the expected value for a row that must pass, today's 0 for a row that must be refused.
# The pin of the row list: 0 1 0 for a pass, 1 1 4 for a refusal. Row Q is measured, not pinned, and is left out.
#   python -I p12_graph_rows.py BASE_GRAPH_EXE OUT_DIR
import io
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p12_rows  # noqa: E402


def after_print(graph, path):
    done = subprocess.run([graph, "0", "entry", "0", "--", "run", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          timeout=120)
    out = done.stdout.replace(b"\r\n", b"\n").decode("utf-8")
    begin = out.find("GRAPH-AFTER-BEGIN\n")
    end = out.find("GRAPH-AFTER-END")
    if begin < 0 or end < 0:
        raise SystemExit("no after print for " + path)
    return out[begin + len("GRAPH-AFTER-BEGIN\n"):end]


def main():
    graph, out_dir = sys.argv[1:3]
    os.makedirs(out_dir, exist_ok=True)
    rows = ["name\tkind\tsource\tpin\tentry"]
    for name, fn, call, want in p12_rows.ROWS:
        if want == "measure":
            continue
        row = "p12_" + name
        source = p12_rows.PRE + p12_rows.DATA + p12_rows.FNS[fn] + p12_rows.MAIN % call
        header = "# П1.2 control %s (DESIGN-P1-2-rev2.md §3): %s -- %s.\n" % (name[1:], call, want)
        path = os.path.join(out_dir, row + ".lm3")
        io.open(path, "w", encoding="utf-8", newline="\n").write(header + source)
        text = after_print(graph, path)
        if len(re.findall(r"int: seen -?\d+\n", text)) != 1:
            raise SystemExit("the print of %s has not exactly one `int: seen N`" % row)
        refused = want.startswith(p12_rows.REFUSED)
        # The norm's value: the expected one for a pass, 0 (untouched) for a refusal.
        text = re.sub(r"int: seen -?\d+\n", "int: seen %s\n" % ("0" if refused else want), text, count=1)
        io.open(os.path.join(out_dir, row + ".expected"), "w", encoding="utf-8", newline="\n").write(text)
        rows.append("%s\tgraph p12 2026-11-29\tgraph\t%s\t" % (row, "1 1 4" if refused else "0 1 0"))
        print("%-10s %-10s %s" % (row, "refused" if refused else "seen " + want, call))
    # The pair rule at the builder (Fable, condition 4): the print of the graph, written by the norm, not by a run.
    row = "p12_builder_pair"
    io.open(os.path.join(out_dir, row + ".lm3"), "w", encoding="utf-8", newline="\n").write(
        "# П1.2, the pair rule at the builder: a char array head without a value is the typed place an int head is.\n"
        + p12_rows.BUILDER_PAIR)
    io.open(os.path.join(out_dir, row + ".expected"), "w", encoding="utf-8", newline="\n").write(
        p12_rows.BUILDER_PAIR_EXPECTED)
    rows.append("%s\tgraph p12 2026-11-29\tgraph\t0 1 0\t" % row)
    io.open(os.path.join(out_dir, "p12_builder_measured.lmx"), "w", encoding="utf-8", newline="\n").write(
        p12_rows.BUILDER_MEASURED)
    io.open(os.path.join(out_dir, "p12-rows.tsv"), "w", encoding="utf-8", newline="\n").write("\n".join(rows) + "\n")
    print("%d rows" % (len(rows) - 1))


if __name__ == "__main__":
    main()
