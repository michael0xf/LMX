"""Probes of the paired control of d3 with explicit writes for the observables (a bare-name assignment to an input
place of the called Structure writes the activation's local place, not the graph: the book, assignment and declaration
sites). `data\\entered := 1` is the marker; `int: x tick()` is the requirement at the point of use; `data\\x := x`
carries the local's value into the data.

    python d3_pair_probes2.py OUT
"""
import io
import sys

BS = chr(92)
HEAD = ("# The requirement written at the point of use (the book, assignment and declaration sites): a reached declaration of\n"
        "# an existing place keeps the type check, the evaluation of its right side and the assignment. C is an ordinary\n"
        "# Structure nested in D and is launched over D. D declares {x}; the body first writes the observable marker\n"
        "# data{bs}entered := 1, then `int: x tick()`, then carries the local's value into the data.\n")
ROOT = ("int: ticks 0\nfn: tick () int\n    node{bs}ticks := node{bs}ticks + 1\n    return: 7\n"
        "@: D (\n    int: entered 0\n    {x}\n    C(data{bs}entered := 1; int: x tick(); data{bs}x := x)\n)\nD{bs}C()\n")
MAIN = ("int: ticks 0\nfn: tick () int\n    node{bs}ticks := node{bs}ticks + 1\n    return: 7\n"
        "sub: main () (\n    D:\n        int: entered 0\n        {x}\n        C:\n            data{bs}entered := 1\n"
        "            int: x tick()\n            data{bs}x := x\n)\n    call(D; D{bs}C)\nmain()\n")


def main():
    out = sys.argv[1]
    rows = [
        ("p9_root_ok", HEAD.format(x="int: x 0", bs=BS) + ROOT.format(x="int: x 0", bs=BS)),
        ("p10_root_refused", HEAD.format(x="the reference place @: x 0", bs=BS) + ROOT.format(x="@: x 0", bs=BS)),
        ("p11_main_ok", HEAD.format(x="int: x 0", bs=BS) + MAIN.format(x="int: x 0", bs=BS)),
        ("p12_main_refused", HEAD.format(x="the reference place @: x 0", bs=BS) + MAIN.format(x="@: x 0", bs=BS)),
    ]
    for name, text in rows:
        with io.open("%s/%s.lm3" % (out, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        open("%s/%s.expected" % (out, name), "wb").write(b"")
    print("written " + " ".join(row[0] for row in rows))


if __name__ == "__main__":
    main()
