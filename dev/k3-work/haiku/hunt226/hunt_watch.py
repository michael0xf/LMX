"""hunt_watch.py A B [TOTAL] (haiku, 27 Dec 2026): watches the tables of two tools while hunt_table.sh writes them (a row at a time) and stops at
the first row where their answers differ, printing that row at once; or when both tables hold all TOTAL rows and nothing differed (NO DIFFERENCE);
or when neither table has grown for 40 minutes (STALLED). It reads complete lines only and polls every 60 s. The answer is compared the same way
as hunt_compare.py (the words normalised: the table's folder and the tool's path are not part of the answer).
Usage (WSL): python3 -I -B hunt_watch.py t226f coll 2510"""
import csv
import io
import os
import re
import sys
import time

OUT = "/tmp/k3-haiku-hunt/out"
FIELDS = ["translate", "words", "build", "run", "outsha"]
STALL_S = 40 * 60
POLL_S = 60


def load(name):
    path = os.path.join(OUT, name, "rows.tsv")
    if not os.path.exists(path):
        return {}, 0
    with open(path, "rb") as f:
        data = f.read()
    end = data.rfind(b"\n")
    data = data[: end + 1] if end >= 0 else b""
    text = data.decode("utf-8", "replace")
    rows = {}
    for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
        if row.get("case"):
            rows[row["case"]] = row
    return rows, len(data)


def normal(text):
    text = re.sub(r"/out/[^/]+/rows/", "/out/X/rows/", text)
    text = re.sub(r"/k3-haiku-hunt/[^/]+/lmx", "/TOOL/lmx", text)
    return text


def answer(row):
    return tuple(normal(row[f]) if f == "words" else row[f] for f in FIELDS)


def main(argv):
    a, b = argv[0], argv[1]
    total = int(argv[2]) if len(argv) > 2 else 2510
    compared = set()
    last_growth = time.time()
    last_sizes = (-1, -1)
    while True:
        A, sa = load(a)
        B, sb = load(b)
        if (sa, sb) != last_sizes:
            last_sizes = (sa, sb)
            last_growth = time.time()
        for case in sorted((set(A) & set(B)) - compared):
            compared.add(case)
            if answer(A[case]) != answer(B[case]):
                print("FIRST DIFFERENCE at case %s (kind %s, expected %s)" % (case, A[case]["kind"], A[case]["expected"]))
                print("  %s: translate %s | words %s | build %s | run %s | outsha %s" % (a, A[case]["translate"], normal(A[case]["words"]), A[case]["build"], A[case]["run"], A[case]["outsha"]))
                print("  %s: translate %s | words %s | build %s | run %s | outsha %s" % (b, B[case]["translate"], normal(B[case]["words"]), B[case]["build"], B[case]["run"], B[case]["outsha"]))
                return 0
        if len(A) >= total and len(B) >= total and len(compared) >= total:
            print("NO DIFFERENCE in %d rows of %s and %s" % (len(compared), a, b))
            return 0
        if time.time() - last_growth > STALL_S:
            print("STALLED: no growth in %s or %s for 40 minutes; compared %d rows (%s %d, %s %d)" % (a, b, len(compared), a, len(A), b, len(B)))
            return 0
        time.sleep(POLL_S)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
