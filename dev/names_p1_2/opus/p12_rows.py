# The controls of П1.2 (DESIGN-P1-2-rev2.md §3, agreed by Fable OPUS-FABLE-P1-2-DESIGN-20261129-03), written BEFORE the
# code. Each row is one program: the call writes its answer into Observed\seen (coder's harness of p12_check.py), and
# the tool's `run` gives the value and the interpreter's answer. The expectation column is the norm; it is never
# fitted to a run. A value that cannot be built on the route is reported by the build answer of the row.
#   python -I p12_rows.py GRAPH_EXE OUT_DIR [ROW ...]
import io
import os
import re
import subprocess
import sys

PRE = "(\n    Observed:\n        int: seen 0\n        int: calls 0\n)\n"
DATA = ("@: Sizes ([]int: sizes [2 2 3])\n"
        "@: Fixed ([3]int: a [1 2 3])\n"
        "@: K ([]char: k ['a' '+' 'b'])\n"
        "@: Two ([]int: two [5 6])\n"
        "@: Pair ([2]int: p [5 6])\n"
        "@: Four ([]int: four [1 2 3 4])\n"
        "@: Six ([]int: six [1 2 3 4 5 6])\n"
        "@: E ([]int: e [])\n"
        "@: M ([2][3]int: m [1 2 3; 4 5 6])\n"
        "@: Q ([][]int: q [1 2 3 4 5 6])\n"
        "@: W6 ([][3]int: w [1 2 3 4 5 6])\n"
        "@: W9 ([][3]int: w [1 2 3 4 5 6 7 8 9])\n"
        "@: T3 ([2][3][4]int: t [1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24])\n")
FNS = {
    "len_int": "fn: len_int ([]int: a) int\n    return: length(a)\nend: len_int\n",
    "len_char": "fn: len_char ([]char: k) int\n    return: length(k)\nend: len_char\n",
    "first": "fn: first ([]int: a) int\n    return: a[0]\nend: first\n",
    "fixed": "fn: fixed ([3]int: a) int\n    return: length(a)\nend: fixed\n",
    "pick": "fn: pick ([]int: a) int\n    return: 1\nend: pick\nfn: pick ([]char: k) int\n    return: 2\nend: pick\n",
    "by": "fn: by ([2]int: a) int\n    return: 2\nend: by\nfn: by ([3]int: a) int\n    return: 3\nend: by\n",
    "same_type": "fn: same_type ([]int: a; []int: b) int\n    return: typeof(a) = typeof(b)\nend: same_type\n",
    "req": "fn: req (required: []int: a) int\n    return: length(a)\nend: req\n",
    "mat": "fn: mat ([2][3]int: a) int\n    node\\Observed\\calls := node\\Observed\\calls + 1\n    return: length(a)\nend: mat\n",
    "six": "fn: six ([6]int: a) int\n    return: length(a)\nend: six\n",
    "six_type": "fn: six_type ([6]int: a) int\n    return: typeof(a) = typeof(M\\m)\nend: six_type\n",
    "rows4": "fn: rows4 ([][4]int: a) int\n    return: length(a)\nend: rows4\n",
    "w3": "fn: w3 ([][3]int: a) int\n    return: length(a)\nend: w3\n",
    "d2": "fn: d2 ([2][]int: a) int\n    return: length(a)\nend: d2\n",
    "d": "fn: d ([]int: a [7 8]) int\n    return: length(a)\nend: d\n",
    "f_ptr": "fn: f_ptr (@int: p) int\n    return: 1\nend: f_ptr\n",
    "f_cptr": "fn: f_cptr (@char: p) int\n    return: 1\nend: f_cptr\n",
}
MAIN = "sub: main ()\n    @: shared node[0]\n    shared\\Observed\\seen := %s\nmain()\n"
REFUSED = "refused 4"
# row, function, call, expectation ("measure" for a row the design records and does not pin)
ROWS = [
    ("r01", "len_int", "len_int(Sizes\\sizes)", "3"),
    ("r02", "len_char", "len_char(K\\k)", "3"),
    ("r03", "len_char", 'len_char("a+b")', "3"),
    ("r04", "first", "first(Fixed\\a)", "1"),
    ("r05", "fixed", "fixed(Fixed\\a)", "3"),
    ("r06", "len_char", "len_char(Sizes\\sizes)", REFUSED),
    ("r07", "len_int", "len_int(K\\k)", REFUSED),
    ("r08", "len_int", 'len_int("a+b")', REFUSED),
    ("r09", "fixed", "fixed(Sizes\\sizes)", "3"),
    ("r10", "len_int", "len_int(Fixed\\a)", "3"),
    ("rA", "fixed", "fixed(Two\\two)", REFUSED),
    ("rB", "fixed", "fixed(Pair\\p)", REFUSED),
    ("rC1a", "pick", "pick(Sizes\\sizes)", "1"),
    ("rC1b", "pick", "pick(K\\k)", "2"),
    ("rC1c", "pick", 'pick("a+b")', "2"),
    ("rC2a", "by", "by(Sizes\\sizes)", "3"),
    ("rC2b", "by", "by(Two\\two)", "2"),
    ("rC2c", "by", "by(Four\\four)", REFUSED),
    ("rD1", "same_type", "same_type(Fixed\\a; Sizes\\sizes)", "0"),
    ("rD2", "same_type", "same_type(Fixed\\a; Fixed\\a)", "1"),
    ("rF", "len_int", "len_int(a := Sizes\\sizes)", "3"),
    ("rG", "req", "req(Sizes\\sizes)", "3"),
    ("rH1", "len_int", "len_int(E\\e)", "0"),
    ("rH2", "fixed", "fixed(E\\e)", REFUSED),
    ("rI1", "len_int", "len_int(M\\m)", "6"),
    ("rI2", "first", "first(M\\m)", "1"),
    ("rJ1", "same_type", "same_type(M\\m; M\\m)", "1"),
    ("rJ2", "same_type", "same_type(M\\m; Sizes\\sizes)", "0"),
    ("rK", "mat", "mat(Six\\six)", REFUSED + "; calls 0"),
    ("rL1", "six", "six(M\\m)", "6"),
    ("rL2", "six_type", "six_type(M\\m)", "1"),
    ("rM", "fixed", "fixed(M\\m)", REFUSED),
    ("rN", "rows4", "rows4(T3\\t)", REFUSED),
    ("rO1", "w3", "w3(M\\m)", "6"),
    ("rO2", "w3", "w3(Q\\q)", REFUSED),
    ("rP1", "d2", "d2(W6\\w)", "6"),
    ("rP2", "d2", "d2(W9\\w)", REFUSED),
    ("rQ", "f_ptr", "f_ptr(@Sizes\\sizes)", "measure"),
    ("rR1", "d", "d()", "2"),
    ("rR2", "d", "d(Sizes\\sizes)", "3"),
    # Sonnet's rows: an actual that is no Array at an Array formal.
    ("rS1", "len_int", "len_int(5)", REFUSED),
    ("rS2", "len_int", "len_int(Sizes)", REFUSED),
    # Fable's condition 1: a char pointer formal beside Q, measured.
    ("rQc", "f_cptr", "f_cptr(@K\\k)", "measure"),
]

