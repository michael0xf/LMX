"""Four probes of the paired control of d3 (the requirement written at the point of use): the path call `D\\C()` and
the two-operand call `call(D; C)`, each with the compatible pair (D declares int: x 0) and the reference pair (D
declares @: x 0). Written into OUT with empty expected files.

    python d3_pair_probes.py OUT
"""
import io
import sys

HEAD_OK = r"""# The requirement written at the point of use (the book, assignment and declaration sites): a reached declaration of
# an existing place keeps the type check, the evaluation of its right side and the assignment. C is an ordinary
# Structure nested in D. D declares int: x 0; the body first writes the observable marker entered := 1, then
# `int: x tick()`. The pair is compatible: entered 1, tick 1, x 7.
(
    Observed:
        int: entered 0
        int: x 0
        int: ticks 0
)
int: ticks 0
fn: tick () int
    node\ticks := node\ticks + 1
    return: 7
"""

HEAD_REF = r"""# The requirement written at the point of use (the book, assignment and declaration sites): a reached declaration of
# an existing place keeps the type check before its right side is evaluated. C is an ordinary Structure nested in D.
# D declares the reference place @: x 0; the body first writes the observable marker entered := 1, then
# `int: x tick()`. The written requirement int does not hold of the place, so the right side is not reached:
# entered 1, tick 0, x keeps its value.
(
    Observed:
        int: entered 0
        int: x 0
        int: ticks 0
)
int: ticks 0
fn: tick () int
    node\ticks := node\ticks + 1
    return: 7
"""

BODY_OK = r"""sub: main () (
    D:
        int: entered 0
        int: x 0
        C:
            entered := 1
            int: x tick()
)
"""

BODY_REF = r"""sub: main () (
    D:
        int: entered 0
        @: x 0
        C:
            entered := 1
            int: x tick()
)
"""

TAIL = r"""main()
int: entered main\data\D\entered
int: x main\data\D\x

sub: observe ()
    @: shared node[0]
    shared\Observed\entered := node\entered
    shared\Observed\x := node\x
    shared\Observed\ticks := ticks
observe()
"""

ROWS = [
    ("p1_path_ok", HEAD_OK, BODY_OK, "    D\\C()\n"),
    ("p2_path_refused", HEAD_REF, BODY_REF, "    D\\C()\n"),
    ("p3_call_ok", HEAD_OK, BODY_OK, "    call(D; C)\n"),
    ("p4_call_refused", HEAD_REF, BODY_REF, "    call(D; C)\n"),
]


def main():
    out = sys.argv[1]
    for name, head, body, launch in ROWS:
        with io.open("%s/%s.lm3" % (out, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(head + body + launch + TAIL)
        open("%s/%s.expected" % (out, name), "wb").write(b"")
    print("written " + " ".join(row[0] for row in ROWS))


if __name__ == "__main__":
    main()
