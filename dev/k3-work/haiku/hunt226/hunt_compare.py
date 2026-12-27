"""hunt_compare.py [A B ...] (haiku, 27 Dec 2026): the tables of the hunt (/tmp/k3-haiku-hunt/out/NAME/rows.tsv, written by hunt_table.sh) compared
pair by pair. Each pair has the same C except the address hash (the release pair: t226f against coll; the `& 7U` pair: t226f against m7),
so a row differs when its answer or its words (the translator's refusal), its build, its program's exit or its output differ. The words
are normalised first: the output folder and the tool's path carry the tool's name, and that name is not part of the answer.
Usage (WSL): python3 -I -B hunt_compare.py t226f coll   (the arguments are pairs: A B  [C D ...]; the first of each pair is the baseline)
Prints the counts by kind and every differing row (the first 60); writes out/diff-A-B.tsv per pair."""
import collections
import csv
import os
import re
import sys

OUT = "/tmp/k3-haiku-hunt/out"
FIELDS = ["translate", "words", "build", "run", "outsha"]


def load(name):
    path = os.path.join(OUT, name, "rows.tsv")
    with open(path, encoding="utf-8", errors="replace") as f:
        return {row["case"]: row for row in csv.DictReader(f, delimiter="\t")}


def normal(text):
    """the words with the folder of the table and the tool's path taken out: their names are not part of the answer"""
    text = re.sub(r"/out/[^/]+/rows/", "/out/X/rows/", text)
    text = re.sub(r"/k3-haiku-hunt/[^/]+/lmx", "/TOOL/lmx", text)
    return text


def answer(row):
    return tuple(normal(row[f]) if f == "words" else row[f] for f in FIELDS)


def main(argv):
    if len(argv) < 2 or len(argv) % 2:
        sys.exit("usage: hunt_compare.py A B [C D ...]")
    pairs = list(zip(argv[0::2], argv[1::2]))
    for a, b in pairs:
        if not all(os.path.exists(os.path.join(OUT, n, "rows.tsv")) for n in (a, b)):
            print("%s / %s: a table is missing" % (a, b))
            continue
        A, B = load(a), load(b)
        common = sorted(set(A) & set(B))
        kinds = collections.Counter(A[c]["kind"] for c in common)
        diff = [c for c in common if answer(A[c]) != answer(B[c])]
        print("== %s against %s: %d rows in both; by kind %s; differing %d" % (b, a, len(common), dict(kinds), len(diff)))
        print("   only in %s: %d; only in %s: %d" % (a, len(set(A) - set(B)), b, len(set(B) - set(A))))
        path = os.path.join(OUT, "diff-%s-%s.tsv" % (a, b))
        with open(path, "w", encoding="utf-8") as f:
            f.write("case\tkind\texpected\t%s:answer\t%s:answer\n" % (a, b))
            for c in diff:
                f.write("%s\t%s\t%s\t%s\t%s\n" % (c, A[c]["kind"], A[c]["expected"], " | ".join(answer(A[c])), " | ".join(answer(B[c]))))
        for c in diff[:60]:
            print("   %s [%s exp %s]" % (c, A[c]["kind"], A[c]["expected"]))
            print("      %s: %s" % (a, " | ".join(answer(A[c]))[:220]))
            print("      %s: %s" % (b, " | ".join(answer(B[c]))[:220]))
        if len(diff) > 60:
            print("   ... %d more in %s" % (len(diff) - 60, path))


if __name__ == "__main__":
    main(sys.argv[1:])
