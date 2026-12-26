#!/usr/bin/env python3
"""R10 (opus's decision): the one cleaning at the end of the run method of interpreter.lm2, over kernel 220 with apply_leaks.py laid.

At the end of arena_group_method_arguments_result_rule_to_int the pairs that state_code_slot_to_ref_ref\\kept made (a cell and a frame each,
read only through state\\codes of this run), the array of the codes, the cells that bound keeps, and the value of supplied are freed, before
the state itself. The method has no other return after the state is made (the return at its start comes before it), so every way out meets
this cleaning: the refusal and the failure too.

The old text must occur once; a refusal writes nothing.
Usage: python3 -B dev/k3-work/mac-haiku/leak222/apply_r10.py KERNEL_DIR   (the kernel/ folder of a copy, the one that holds interpreter.lm2)
"""
import sys
from pathlib import Path

OLD = r"""                if: arena\interpreted = 1
                    arena\system_end := state\system_end
                Memory\address\free(state\structured)
                Memory\address\free(state)
"""

NEW = r"""                if: arena\interpreted = 1
                    arena\system_end := state\system_end
                Memory\address\free(state\structured)
                # the one cleaning of every way out of the run (the only return after the state is made is the one below): the pairs that
                # kept made (each a cell and a frame, read only through state\codes of this run), the array of the codes, the cells that bound
                # keeps, and the value of supplied
                pieces :size_t 0U
                while: pieces < state\codes_count
                    Memory\address\free(state\codes[pieces])
                    pieces := pieces + 1U
                Memory\address\free(state\codes)
                Memory\address\free(state\bound_cells)
                Memory\address\free(state\supplied)
                Memory\address\free(state)
"""


def main():
    if len(sys.argv) != 2:
        print("usage: apply_r10.py KERNEL_DIR (the kernel/ folder of a copy)", file=sys.stderr)
        sys.exit(2)
    path = Path(sys.argv[1]) / "interpreter.lm2"
    text = path.read_text(encoding="utf-8")
    count = text.count(OLD)
    if count != 1:
        print(f"REFUSED: the old text occurs {count} times in {path}; nothing written", file=sys.stderr)
        sys.exit(2)
    path.write_text(text.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"applied R10 to {path}")


if __name__ == "__main__":
    main()
