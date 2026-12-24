#!/usr/bin/env python3
"""make_level_wide.py (helper, 24 December 2026): writes level_wide.lm2, the case that Fifth asked for (her folder
dev/k3-work/fifth/level-wide: the interpreter's places kept their level in a byte, and a block nested deeper than 250 was refused).

usage: make_level_wide.py N STEP OUT
  N     the number of blocks, each nested in the one before it; each declares one local `a<k> :int <k>` and is left after the innermost
        block has read them all. The innermost block adds the locals into `total` in chunks of 16 and returns it.
  STEP  the indentation of one level (the text is indented, so its size grows with N squared).
The method's text is one string, read by the helper `one`, which is copied from tests/interpreter_check.lm2 (the groups
text_value_rule_to_int and arena_structure_word_to_ref_lmx), renamed to LevelWide. The expected value is N(N+1)/2.
"""
import sys
from pathlib import Path

SRC = Path("C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/tests/interpreter_check.lm2")


def main():
    n, step, out = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
    lines = [(8, "total :int 0")]
    for k in range(1, n + 1):
        lines.append((8 + (k - 1) * step, "if: 1"))
        lines.append((8 + k * step, f"a{k} :int {k}"))
    inner = 8 + n * step
    for start in range(1, n + 1, 16):
        chunk = range(start, min(start + 16, n + 1))
        lines.append((inner, "total += " + " + ".join(f"a{k}" for k in chunk)))
    # the method's own last statement is the return (the interpreter refuses a method that ends without one): at the method's level,
    # after the nesting; the locals are read inside the innermost block, where they are seen
    lines.append((8, "return: total"))
    # the first line's 8 columns are the helper's `middle` (it ends with `run:` and 8 spaces), so the string begins at column 8; every
    # later line carries its whole indentation, the absolute column of the method's text (the top statements stand at 8)
    text = lines[0][1]
    for col, line in lines[1:]:
        text += "\n" + " " * col + line
    literal = text.replace("\n", "\\n")
    expected = n * (n + 1) // 2

    src = SRC.read_text(encoding="utf-8").splitlines()

    def block(start_marker, end_test):
        # the groups are found by their names, not by line numbers (the file changes under this script)
        start = next(i for i, line in enumerate(src) if line == start_marker)
        end = next(i for i in range(start + 1, len(src)) if end_test(src[i]))
        return src[start:end + 1] if src[end] == "    ---" else src[start:end]

    helper = block("    text_value_rule_to_int:", lambda line: line == "    ---")
    helper += block("    arena_structure_word_to_ref_lmx:", lambda line: line.startswith("end:"))
    helper = [line.replace("InterpreterCheck", "LevelWide") for line in helper]
    head = [
        'include: "<stddef.h>"',
        "",
        f"# The level-wide case (helper, 24 December 2026; for Fifth's mend of the places' levels): one method of the interpreter with {n} blocks",
        "# nested one in another, each declaring one local, read in the innermost block after the nesting; the text is read into a graph of its own,",
        f"# run by the interpreter and compared with the sum of the locals, {expected}. Written by make_level_wide.py {n} {step}.",
        "LevelWide:",
        "    import: @layout",
        "    return: int",
        "    run:",
        "        failed :int 0",
        f'        failed := failed + LevelWide\\text_value_rule_to_int\\one("{literal}" {expected} 0 "" 0 0)',
        '        Platform\\text_code\\line("level wide: failed " failed)',
        "        if: failed != 0",
        "            return: 1",
        "        return: 0",
    ]
    out.write_text("\n".join(head + helper + ["end: LevelWide", ""]), encoding="utf-8")
    print(f"wrote {out}: {n} blocks, step {step}, the text {len(text)} characters, expected {expected}")


if __name__ == "__main__":
    main()
