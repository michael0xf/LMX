#!/usr/bin/env python3
"""make_rows.py: the three rows of width part two, written into rows/ (run from anywhere).
  width_required_33  : 33 inputs; the 33rd is `required` and the call leaves it out: the program stops with 16 at the `required` line
                       (the bit of input 32 is in the mask; on a 32-bit machine it was lost, and the program returned 32)
  width_required_65  : 65 inputs; the 65th is `required` and left out: refused by words, as a computed input past the 64th is
                       (the translator's refusal, not a run)
  width_computed_40  : 40 inputs; the 40th is declared as a value computed from the first (`a0 + 1`) and left out: the call gives
                       it the computed value 6 (the bit past the thirty-second is in the mask)
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent / "rows"
HERE.mkdir(exist_ok=True)


def fields(count, computed_last=False):
    lines = []
    for i in range(count):
        if computed_last and i == count - 1:
            lines.append(f"    a{i} :int a0 + 1")
        else:
            lines.append(f"    a{i} :int {i}")
    return lines


def program(name, count, method_body, actuals, comment, computed_last=False):
    text = [f"# {comment}", "Many:"]
    text += fields(count, computed_last)
    text += ["    return: int", "    m:"] + method_body
    text += [f"Probe{name}:", "    import: @layout", "    return: int", "    run:",
             f"        return: Many\\m({actuals})", ""]
    return "\n".join(text)


n = 33
req33 = program(
    "33", n,
    ["        required: a32", "        return: a32"],
    ", ".join(str(i) for i in range(32)),
    "33 inputs; a32 is required and left out by the call: the program stops with 16 at the required line (exit 16)")
(HERE / "width_required_33.lm2").write_text(req33, encoding="utf-8")

n = 65
req65 = program(
    "65", n,
    ["        required: a64", "        return: a64"],
    ", ".join(str(i) for i in range(64)),
    "65 inputs; a64 (the 65th) is required and left out: refused by words, past the sixty-fourth")
(HERE / "width_required_65.lm2").write_text(req65, encoding="utf-8")

n = 40
comp40 = program(
    "40", n,
    ["        return: a39"],
    "5, " + ", ".join(str(i) for i in range(1, 39)),
    "40 inputs; a39 is declared as a0 + 1 and left out by the call: its computed value is 5 + 1 = 6 (exit 6)",
    computed_last=True)
(HERE / "width_computed_40.lm2").write_text(comp40, encoding="utf-8")
print("rows written:", sorted(p.name for p in HERE.glob("width_*.lm2")))
