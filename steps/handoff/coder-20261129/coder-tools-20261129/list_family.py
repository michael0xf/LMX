"""A row list (the columns of graph-full.tsv) of the rows whose names match the given prefixes, for rows_set.py.

    python list_family.py GRAPH_FULL.tsv OUT.tsv PREFIX [PREFIX ...]
"""
import io
import sys


def main():
    lines = io.open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
    prefixes = sys.argv[3:]
    kept = [lines[0]]
    for line in lines[1:]:
        if not line.strip():
            continue
        name = line.split("\t")[0]
        if any(name == p or name.startswith(p) for p in prefixes):
            kept.append(line)
    io.open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(kept) + "\n")
    print("%d rows" % (len(kept) - 1))
    for line in kept[1:]:
        print("  " + "\t".join(line.split("\t")[:1] + line.split("\t")[3:4]))


if __name__ == "__main__":
    main()
