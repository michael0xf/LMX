"""Compare wide-set verdicts of two runs by their observed part: the exit code, the phases and the hashes.

    python -I -B verdict_status_diff.py FIXTURE_TSV OLD_ROWS NEW_ROWS OUT.tsv

coder, 4 December 2026. A lead's reading tool. A verdict line is
`exit N | interp=.. native=.. forced=.. | interp:phase ... | interp:hash ...`; the second field is the comparison with
the expectation read by the run, the other fields are what the tool observed. Two runs of one kernel on one program
give the same observed part whatever their expectations are. Classes for every row of the table: IDENTICAL (the lines
are equal), STATUS-ONLY (equal after the second field is dropped: the expectations differ or the answer agrees with
the new one), OBSERVED-CHANGED (another field differs: exit, phase or hash -- the program or the kernel changed),
MISSING (a verdict file is absent). Writes OUT.tsv with `class relation part name old-status new-status exit phases
old-hashes new-hashes` for the rows that are not IDENTICAL.
"""
import sys
from pathlib import Path


def fields(text):
    parts = [p.strip() for p in text.strip().split("|")]
    if len(parts) < 3:
        return None
    return parts


def main():
    rest = sys.argv[1:]
    if len(rest) < 4:
        raise SystemExit(__doc__)
    table, old, new, out = Path(rest[0]), Path(rest[1]), Path(rest[2]), Path(rest[3])
    counts = {}
    lines = []
    for line in table.read_text(encoding="utf-8").splitlines():
        cells = line.split("\t")
        if len(cells) < 8:
            continue
        part, name, relation = cells[0], cells[1], cells[7]
        old_file = old / f"graph-part{part}" / "graph-rows" / f"{name}.verdict"
        new_file = new / f"graph-part{part}" / "graph-rows" / f"{name}.verdict"
        if not old_file.is_file() or not new_file.is_file():
            verdict = "MISSING"
            a, b = [], []
        else:
            a_text = old_file.read_text(encoding="utf-8").replace("\r\n", "\n").strip()
            b_text = new_file.read_text(encoding="utf-8").replace("\r\n", "\n").strip()
            a, b = fields(a_text), fields(b_text)
            if a is None or b is None:
                verdict = "MISSING"
            elif a_text == b_text:
                verdict = "IDENTICAL"
            elif a[0] == b[0] and a[2:] == b[2:]:
                verdict = "STATUS-ONLY"
            else:
                verdict = "OBSERVED-CHANGED"
        counts[(relation, verdict)] = counts.get((relation, verdict), 0) + 1
        if verdict != "IDENTICAL":
            lines.append("\t".join([
                verdict, relation, part, name,
                a[1] if a else "-", b[1] if b else "-",
                f"{a[0] if a else '-'} -> {b[0] if b else '-'}",
                "same" if (a and b and a[2:] == b[2:]) else "changed",
                a[3] if a and len(a) > 3 else "", b[3] if b and len(b) > 3 else ""]))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("rows by relation and class:")
    for key in sorted(counts):
        print(f"  {key[0]:17} {key[1]:16} {counts[key]}")
    print(f"wrote {out} ({len(lines)} rows not identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
