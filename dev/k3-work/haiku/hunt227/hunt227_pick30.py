"""hunt227_pick30.py ROWS OUT (haiku, 27 Dec 2026; Opus, 27 Dec: the tool under memcheck on thirty other refusing rows, of different words):
reads the rows of a table run (the TSV that hunt226/hunt_table.sh writes: case, file, entry, expected, kind, translate, words, ...), keeps the rows
whose translate field is a refusal (refused:N), takes them in table order, one per distinct words text, up to thirty, and writes their case names
to OUT, one per line. Read-only apart from OUT. Usage (WSL):
  python3 -I -B hunt227_pick30.py /tmp/k3-haiku-hunt/out/p227/rows.tsv /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/hunt227/refmem-rows.txt"""
import csv
import sys

rows_path, out_path = sys.argv[1], sys.argv[2]
LIMIT = 30
seen = set()
picked = []
refusing = 0
with open(rows_path, encoding="utf-8", errors="replace") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if not row.get("case") or not row.get("translate", "").startswith("refused:"):
            continue
        refusing += 1
        words = row.get("words", "")
        if words in seen:
            continue
        seen.add(words)
        picked.append(row["case"])
        if len(picked) == LIMIT:
            break
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    for case in picked:
        f.write(case + "\n")
print("refusing rows seen: %d; distinct words picked: %d (limit %d)" % (refusing, len(picked), LIMIT))
