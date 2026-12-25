#!/usr/bin/env python3
"""Component operand: remove 4 method(s) that no reference reaches (kernel 94b9d978d, helper 25 December 2026).

Usage: python apply.py <tree root>. Each method is found by its header line; a label that
heads two or more lines, or none, stops the run (see remove_methods.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from remove_methods import remove_methods

TARGETS = [
    ("lmx-dev/kernel-3/kernel/operand.lm2", "arena_slot_to_lmx"),
    ("lmx-dev/kernel-3/kernel/operand.lm2", "arena_data_name_to_int"),
    ("lmx-dev/kernel-3/kernel/operand.lm2", "row_to_int"),
    ("lmx-dev/kernel-3/kernel/operand.lm2", "usage"),
]

if __name__ == "__main__":
    for line in remove_methods(sys.argv[1], TARGETS):
        print(line)
