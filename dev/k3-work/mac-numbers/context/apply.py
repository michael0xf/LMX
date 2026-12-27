#!/usr/bin/env python3
# `quantize` and `round` of a decimal (opus, 27 December; PROPOSAL.md): the rounding is named by the method and the exponent is taken from `like`, a value; no context object, no state.
# The library, and the interpreter's list of the methods it calls natively.   python3 -B apply.py TREE   (number.lm2, interpreter_numbers.lm2)
import pathlib, re, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
N = tree / "lmx-dev/libraries/number/number.lm2"

t = N.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")


def method(name, mode):
    lines = ["        %s:" % name, "            set :c.decContext sys.c\\zero(c.decContext)", "            c.decContextDefault(@set c.DEC_INIT_DECQUAD)"]
    if mode:
        lines.append("            c.decContextSetRounding(@set c.%s)" % mode)
    lines += ["            made :decimal",
              "            c.decQuadQuantize((cast: (@c.decQuad) @made) (cast: (@c.decQuad) @value) (cast: (@c.decQuad) @like) @set)",
              "            return: made"]
    return "\n".join(lines) + "\n"


groups = ("    # `value` rounded to the exponent of `like` (the General Decimal Arithmetic `quantize`): by the profile's rounding, half even, or by the rounding its method is named by. A result that\n"
          "    # does not fit 34 digits, a NaN and one infinity alone give NaN\n"
          "    quantize:\n        value :decimal\n        like :decimal\n        return: decimal\n" + method("run", "")
          + "    round:\n        value :decimal\n        like :decimal\n        return: decimal\n"
          + "".join(method(name, mode) for name, mode in (("half_even", "DEC_ROUND_HALF_EVEN"), ("half_up", "DEC_ROUND_HALF_UP"), ("down", "DEC_ROUND_DOWN"),
                                                          ("up", "DEC_ROUND_UP"), ("floor", "DEC_ROUND_FLOOR"), ("ceiling", "DEC_ROUND_CEILING"))))
anchor = "            c.decQuadCopyNegate((cast: (@c.decQuad) @made) (cast: (@c.decQuad) @value))\n            return: made\n"
assert t.count(anchor) == 1
t = t.replace(anchor, anchor + groups)
N.write_bytes(t.replace("\n", ends).encode("utf-8"))

# the interpreter calls a method of a library natively where the product holds it: its list of the methods of decimal takes these seven
K = tree / "lmx-dev/kernel-3/kernel/interpreter_numbers.lm2"
data = K.read_bytes().decode("utf-8")
line = re.search(r'pairs :\[\]@char \["left_right_to_decimal" "add"[^\n]*?"value_to_decimal" "negate"[^\n\]]*\]', data)
assert line
data = data[:line.end() - 1] + ' "quantize" "run" "round" "half_even" "round" "half_up" "round" "down" "round" "up" "round" "floor" "round" "ceiling"]' + data[line.end():]
count = re.search(r'kept\(state root "number\\\\decimal" \(cast: \(@@\) @pairs\[0\]\) (\d+)U\)', data)
assert count
data = data[:count.start(1)] + str(int(count.group(1)) + 14) + data[count.end(1):]
K.write_bytes(data.encode("utf-8"))

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: quantize and round of a decimal")
