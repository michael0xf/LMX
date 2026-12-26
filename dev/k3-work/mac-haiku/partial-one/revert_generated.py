#!/usr/bin/env python3
"""revert_generated.py: returns a file to its committed (HEAD) text when the only difference is my round-to-square change at the places of
`one`, and writes nothing else. Used for the generated files whose generators cannot yet be run with a check, so that they never hold a
direct edit out of step with their generator. Usage: revert_generated.py FILE... (paths from the root of the checkout)."""
import subprocess
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from partial_one import one_brackets  # noqa: E402

for f in sys.argv[1:]:
    head = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True, encoding="utf-8").stdout
    work = open(f, encoding="utf-8", newline="").read()
    if head == work:
        print(f"same as HEAD: {f}")
        continue
    if len(head) != len(work):
        print(f"KEEP (not only brackets; length differs): {f}")
        continue
    expected = {p for a, b in one_brackets(head) for p in (a, b)}
    differ = {i for i in range(len(head)) if head[i] != work[i]}
    if differ != expected:
        print(f"KEEP (differs beyond my brackets): {f}")
        continue
    subprocess.run(["git", "checkout", "--", f], check=True)
    print(f"reverted: {f}")
