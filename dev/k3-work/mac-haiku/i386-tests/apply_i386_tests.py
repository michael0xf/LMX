#!/usr/bin/env python3
"""The six acceptance tests of astra-1's i386 note (dev/k3-work/astra-1/machines/acceptance-i386.md), made machine-computed: every
expectation is taken from the machine (sizeof of the TYPE on the machine that runs it), never a second number chosen by an `if` for i386.

  T1 sizeof_pointed     the sizeof of a pointer to an Array is the sizeof of a pointer: the test returns the difference (0 on every machine)
  T2 interpreter_sizeof the case of sizeof(n) with n :size_t expects sizeof(size_t), not 8ULL
  T3 interpreter_check  the size sum expects its own formula on the machine (sizeof(int) + sizeof(@)*100 + sizeof(size_t)*10000 + sizeof(@@int)*1000000)
  T4 memory             the open block is filled by the existing method fill before the checkpoint's mark (refusal 21), so the mark stands on a full block
  T5 ownership          the room steps by sizeof(@) (13 allocations need 13*sizeof(@) bytes: 13 refusals on each machine, as the test wants at least 8)
  T6 stack_left         the stack below 20 levels grows by at least one return address per level: 20U * sizeof(@) (the language promises the call
                        stack, not the size of a frame; a [512]char local is a pointer in the generated C)

The acceptance row of sizeof_pointed changes its expected exit from 8 to 0 (ACCEPTANCE-I386-ROWS.tsv). Usage: python3 -B apply_i386_tests.py TESTS_DIR
(the tests/ folder of a copy of 18faae8e54; each old text exactly once, nothing written otherwise).
"""
import sys
from pathlib import Path

EDITS = [
    ("T1", "sizeof_pointed.lm2",
     "        return: (cast: (int) sizeof(pointed))",
     "        return: (cast: (int) (sizeof(pointed) - sizeof(@)))"),
    ("T2", "interpreter_sizeof.lm2",
     'return: sizeof(n)\\n" 8ULL) = 0',
     'return: sizeof(n)\\n" (cast: (ulonglong) sizeof(size_t))) = 0'),
    ("T3", "interpreter_check.lm2",
     '"return: (cast: (int) (sizeof(int) + sizeof(@) * 100 + sizeof(size_t) * 10000 + sizeof(@@int) * 1000000))" 8080804 0 "" 0 0)',
     '"return: (cast: (int) (sizeof(int) + sizeof(@) * 100 + sizeof(size_t) * 10000 + sizeof(@@int) * 1000000))" (cast: (int) (sizeof(int) + sizeof(@) * 100 + sizeof(size_t) * 10000 + sizeof(@@int) * 1000000)) 0 "" 0 0)'),
    ("T4", "memory.lm2",
     "        checkpoint:\n            point :@KernelLmx Checkpoint\\scratch_arena\\mark(scratch arena)\n",
     "        checkpoint:\n"
     "            # the open block is filled by the method fill before the mark, so that the mark stands where the block is full on every machine\n"
     "            if: arena_to_size_t\\fill(arena) != 0U\n"
     "                return: 21\n"
     "            point :@KernelLmx Checkpoint\\scratch_arena\\mark(scratch arena)\n"),
    ("T5", "ownership.lm2",
     "                    room += 8U\n",
     "                    room += sizeof(@)\n"),
    ("T6", "stack_left.lm2",
     "            if: top - low < 1000U\n",
     "            # the language promises that the call stack is used, not how much: one return address a level is the least a machine can do\n"
     "            if: top - low < 20U * sizeof(@)\n"),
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
    print(f"done: {len(EDITS)} edits over {len(texts)} files")


if __name__ == "__main__":
    main()
