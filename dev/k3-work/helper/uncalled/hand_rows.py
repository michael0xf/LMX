#!/usr/bin/env python3
"""The eleven rows whose label heads several lines on kernel 214 (helper, 25 December 2026).

Each target names the group the method is written in (its nearest group above), so each
row picks one header. They are applied after the converged set of apply_all.py, in a
separate check. Usage: python hand_rows.py <tree root>.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from remove_methods import remove_methods  # noqa: E402

TARGETS = [
    ("lmx-dev/kernel-3/kernel/arrays.lm2", "copied", "block_destination_source_to_int"),  # row 11, line 564
    ("lmx-dev/kernel-3/kernel/arrays.lm2", "copied", "source_to_ref_lmx"),  # row 12, line 633
    # rows 22 (associations), 23 (reserves) and 26 (scan) stay: the translator names their callers (grow, drain)
    ("lmx-dev/kernel-3/kernel/graph_put.lm2", "null", "put_name"),  # row 34, line 501
    ("lmx-dev/kernel-3/kernel/graph_put.lm2", "null", "put_type_name"),  # row 35, line 514
    ("lmx-dev/kernel-3/kernel/graph_put.lm2", "pointer", "put_type_target_offset_name"),  # row 36, line 536
    ("lmx-dev/kernel-3/kernel/graph_put.lm2", "pointer", "put_type_target_storage_offset_name"),  # row 37, line 551
    ("lmx-dev/kernel-3/kernel/graph_put.lm2", "pointer", "put_target_offset_name"),  # row 38, line 598
    ("lmx-dev/kernel-3/kernel/graph_put.lm2", "pointer", "put_target_storage_offset_name"),  # row 39, line 612
]

if __name__ == "__main__":
    for line in remove_methods(sys.argv[1], TARGETS):
        print(line)
