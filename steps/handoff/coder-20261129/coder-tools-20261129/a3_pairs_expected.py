# Working tool of coder for the slice P0/MIX A3: the EXPECTED output of the paired control (p1-01/p0mix_py_pairs.py) of
# the candidate, derived from the base's output BEFORE the candidate ran.
#   - a pair the base reads alike: the line stands;
#   - a pair the base reads apart (GAP, or the two forms of a dot tail): the py form becomes the c form with `py.` in
#     place of `c.` -- that is the demand of the slice;
#   - the empty tail (h21 to h26): both forms refused by one message at the place after the prefix; the column of the
#     py form is one further (its prefix is one byte longer). The accepted c reading of the base is the measured
#     deviation: it stays recorded in the base's output.
#   - the alone forms stand, but `py.c.f(1)`, which becomes the head with every dot.
#   python -I a3_pairs_expected.py BASE_OUT EXPECTED_OUT
import io
import sys

MESSAGE = "surface head without a name after its prefix"
EMPTY = {"h10": (1, 6), "h21": (1, 6), "h22": (1, 6), "h23": (1, 6), "h24": (1, 7), "h25": (1, 3), "h26": (1, 6)}
ALIKE = ("h01", "h02", "h03", "h04", "h05", "h06", "h07", "h08", "h09", "h11", "h12", "h13", "h14", "h15", "h17",
         "h18", "h19", "h20")


def with_py(c_text):
    """The tree text of the py form as the control prints it: the control cuts a text at 150 signs, and every `py.` is
    one sign longer than the `c.` it replaces, so of a cut text the last signs are found back from the cut."""
    if len(c_text) < 150:
        return c_text.replace("c.", "py.")
    kept = 150
    while kept + c_text[:kept].count("c.") > 150:
        kept -= 1
    text = c_text[:kept].replace("c.", "py.")
    rest = 150 - len(text)
    if rest:
        if not c_text[kept:].startswith("c."):
            raise SystemExit("a cut text the rule does not cover: " + c_text[-20:])
        text += "py."[:rest]
    return text


def main():
    base_path, out_path = sys.argv[1:3]
    lines = [line.rstrip("\n") for line in io.open(base_path, encoding="utf-8").read().split("\n") if line.strip()]
    out = []
    pairs = 0
    for line in lines:
        if line.startswith("PAIR   ") or line.startswith("GAP    ") or line.startswith("DIFFER "):
            head, rest = line.split(" | c: ", 1)
            name = head.split()[1]
            key = name.split("_")[0]
            c_text, py_text = rest.split(" | py: ", 1)
            if key in ALIKE:
                expected = "PAIR    %s | c: %s | py: %s" % (name, c_text, with_py(c_text))
            elif key in EMPTY:
                row, column = EMPTY[key]
                expected = "PAIR    %s | c: REFUSED %d:%d: %s | py: REFUSED %d:%d: %s" % (
                    name, row, column, MESSAGE, row, column + 1, MESSAGE)
            else:
                if not line.startswith("PAIR   ") or c_text.replace("c.", "py.") != py_text and key != "h16":
                    raise SystemExit("a pair without a rule: " + line)
                expected = line
            pairs += 1
            out.append(expected)
        elif line.startswith("ALONE  s04_c_inside_py "):
            out.append('ALONE  s04_c_inside_py | `x: py.c.f(1)` | frame head="x" body=structure fields=1 ; '
                       'frame head="py.c.f" body=structure fields=1 ; atom "1"')
        elif line.startswith("ALONE  "):
            out.append(line)
        elif line.startswith("pairs with one reading today: "):
            out.append("pairs with one reading today: %d of %d; every pair is the demand of the candidate of A3" % (pairs, pairs))
        else:
            raise SystemExit("a line without a rule: " + line)
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(out) + "\n")
    print("expected lines %d | pairs %d" % (len(out), pairs))
    for line in out:
        if line.startswith("PAIR    h2") or line.startswith("PAIR    h1") or "s04" in line:
            print("  " + line[:230])


if __name__ == "__main__":
    main()
