"""Compare wide-set verdicts of two runs by what the tool observed: the hash of the print of every mode.

    python -I -B verdict_status_diff.py FIXTURE_TSV OLD_ROWS NEW_ROWS OUT.tsv

coder, 4 December 2026. A lead's reading tool. A verdict line is
`exit N | interp=.. native=.. forced=.. | interp:phase ... | interp:hash ...`: the first field is 0 when the row agrees
with its pin, the second is the comparison with the expectation read by the run, the third is the phase of every mode
(`ok` and `?` depend on the pin; `ans3`, `stop` are answers), the fourth is the hash of the print the tool observed in
every mode -- it does not depend on the expectation or the pin. Two runs of one kernel on one program give the same
fourth field. Classes for every row of the table: IDENTICAL (the lines are equal), STATUS-ONLY (the same hashes: the
pin or the expectation changed, or the answer now agrees with the same pin), OBSERVED-CHANGED (a hash differs: the
program or the kernel changed), MISSING (a verdict file is absent or unparsed). Writes OUT.tsv with
`class relation part name old-line new-line` for the rows that are not IDENTICAL.
"""
import sys
from pathlib import Path


def read_line(path):
    if not path.is_file():
        return None
    parts = [p.strip() for p in path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").strip().split("|")]
    if len(parts) < 4:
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
        a, b = read_line(old_file), read_line(new_file)
        old_text, new_text = " | ".join(a) if a else "-", " | ".join(b) if b else "-"
        if a is None or b is None:
            verdict = "MISSING"
        elif a == b:
            verdict = "IDENTICAL"
        elif a[3] == b[3]:
            verdict = "STATUS-ONLY"
        else:
            verdict = "OBSERVED-CHANGED"
        counts[(relation, verdict)] = counts.get((relation, verdict), 0) + 1
        if verdict != "IDENTICAL":
            lines.append("\t".join([verdict, relation, part, name, old_text, new_text]))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("rows by relation and class:")
    for key in sorted(counts):
        print(f"  {key[0]:17} {key[1]:16} {counts[key]}")
    print(f"wrote {out} ({len(lines)} rows not identical)")
    for cells in lines:
        if cells.split("\t")[0] in ("OBSERVED-CHANGED", "MISSING"):
            print(f"  {cells.split(chr(9))[0]:16} {cells.split(chr(9))[1]:17} part {cells.split(chr(9))[2]} {cells.split(chr(9))[3]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
