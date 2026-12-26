#!/usr/bin/env python3
"""else after an L2 block, 223 (opus: «both roads refuse when the list is entered»).

An `else:` written straight after an `L2:` block has no `if:` before it. The translator's walk refuses it when the list is walked
(walk.lm2: "an else: with no if: before it is not written yet"), which is when the list is entered. The interpreter found it only where the
flow reached it at run time, so a `return:` before the `else:` let the program pass (a probe: `return: 7` then `L2:`, `else:` gives 7).

Edit I01 (interpreter.lm2, the statements of a list, at its entry): the same check as the walk, with the same words, before the statements
run. Nothing else changes: the translator already refuses at this point, and the run-time refusal of an else that has no if before it
(not written yet / not interpreted yet) stays as it is.

Usage: python3 -B dev/k3-work/mac-haiku/else223/apply_223.py KERNEL_DIR (the kernel/ folder of a copy; each old text exactly once).
"""
import sys
from pathlib import Path

EDITS = [
    ("I01", "interpreter.lm2",
     "                at :size_t 0U\n"
     "                # where `until:` closes the whole body of a method, which declares no place of its own, the body is the loop (walk.lm2 loop)\n",
     "                at :size_t 0U\n"
     "                # an else written straight after an L2 block has no if before it: refused when the list is entered, with the words of the\n"
     "                # translator's walk (walk.lm2, the cells of a method), so that both roads say the same\n"
     "                else_at :size_t 1U\n"
     "                while: else_at < length(code)\n"
     "                    if: Printer\\arena_name_word\\equals(state\\arena Names\\arena_slot\\lookup(state\\arena cells + else_at) \"else\") != 0 && Printer\\arena_place\\field(state\\arena cells + else_at - 1U) = Printer\\field\\frame && Printer\\arena_name_word\\equals(state\\arena Names\\arena_slot\\lookup(state\\arena cells + else_at - 1U) \"L2\") != 0\n"
     "                        return: Interpreter\\state_rule_to_int\\refuse(state \"an else: with no if: before it is not written yet\")\n"
     "                    else_at := else_at + 1U\n"
     "                # where `until:` closes the whole body of a method, which declares no place of its own, the body is the loop (walk.lm2 loop)\n"),
]


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    kernel = Path(sys.argv[1])
    texts = {}
    for row, name, old, new in EDITS:
        if name not in texts:
            texts[name] = (kernel / name).read_text(encoding="utf-8")
        count = texts[name].count(old)
        if count != 1:
            print(f"REFUSED {row} {name}: the old text occurs {count} times; nothing written", file=sys.stderr)
            sys.exit(2)
        texts[name] = texts[name].replace(old, new, 1)
        print(f"applied {row} to {name}")
    for name, text in texts.items():
        (kernel / name).write_text(text, encoding="utf-8")
    print(f"done: {len(EDITS)} edit over {len(texts)} file")


if __name__ == "__main__":
    main()
