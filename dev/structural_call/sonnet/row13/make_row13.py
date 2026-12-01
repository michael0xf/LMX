"""Row 13 and 14 probes whose Pair has two fields that fit [args, code] (OPUS-SONNET-S0-ROW13-20261129-15)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def write(name, lines):
    text = "\n".join(lines) + "\n"
    assert not [c for c in text if ord(c) < 32 and c != "\n"], name
    (HERE / name).write_text(text, encoding="utf-8", newline="\n")


COUNTER = ["Counter:", "    int: a 0", "    int: b 0", "end: Counter"]
PAIR = [r"@: Pair ((int: x 2); (Counter\a := 1))"]
write("d_row13d.lm2", ["# row 13: Pair has two written groups: call(Pair) is ambiguous before effects, Counter a 0."]
      + COUNTER + PAIR + ["Main:", "    call(Pair)", r"    Counter\b := 1"])
write("d_row14d.lm2", ["# row 14: call(code := Pair) runs Pair without E: Counter a 1, b 1."]
      + COUNTER + PAIR + ["Main:", "    call(code := Pair)", r"    Counter\b := 1"])
write("d_group.lm2", ["# row 13 with the group written in the call: ambiguous before effects, Counter a 0."]
      + COUNTER + ["Main:", r"    call(((int: x 2); (Counter\a := 1)))", r"    Counter\b := 1"])
print(sorted(p.name for p in HERE.glob("*.lm2")))
