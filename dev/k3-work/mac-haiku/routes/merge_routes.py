#!/usr/bin/env python3
# dev/k3-work/mac-haiku/routes/merge_routes.py (mac-haiku, 23 December 2026, for mac's route matrix): rewrites routes.tsv with the two
# columns observed_before and observed_after (what the two tools gave, from run_routes.py's observed.tsv of each tool) and a column
# differs (yes where the two observed values are not the same text). Prints the rows that differ.
#   python3 -B dev/k3-work/mac-haiku/routes/merge_routes.py <results folder, absolute>
import pathlib
import sys

ROUTES = pathlib.Path(__file__).resolve().parent


def read_observed(path):
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            stem, value, _how = line.split("\t")
            rows[stem] = value
    return rows


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: merge_routes.py <results folder, absolute>")
    results = pathlib.Path(sys.argv[1])
    before = read_observed(results / "before" / "observed.tsv")
    after = read_observed(results / "after" / "observed.tsv")
    rows = [row for row in (ROUTES / "routes.tsv").read_text(encoding="utf-8").splitlines() if row.strip()]
    out = ["program\tpair\tplace\tobserved_before\tobserved_after\tdiffers"]
    differ = []
    for row in rows[1:]:
        fields = row.split("\t")
        program, pair, place = fields[0], fields[1], fields[2]
        stem = pathlib.Path(program).stem
        b = before.get(stem, "NOT RUN")
        a = after.get(stem, "NOT RUN")
        differs = "no" if b == a else "yes"
        out.append(f"{program}\t{pair}\t{place}\t{b}\t{a}\t{differs}")
        if differs == "yes":
            differ.append((program, pair, place, b, a))
    (ROUTES / "routes.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(out) - 1} rows written to routes.tsv; {len(differ)} differ")
    for program, pair, place, b, a in differ:
        print(f"{program}\t{pair}\t{place}\tbefore: {b}\tafter: {a}")


if __name__ == "__main__":
    main()
