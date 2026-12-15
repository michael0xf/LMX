"""Count the green rows of wide-set runs and, for two runs, name the rows that changed colour.

    python -I -B green_count.py ROWS_DIR [ROWS_DIR ...]

coder, 4 December 2026. A lead's reading tool. ROWS_DIR holds `graph-part{1..4}/graph-rows/<name>.verdict` (the
receipts of run_lw_parts.sh, copied from the build machine). A row is green when its three modes are PASS
(`exit N | interp=PASS native=PASS forced=PASS | ...`, the reading of verdict_join.py). For every directory the
counts are printed; for each following directory against the first one: GAINED (red -> green), LOST (green -> red),
the names. Exit 1 when a row is LOST.
"""
import sys
from pathlib import Path

MODES = ("interp", "native", "forced")


def read(rows_dir):
    result = {}
    for part in (1, 2, 3, 4):
        folder = rows_dir / f"graph-part{part}" / "graph-rows"
        if not folder.is_dir():
            continue
        for verdict in folder.glob("*.verdict"):
            parts = [p.strip() for p in verdict.read_text(encoding="utf-8", errors="replace").split("|")]
            status = parts[1].split() if len(parts) > 1 else []
            result[verdict.stem] = all(f"{mode}=PASS" in status for mode in MODES)
    return result


def main():
    dirs = sys.argv[1:]
    if not dirs:
        raise SystemExit(__doc__)
    base = read(Path(dirs[0]))
    print(f"{dirs[0]}: rows {len(base)}, green {sum(base.values())}, red {len(base) - sum(base.values())}")
    lost_total = 0
    for name in dirs[1:]:
        other = read(Path(name))
        print(f"{name}: rows {len(other)}, green {sum(other.values())}, red {len(other) - sum(other.values())}")
        gained = sorted(n for n in other if other[n] and n in base and not base[n])
        lost = sorted(n for n in other if not other[n] and n in base and base[n])
        only_here = sorted(n for n in other if n not in base)
        only_base = sorted(n for n in base if n not in other)
        print(f"  against {dirs[0]}: GAINED {len(gained)}, LOST {len(lost)}, new names {len(only_here)}, absent names {len(only_base)}")
        for n in gained:
            print(f"    GAINED {n}")
        for n in lost:
            print(f"    LOST   {n}")
        for n in only_here:
            print(f"    NEW    {n}")
        for n in only_base:
            print(f"    ABSENT {n}")
        lost_total += len(lost)
    return 1 if lost_total else 0


if __name__ == "__main__":
    raise SystemExit(main())
