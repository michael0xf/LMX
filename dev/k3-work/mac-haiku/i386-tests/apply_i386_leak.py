#!/usr/bin/env python3
"""The seventh i386 acceptance test of astra-1's note (acceptance-i386.md, the last section: the memory after repeated runs of the
interpreter), made machine-independent: interpreter_turns_hold measures the held bytes after the third turn, not after the second, on every
machine (on i386 the header of the index of names moves to a new block one turn later; from the third turn on the sum stands still). The
measure after the fortieth turn is unchanged. The expectation stays 0 on every machine.

Edits (each old text exactly once; a second run refuses; nothing written otherwise). The six machine-computed tests of apply_i386_tests.py
are not in this file, so this script applies to the base tests (18faae8e54) and to the tests with the six changes alike.
Usage: python3 -B apply_i386_leak.py TESTS_DIR
"""
import sys
from pathlib import Path

EDITS = [
    ("L01", "interpreter_turns_hold.lm2",
     "        after_two :size_t 0U\n",
     "        after_three :size_t 0U\n"),
    ("L02", "interpreter_turns_hold.lm2",
     "            if: n = 2\n                after_two := TurnsHold\\arena\\held(own)\n",
     "            # the first measure is taken after the third turn on every machine: a block may be filled to the brim by the first turns\n"
     "            if: n = 3\n                after_three := TurnsHold\\arena\\held(own)\n"),
    ("L03", "interpreter_turns_hold.lm2",
     'c.printf("bytes held: after 2 turns %llu, after 40 turns %llu\\n" (cast: (ulonglong) after_two) (cast: (ulonglong) after_all))',
     'c.printf("bytes held: after 3 turns %llu, after 40 turns %llu\\n" (cast: (ulonglong) after_three) (cast: (ulonglong) after_all))'),
    ("L04", "interpreter_turns_hold.lm2",
     "        if: after_all > after_two\n",
     "        if: after_all > after_three\n"),
]


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    tests = Path(sys.argv[1])
    texts = {}
    for row, name, old, new in EDITS:
        if name not in texts:
            texts[name] = (tests / name).read_text(encoding="utf-8")
        count = texts[name].count(old)
        if count != 1:
            print(f"REFUSED {row} {name}: the old text occurs {count} times; nothing written", file=sys.stderr)
            sys.exit(2)
        texts[name] = texts[name].replace(old, new, 1)
        print(f"applied {row} to {name}")
    for name, text in texts.items():
        (tests / name).write_text(text, encoding="utf-8")
    print(f"done: {len(EDITS)} edits over {len(texts)} file")


if __name__ == "__main__":
    main()
