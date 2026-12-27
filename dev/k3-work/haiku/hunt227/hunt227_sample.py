"""hunt227_sample.py (haiku, 27 Dec 2026): the sample of the 227 table for the `& 63U` tool (Opus: 200 rows, of different kinds, not the whole table):
every 13th row of the table (the comment lines skipped, the table's order), which gives 201 rows of the 2604 with every kind of the table in its
proportion. Writes /tmp/k3-haiku-hunt/sample227.tsv in the table's format (hunt_table.sh reads it with HUNT_TABLE).
Usage (WSL): python3 -I -B hunt227_sample.py"""
TABLE = "/tmp/k3-haiku-hunt/root227/tools/lmx_dev/acceptance_cases.tsv"
OUT = "/tmp/k3-haiku-hunt/sample227.tsv"

rows = []
with open(TABLE, encoding="utf-8") as f:
    for line in f:
        if line.startswith("#") or not line.strip():
            continue
        rows.append(line.rstrip("\n"))

chosen = [line for i, line in enumerate(rows) if i % 13 == 0]
with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(chosen) + "\n")
print("table rows", len(rows), "sample rows", len(chosen))
