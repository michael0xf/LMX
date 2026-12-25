#!/usr/bin/env python3
"""Component builder: remove 5 method(s) that no reference reaches (kernel 94b9d978d, helper 25 December 2026).

Usage: python apply.py <tree root>. Each method is found by its header line; a label that
heads two or more lines, or none, stops the run (see remove_methods.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from remove_methods import remove_methods

TARGETS = [
    ("lmx-dev/kernel-3/kernel/builder.lm2", "arena_head_status_to_int"),
    ("lmx-dev/kernel-3/kernel/builder.lm2", "put"),
    ("lmx-dev/kernel-3/kernel/builder.lm2", "arena_head_status_template_to_ref_lmx"),
    ("lmx-dev/kernel-3/kernel/builder.lm2", "plain"),
    ("lmx-dev/kernel-3/kernel/builder.lm2", "arena_square_to_int"),
]

if __name__ == "__main__":
    for line in remove_methods(sys.argv[1], TARGETS):
        print(line)
