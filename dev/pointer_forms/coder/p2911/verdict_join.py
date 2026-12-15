"""Compare wide-set verdicts of two runs row by row, split by whether the two runs read the same program text.

    python -I -B verdict_join.py FIXTURE_TSV OLD_ROWS NEW_ROWS OUT_PREFIX [OLD_LABEL NEW_LABEL]

coder, 4 December 2026. A lead's reading tool. FIXTURE_TSV is written by fixture_diff.py (`part name kind source
checkout_sha stage_sha relation`); a row is comparable only with relation `same` -- for `differ` the two runs read
different texts and their verdicts are not compared. Each verdict file holds
`exit N | interp=.. native=.. forced=.. | interp:phase ... | interp:hash ...`.
A row is green when its three modes are PASS. Classes for comparable rows whose verdicts differ:
IMPROVED (red -> green), WORSENED (green -> red), RED-CHANGED (red -> red, other bytes), GREEN-CHANGED (green ->
green, other bytes). Writes OUT_PREFIX-same.tsv (every comparable row with a differing verdict) and prints counts.
"""
import sys
from pathlib import Path

MODES = ("interp", "native", "forced")


def parse(text):
    parts = [p.strip() for p in text.strip().split("|")]
    if len(parts) < 3:
        return None
    status = dict(zip(MODES, parts[1].split()))
    green = all(status[m] == f"{m}=PASS" for m in MODES)
    return green, parts[2], parts[3] if len(parts) > 3 else ""


def main():
    rest = sys.argv[1:]
    if len(rest) < 5:
        raise SystemExit(__doc__)
    table, old, new, prefix = Path(rest[0]), Path(rest[1]), Path(rest[2]), Path(rest[3])
    old_label = rest[4] if len(rest) > 4 else str(old)
    new_label = rest[5] if len(rest) > 5 else str(new)
    counts = {}
    differing = []
    missing = []
    for line in table.read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        if len(fields) < 8 or fields[7] not in ("same", "differ", "expected-differs"):
            continue
        part, name, source, relation = fields[0], fields[1], fields[3], fields[7]
        old_file = old / f"graph-part{part}" / "graph-rows" / f"{name}.verdict"
        new_file = new / f"graph-part{part}" / "graph-rows" / f"{name}.verdict"
        if not old_file.is_file() or not new_file.is_file():
            missing.append((name, relation, old_file.is_file(), new_file.is_file()))
            continue
        a_text = old_file.read_text(encoding="utf-8").replace("\r\n", "\n")
        b_text = new_file.read_text(encoding="utf-8").replace("\r\n", "\n")
        a, b = parse(a_text), parse(b_text)
        if a is None or b is None:
            missing.append((name, relation, "unparsed", ""))
            continue
        if a_text == b_text:
            verdict = "IDENTICAL"
        elif relation != "same":
            verdict = "NOT-COMPARED"
        elif a[0] and not b[0]:
            verdict = "WORSENED"
        elif not a[0] and b[0]:
            verdict = "IMPROVED"
        elif not a[0] and not b[0]:
            verdict = "RED-CHANGED"
        else:
            verdict = "GREEN-CHANGED"
        counts[(relation, verdict)] = counts.get((relation, verdict), 0) + 1
        if verdict not in ("IDENTICAL", "NOT-COMPARED"):
            differing.append((verdict, relation, name, source, a_text, b_text))
    print(f"old {old_label} -> new {new_label}")
    for key in sorted(counts):
        print(f"  {key[0]:7} {key[1]:13} {counts[key]}")
    if missing:
        print(f"  missing or unparsed verdict files: {len(missing)}")
        for item in missing[:20]:
            print("    ", item)
    out = Path(str(prefix) + "-same.tsv")
    out.write_text(
        "".join(f"{v}\t{r}\t{n}\t{s}\n\tOLD {a}\n\tNEW {b}\n" for v, r, n, s, a, b in differing),
        encoding="utf-8", newline="\n")
    print(f"wrote {out} ({len(differing)} rows)")
    for v, r, n, s, a, b in differing:
        if r == "same":
            print(f"  {v:13} {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