# Fable's condition 4: the pair rule at the builder, pinned by the print; `@char: q` (condition 1) and the string
# default (condition 5) are measured in a file of their own, not pinned.
BUILDER_PAIR = "[]int: a\n[]char: k\n"
BUILDER_PAIR_EXPECTED = "([]int: a)\n([]char: k)\n"
BUILDER_MEASURED = "@int: p\n@char: q\n[]char: s \"abc\"\nfn: g ([]char: k \"abc\") int\n    return: length(k)\nend: g\n"


def run(graph, path, *words):
    done = subprocess.run([graph, "0", "entry", "0", "--"] + list(words) + [path], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=120)
    out = done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace")
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")
    return done.returncode, out, err


def observe(graph, path):
    code_c, out_c, err_c = run(graph, path, "check")
    code_r, out_r, err_r = run(graph, path, "run")
    answered = re.search(r"graph: run answered (\d+)", err_r + out_r)
    built = re.search(r"graph: build answered (\d+)", err_c + out_c + err_r + out_r)
    after = out_r[out_r.find("GRAPH-AFTER-BEGIN"):out_r.find("GRAPH-AFTER-END")]
    seen = re.search(r"int: seen (-?\d+)", after)
    calls = re.search(r"int: calls (-?\d+)", after)
    text = "seen " + (seen.group(1) if seen else "?") + "; calls " + (calls.group(1) if calls else "?")
    if answered:
        text += "; run " + answered.group(1)
    if built:
        text += "; build " + built.group(1)
    text += "; exit %d/%d" % (code_c, code_r)
    first_err = next((line for line in (err_c + err_r).split("\n") if line.startswith("graph:")), "")
    return text, first_err


def main():
    graph, out_dir = sys.argv[1:3]
    only = set(sys.argv[3:])
    os.makedirs(out_dir, exist_ok=True)
    for name, fn, call, want in ROWS:
        if only and name not in only:
            continue
        path = os.path.join(out_dir, name + ".lmx")
        io.open(path, "w", encoding="utf-8", newline="\n").write(PRE + DATA + FNS[fn] + MAIN % call)
        got, err = observe(graph, path)
        print("%-5s %-34s | %-44s | want: %-20s | %s" % (name, call, got, want, err[:110]))


if __name__ == "__main__":
    main()
