"""hunt_sample.py (haiku, 27 Dec 2026): the sample of the table for the `& 7U` tool (Opus: 200 rows of different kinds, not the whole table).
Rows of the 226 table (the comment lines skipped, in the table's order): every 12th row, plus every row of kind abort (34), plus the row
bigint_into_pointer. Writes /tmp/k3-haiku-hunt/sample200.tsv in the table's format (its comment lines left out: hunt_table.sh skips them).
Usage (WSL): python3 -I -B hunt_sample.py"""
import collections

TABLE = "/tmp/k3-haiku-hunt/root226/tools/lmx_dev/acceptance_cases.tsv"
OUT = "/tmp/k3-haiku-hunt/sample200.tsv"

rows = []
with open(TABLE, encoding="utf-8") as f:
    for line in f:
        if line.startswith("#") or not line.strip():
            continue
        rows.append(line.rstrip("\n"))

chosen = []
kinds = collections.Counter()
for i, line in enumerate(rows):
    fields = line.split("\t")
    case, expected = fields[0], fields[3]
    word = expected.split(" ")[0]
    kind = "refused" if word.startswith("refused") else ("abort" if word.startswith("abort") else ("value" if word.isdigit() else word))
    if i % 12 == 0 or kind == "abort" or case == "bigint_into_pointer":
        chosen.append(line)
        kinds[kind] += 1

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(chosen) + "\n")
print("table rows", len(rows), "sample rows", len(chosen), "by kind", dict(kinds))
