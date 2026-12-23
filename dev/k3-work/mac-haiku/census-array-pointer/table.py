#!/usr/bin/env python3
# dev/k3-work/mac-haiku/census-array-pointer/table.py (mac-haiku, 23 December 2026): the table of census.py's status.tsv for the census of
# "an Array is no pointer to its element" on kernel 88cadc805 (genA). The first line of the table names the kernel and the tool; the counts
# are of the rows as status.tsv gives them; the rows where the refusal is given are listed after the counts. Reads one file, writes one.
#   python3 -B dev/k3-work/mac-haiku/census-array-pointer/table.py <status.tsv> <out.md>
import collections
import csv
import pathlib
import sys

TOOL = "build/mac/genA/3/lmx, pinned as build/mac-haiku/genA-tool/3/lmx, sha256 1c305abbee286119"


def main(src, out):
    with open(src, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    kinds = collections.Counter(r["kind"] for r in rows)
    statuses = sorted(set(r["status"] for r in rows))
    lines = [
        f"kernel 88cadc805 (genA); tool {TOOL}; the census of \"an Array is no pointer to its element\" over {len(rows)} items "
        f"({kinds['acceptance']} acceptance rows, {kinds['example']} example programs); source: {src}",
        "",
        "| status | acceptance | examples | refusal given |",
        "| --- | ---: | ---: | ---: |",
    ]
    for status in statuses:
        part = [r for r in rows if r["status"] == status]
        lines.append(
            f"| {status} | {sum(1 for r in part if r['kind'] == 'acceptance')} | "
            f"{sum(1 for r in part if r['kind'] == 'example')} | {sum(1 for r in part if r['array_pointer'] == 'yes')} |")
    yes = [r for r in rows if r["array_pointer"] == "yes"]
    lines += ["", f"Rows where the refusal is given: {len(yes)}.", "",
              "| id | kind | item | file | status |", "| --- | --- | --- | --- | --- |"]
    for r in yes:
        lines.append(f"| {r['id']} | {r['kind']} | {r['item']} | {r['file']} | {r['status']} |")
    pathlib.Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"rows {len(rows)}, refusal given {len(yes)}, table {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
