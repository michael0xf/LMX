# Working tool of coder: compare two runs of the full list -- the verdict lines of their suite logs (without the
# numbers of time and size) and their tables of failures as multisets (the path of the acceptance folder folded).
#   python -I full_cmp2.py OLD_ACC NEW_ACC
import io
import re
import sys
from collections import Counter


def verdicts(path):
    out = []
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle.read().split("\n"):
            if line.startswith(("PASS ", "FAIL ", "SUITE ")):
                line = re.sub(r"C:/\S+", "P", line)
                line = re.sub(r"[0-9a-f]{12,}", "H", line)
                if line.startswith("SUITE "):
                    line = re.sub(r"\d+(?:\.\d+)?", "N", line)
                out.append(line.strip())
    return out


def failures(path):
    rows = []
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle.read().split("\n"):
            if not line.strip():
                continue
            cells = line.split("\t")
            # The path of the log carries the folder of the acceptance: only the name of the row's folder stays.
            where = re.sub(r"^[A-Z]:/.*/full/", "", cells[-1]).replace("\\", "/")
            rows.append("\t".join(cells[:3] + [where]))
    return rows


def main():
    old, new = sys.argv[1:3]
    a = verdicts(old + "/full.log")
    b = verdicts(new + "/full.log")
    ca, cb = Counter(a), Counter(b)
    print("verdict lines: old %d | new %d | equal as multisets: %s" % (len(a), len(b), ca == cb))
    for line in sorted((ca - cb).elements())[:20]:
        print("   - " + line[:200])
    for line in sorted((cb - ca).elements())[:20]:
        print("   + " + line[:200])
    fa = failures(old + "/full/failures.tsv")
    fb = failures(new + "/full/failures.tsv")
    print("failures: old %d | new %d | equal as multisets: %s" % (len(fa), len(fb), Counter(fa) == Counter(fb)))
    print("by class (new): %s" % dict(Counter(row.split("\t")[0] for row in fb)))
    return 0 if ca == cb and Counter(fa) == Counter(fb) else 1


if __name__ == "__main__":
    sys.exit(main())
