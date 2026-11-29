# Rows of the graph lists whose verdict changed between two runs: writes the rows of the given list files whose
# name is marked not `equal` in the comparison file (graph-compare.tsv of verdict_cmp.py).
#   python -I changed_rows.py COMPARE_TSV OUT_LIST LIST_TSV...
import io
import sys

changed = set()
for line in io.open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\n"):
    if line.strip():
        cells = line.split("\t")
        if len(cells) > 1 and cells[1] != "equal":
            changed.add(cells[0])
rows = []
for path in sys.argv[3:]:
    for line in io.open(path, encoding="utf-8", errors="replace").read().split("\n"):
        if line.startswith("name\t"):
            continue
        if line.strip() and line.split("\t")[0] in changed:
            rows.append(line)
io.open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("name\tkind\tsource\tpin\tentry\n" + "\n".join(rows) + "\n")
print("changed names:", len(changed), "| rows written:", len(rows), "| not found in the lists:", len(changed - set(r.split("\t")[0] for r in rows)))
