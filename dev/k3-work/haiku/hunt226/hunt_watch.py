"""hunt_watch.py A B [TOTAL] [all] (haiku, 27 Dec 2026): watches the tables of two tools while hunt_table.sh writes them (a row at a time).
Each row both tables hold is compared in the table's own order (words normalised: the table's folder and the tool's path are not part of the
answer). A row that differs is classified, in this order:
  NOT JUDGED  the second tool's product carries the TYPE index verify function (arena_type_index_check): with the five TYPE-index hashes at 0
              the verify (which computes the slot by the real hash) disagrees with the index by construction (27 Dec: join_index); not a finding;
  TIMING      the only difference is in the times the program measures with its clock (`ms N`, or `microseconds per exchange: N`), and
              the product of each tool calls the clock (27 Dec: service_text, exchange_loop): not a finding;
  NOISY       the only difference is in the output, and an output holds unreadable bytes (memory read as text, 27 Dec: walk_check names);
  DIFFERENCE  anything else: a finding, printed at once (with `all` it goes on; without it stops at the first).
It ends when both tables hold all TOTAL rows (DONE, with the counts), or when neither table has grown for 40 minutes (STALLED).
It reads complete lines only and polls every 60 s. The table's order comes from HUNT_TABLE (the table of the trial).
Usage (WSL): HUNT_TABLE=<table> python3 -I -B hunt_watch.py p227 z227 2604 all"""
import csv
import io
import os
import re
import sys
import time

OUT = "/tmp/k3-haiku-hunt/out"
TABLE = os.environ.get("HUNT_TABLE", "/tmp/k3-haiku-hunt/root226/tools/lmx_dev/acceptance_cases.tsv")
FIELDS = ["translate", "words", "build", "run", "outsha"]
VERIFY = "l_Types_arena_type_index_check_verify"
TIME_TOKEN = re.compile(r"\bms \d+\b|microseconds per exchange: -?\d+")
STALL_S = 40 * 60
POLL_S = 60


def table_order():
    order = {}
    with open(TABLE, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            order.setdefault(line.split("\t")[0], len(order))
    return order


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


def carries_verify(name, case):
    path = os.path.join(OUT, name, "rows", case, "product", "lmx.c")
    try:
        with open(path, "rb") as f:
            return VERIFY.encode() in f.read()
    except OSError:
        return False


def timing_only(a, b, case):
    """the two outputs are equal once the `ms N` times are taken out (the program measures its own steps)"""
    try:
        with open(os.path.join(OUT, a, "rows", case, "run.out"), "rb") as f:
            ta = f.read().decode("utf-8", "replace")
        with open(os.path.join(OUT, b, "rows", case, "run.out"), "rb") as f:
            tb = f.read().decode("utf-8", "replace")
    except OSError:
        return False
    return TIME_TOKEN.sub("ms N", ta) == TIME_TOKEN.sub("ms N", tb)


def noisy(ra, rb):
    """True when the only field that differs is the program's output, and an output holds unreadable bytes (memory read as text): the
    walk_check of 27 Dec differed in such names from run to run of ONE binary, so such a row is not a finding about a tool"""
    same_rest = all(ra[f] == rb[f] for f in ("translate", "words", "build", "run"))
    garbage = (ra.get("outbad") or "0") != "0" or (rb.get("outbad") or "0") != "0"
    return same_rest and garbage and ra["outsha"] != rb["outsha"]


def reads_clock(name, case):
    """the program reads the clock: its product calls a Clock function, so the times it prints are measured, not computed"""
    path = os.path.join(OUT, name, "rows", case, "product", "lmx.c")
    try:
        with open(path, "rb") as f:
            return b"l_Clock_" in f.read()
    except OSError:
        return False


def only_output(ra, rb):
    return all(ra[f] == rb[f] for f in ("translate", "words", "build", "run"))


def main(argv):
    a, b = argv[0], argv[1]
    total = int(argv[2]) if len(argv) > 2 else 2510
    keep_going = len(argv) > 3 and argv[3] == "all"
    order = table_order()
    compared = set()
    counts = {"DIFFERENCE": 0, "NOT JUDGED": 0, "TIMING": 0, "NOISY": 0}
    last_growth = time.time()
    last_sizes = (-1, -1)
    while True:
        A, sa = load(a)
        B, sb = load(b)
        if (sa, sb) != last_sizes:
            last_sizes = (sa, sb)
            last_growth = time.time()
        for case in sorted((set(A) & set(B)) - compared, key=lambda c: order.get(c, 10 ** 9)):
            compared.add(case)
            ra, rb = A[case], B[case]
            if answer(ra) == answer(rb):
                continue
            if carries_verify(b, case):
                counts["NOT JUDGED"] += 1
                continue
            if only_output(ra, rb) and ra["outsha"] != rb["outsha"] and reads_clock(a, case) and reads_clock(b, case) and timing_only(a, b, case):
                counts["TIMING"] += 1
                continue
            if noisy(ra, rb):
                counts["NOISY"] += 1
                continue
            counts["DIFFERENCE"] += 1
            print("DIFFERENCE at case %s (kind %s, expected %s)" % (case, ra["kind"], ra["expected"]))
            print("  %s: translate %s | words %s | build %s | run %s | outsha %s" % (a, ra["translate"], normal(ra["words"]), ra["build"], ra["run"], ra["outsha"]))
            print("  %s: translate %s | words %s | build %s | run %s | outsha %s" % (b, rb["translate"], normal(rb["words"]), rb["build"], rb["run"], rb["outsha"]))
            sys.stdout.flush()
            if not keep_going:
                return 0
        if len(A) >= total and len(B) >= total and len(compared) >= total:
            print("DONE: %d rows compared of %s and %s; differences %d; not judged %d; timing only %d; noisy %d" % (len(compared), a, b, counts["DIFFERENCE"], counts["NOT JUDGED"], counts["TIMING"], counts["NOISY"]))
            return 0
        if time.time() - last_growth > STALL_S:
            print("STALLED: no growth in %s or %s for 40 minutes; compared %d rows (%s %d, %s %d); differences %d; not judged %d; timing %d; noisy %d" % (a, b, len(compared), a, len(A), b, len(B), counts["DIFFERENCE"], counts["NOT JUDGED"], counts["TIMING"], counts["NOISY"]))
            return 0
        sys.stdout.flush()
        time.sleep(POLL_S)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
