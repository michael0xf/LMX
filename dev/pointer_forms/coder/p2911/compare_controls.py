"""Compare two RESULTS.md tables of the declaration controls (dev/pointer_forms/sonnet/controls/run_controls.py).

    python -I -B dev/pointer_forms/coder/p2911/compare_controls.py OLD_RESULTS.md NEW_RESULTS.md

coder, 4 December 2026: a lead's reading tool for the takeover after Codex. It names the controls that were as expected
on the old build and differ on the new one (REGRESSED), those that differed and are as expected now (REPAIRED), the
rows only one table holds, and the differences whose observed answer changed. Read-only.
"""
import sys
from pathlib import Path


def rows(path):
    result = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5 or not cells[0][:1].isalpha() or cells[0] == "program":
            continue
        program, form, expected, actual, verdict = cells
        result[program] = (form.strip("`"), expected, actual, verdict.strip("*") == "ok")
    return result


def main():
    old, new = (rows(sys.argv[1]), rows(sys.argv[2]))
    regressed = sorted(name for name in new if name in old and old[name][3] and not new[name][3])
    repaired = sorted(name for name in new if name in old and not old[name][3] and new[name][3])
    only_old = sorted(set(old) - set(new))
    only_new = sorted(set(new) - set(old))
    both_bad = sorted(name for name in new if name in old and not old[name][3] and not new[name][3])
    moved = [name for name in both_bad if old[name][2] != new[name][2]]
    print("old: %d rows, %d as expected | new: %d rows, %d as expected" % (
        len(old), sum(1 for row in old.values() if row[3]), len(new), sum(1 for row in new.values() if row[3])))
    print("REGRESSED (as expected before, differs now): %d" % len(regressed))
    for name in regressed:
        print("  %-34s %-44s expected %-22s old %-22s new %s" % (name, old[name][0], old[name][1], old[name][2], new[name][2]))
    print("REPAIRED (differed before, as expected now): %d" % len(repaired))
    for name in repaired:
        print("  %-34s %-44s expected %-22s old %-22s new %s" % (name, old[name][0], old[name][1], old[name][2], new[name][2]))
    print("ONLY OLD: %s" % ", ".join(only_old))
    print("ONLY NEW: %s" % ", ".join(only_new))
    print("DIFFER ON BOTH BUILDS: %d (the observed answer changed on %d)" % (len(both_bad), len(moved)))
    for name in moved:
        print("  %-34s old %-24s new %s" % (name, old[name][2], new[name][2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
