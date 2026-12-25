#!/usr/bin/env python3
"""Component process_deadline: remove 2 method(s) that no reference reaches (kernel 94b9d978d, helper 25 December 2026).

Usage: python apply.py <tree root>. Each method is found by its header line; a label that
heads two or more lines, or none, stops the run (see remove_methods.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from remove_methods import remove_methods

TARGETS = [
    ("lmx-dev/kernel-3/kernel/process_deadline.lm2", "expire"),
    ("lmx-dev/kernel-3/kernel/process_deadline.lm2", "watch"),
]

if __name__ == "__main__":
    for line in remove_methods(sys.argv[1], TARGETS):
        print(line)
