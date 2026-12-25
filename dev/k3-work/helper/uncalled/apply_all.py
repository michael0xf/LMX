#!/usr/bin/env python3
"""Apply the removals of every component to one tree, in one run (helper, 25 December 2026).

Usage: python apply_all.py <tree root> [file|label ...]
Each argument after the tree names a removal to leave out ("admission.lm2|step" puts that
method back): the generations check names a method, and the method is put back this way.
The components are read from components/*/apply.py; nothing is listed twice.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from remove_methods import remove_methods  # noqa: E402


def load_targets():
    targets = []
    for apply_file in sorted((HERE / "components").glob("*/apply.py")):
        spec = importlib.util.spec_from_file_location(apply_file.parent.name, apply_file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        targets.extend(module.TARGETS)
    return targets


if __name__ == "__main__":
    tree = sys.argv[1]
    skipped = set(sys.argv[2:])
    kept_out = []
    chosen = []
    for rel, label in load_targets():
        if f"{Path(rel).name}|{label}" in skipped:
            kept_out.append(f"{rel}|{label}")
        else:
            chosen.append((rel, label))
    for line in remove_methods(tree, chosen):
        print(line)
    print(f"removed: {len(chosen)}  left out: {len(kept_out)} {' '.join(kept_out)}")
