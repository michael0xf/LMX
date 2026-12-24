#!/usr/bin/env python3
"""changes_vs.py (mac-haiku, 24 December 2026): the counts of one column of examples' programs by cell kind, and the programs whose cell
changed against an older column. The cells and their kinds are read by dev/k3-work/examples/programs_by_kernel.py itself (its read_run and
kind), so the counts agree with the table. A cell is VALUE, a refusal with its code (11, 15), another outcome (other: TCC, crash, hang), or
blank (the program did not run). The run outputs carry no values, so a change of a number is not visible here: only a change of kind is.

    python3 -B dev/k3-work/mac-haiku/examples-batch/changes_vs.py OLD_RUN_OUT NEW_RUN_OUT
"""
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "dev/k3-work/examples"))
import programs_by_kernel as pbk  # noqa: E402  (its reader and its kinds, not a copy)


def column(path):
    """The kernel tag (the folder name examples-<tag>), the seed commit in the run's header, and the cells."""
    path = pathlib.Path(path)
    commit, cells = pbk.read_run(path)
    if commit is None and not cells:
        sys.exit(f"no run output at {path}")
    tag = path.parent.name.replace("examples-", "", 1)
    return tag, commit, cells


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    old_tag, old_commit, old = column(sys.argv[1])
    new_tag, new_commit, new = column(sys.argv[2])
    programs = sorted(set(old) | set(new))
    kinds = Counter(pbk.kind(new.get(p, "")) for p in programs)
    value = kinds["VALUE"]
    refused = kinds["11"] + kinds["15"] + kinds["other"]
    print(f"column {new_tag} (run header: {new_commit}): programs {len(programs)}; value {value}; refused {refused} "
          f"(11: {kinds['11']}, 15: {kinds['15']}, other: {kinds['other']}); blank {kinds['blank']}")
    changed = [p for p in programs if pbk.kind(old.get(p, "")) != pbk.kind(new.get(p, ""))]
    groups = {}
    for p in changed:
        key = f"{pbk.kind(old.get(p, ''))} -> {pbk.kind(new.get(p, ''))}"
        groups.setdefault(key, []).append(p)
    print(f"changed against column {old_tag} (run header: {old_commit}): {len(changed)} programs")
    for key in sorted(groups):
        print(f"  {key}: {len(groups[key])}")
        for p in groups[key]:
            print(f"    {p}: {old.get(p, '')[:60]!r} -> {new.get(p, '')[:90]!r}")


if __name__ == "__main__":
    main()
