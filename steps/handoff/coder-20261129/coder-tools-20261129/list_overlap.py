"""Which names of the first row list are absent from the second (both graph-full.tsv layouts: name first).

    python list_overlap.py SMALL.tsv BIG.tsv
"""
import io
import sys


def names(path):
    return [line.split("\t")[0] for line in io.open(path, encoding="utf-8", errors="replace").read().splitlines()[1:] if line.strip()]


def main():
    small, big = names(sys.argv[1]), names(sys.argv[2])
    missing = [n for n in small if n not in set(big)]
    print("small %d, big %d, small not in big: %d" % (len(small), len(big), len(missing)))
    print(" ".join(missing[:40]))


if __name__ == "__main__":
    main()
