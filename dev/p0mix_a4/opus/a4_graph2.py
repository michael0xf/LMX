# Step 7 of the slice P0/MIX A4 (2.3): the graph of a full and of a resumed parse at corpus scale, with the bounds
# agreed with Codex (OPUS-CODEX-A4-STEP7-20261129-01). Derived from coder's a4_graph.py: the roots, the comparison
# inside the tool (every reading in parts against the reading whole) and the rule "a process that did not start is no
# verdict" are kept; one worker.
# Why a bound: in the control mode of the tool, lm_graph_p0_parts_repeat walks the whole tree twice after every
# answer `need more`, so `lines` costs about the square of the lines of a source (measured: 4,100 lines 1.8 s, 7,116
# lines 5.4 s; 42,393 lines over 900 s). The cost of the P0 continue itself is not measured here.
# The bound:
#   - a source of up to LINES_FULL lines: `parts lines` (every line a part) and `parts chunk`;
#   - a longer one: `parts chunk` and `parts offsets:...`, an even sample of line starts, first SAMPLE_STEPS[0] cuts,
#     then more, up to SAMPLE_MAX, while the reading of a step stays within STEP_BUDGET seconds.
# Every result is classified: equal, differing, the print of the graph refused on the whole reading (the dump's own
# limit, also on the base: no comparison is possible, so the mode answers a failure by design), timeout.
# Resume: when OUT_TSV already holds rows, the sources it names are not read again and new rows are appended; a source
# that left the tree between the walk and its reading is recorded as `vanished`. The totals are counted from the whole
# OUT_TSV, over the sources of the tree as walked at this start (the first run of 2026-11-29 07:53 stopped at 09:30 on
# a file of docs/tasks that the author's commit 31ca956ae of 08:32 had deleted).
#   python -I a4_graph2.py GRAPH OUT_TSV ROOT [ROOT ...]
import io
import os
import subprocess
import sys
import time

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
TIMEOUT = 900
NT_STATUS = 0xC0000000
LINES_FULL = 2000
SAMPLE_STEPS = (32, 256, 2000)
SAMPLE_MAX = 2000
STEP_BUDGET = 120.0
HEADER = "lines\taccepted-whole\tmode\tcuts\treadings\tequal\tclass\tseconds\tpath\n"


def started(code):
    return (code & 0xFFFFFFFF) < NT_STATUS


def run(exe, path, *words):
    command = [exe, "0", "entry", "0", "--", "check", path, *words]
    begin = time.time()
    try:
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return "timeout", b"", b"", time.time() - begin
    if not started(done.returncode):
        time.sleep(1.0)
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
        if not started(done.returncode):
            raise SystemExit("NOT READ: %s did not start twice (exit %d) for %s" % (exe[-60:], done.returncode, path[-60:]))
    return done.returncode, done.stdout.replace(b"\r\n", b"\n"), done.stderr.replace(b"\r\n", b"\n"), time.time() - begin


def last_line(out):
    lines = [line for line in out.split(b"\n") if line.startswith(b"GRAPH-PARTS ")]
    return lines[-1].decode("ascii", "replace") if lines else ""


def parse(last):
    cells = last.split(" ") if last else []
    if len(cells) >= 9:
        return int(cells[6]), int(cells[8])
    return -1, -2


def line_starts(path):
    with open(path, "rb") as handle:
        data = handle.read()
    starts = [i + 1 for i, byte in enumerate(data) if byte == 10 and i + 1 < len(data)]
    return starts, len(data)


def even(starts, count):
    if count >= len(starts):
        return starts
    step = len(starts) / float(count)
    picked = sorted(set(starts[int(k * step)] for k in range(count)))
    return [p for p in picked if p > 0]


def classify(code, last, whole_print_refused):
    if code == "timeout":
        return "timeout"
    readings, equal = parse(last)
    if code == 0 and readings > 0 and equal == readings:
        return "equal"
    if whole_print_refused and not last:
        return "print-refused"
    return "differing"


def row(out, nlines, accepted, mode, cuts, readings, equal, verdict, seconds, path):
    out.write("%d\t%d\t%s\t%d\t%d\t%d\t%s\t%.1f\t%s\n" % (nlines, accepted, mode, cuts, readings, equal, verdict, seconds,
                                                        path.replace(os.sep, "/")))


def read_source(graph, path, out):
    try:
        starts, _ = line_starts(path)
    except OSError:
        row(out, 0, 0, "none", 0, -1, -2, "vanished", 0.0, path)
        return
    nlines = len(starts) + 1
    code, _, err, _ = run(graph, path)
    accepted = 1 if code == 0 else 0
    whole_print_refused = b"the graph does not print" in err
    plan = [("lines", "lines", nlines)] if nlines <= LINES_FULL else []
    plan.append(("chunk", "chunk", 1))
    for mode, how, cuts in plan:
        code, outb, _, seconds = run(graph, path, "parts", how)
        last = last_line(outb)
        readings, equal = parse(last)
        row(out, nlines, accepted, mode, cuts, readings, equal, classify(code, last, whole_print_refused), seconds, path)
    if nlines > LINES_FULL:
        for target in SAMPLE_STEPS:
            offsets = even(starts, min(target, SAMPLE_MAX))
            if not offsets:
                break
            code, outb, _, seconds = run(graph, path, "parts", "offsets:" + ",".join(str(o) for o in offsets))
            last = last_line(outb)
            readings, equal = parse(last)
            verdict = classify(code, last, whole_print_refused)
            row(out, nlines, accepted, "offsets", len(offsets), readings, equal, verdict, seconds, path)
            if verdict in ("differing", "timeout") or seconds > STEP_BUDGET or len(offsets) >= SAMPLE_MAX:
                break


def main():
    graph, out_path = sys.argv[1:3]
    roots = sys.argv[3:]
    files = []
    for root in roots:
        for folder, _, names in os.walk(root):
            if os.sep + "build2" in folder:
                continue
            for name in names:
                if name.lower().endswith(SUFFIXES):
                    files.append(os.path.join(folder, name))
    files.sort()
    done = set()
    if os.path.exists(out_path):
        with io.open(out_path, encoding="utf-8") as handle:
            lines = handle.readlines()
        if lines and lines[0] == HEADER:
            done = {item.rstrip("\n").split("\t")[8] for item in lines[1:] if item.strip()}
    kept = len(done)
    with io.open(out_path, "a" if done else "w", encoding="utf-8", newline="\n") as out:
        if not done:
            out.write(HEADER)
        for path in files:
            if path.replace(os.sep, "/") in done:
                continue
            read_source(graph, path, out)
            out.flush()
    walked = {path.replace(os.sep, "/") for path in files}
    with io.open(out_path, encoding="utf-8") as handle:
        rows = [item.rstrip("\n").split("\t") for item in handle.readlines()[1:] if item.strip()]
    rows = [cells for cells in rows if cells[8] in walked]
    counts = {}
    readings_total = {}
    cuts_total = 0
    sources = {}
    bad = []
    vanished = []
    for cells in rows:
        nlines, mode, cuts, readings, verdict, path = int(cells[0]), cells[2], int(cells[3]), int(cells[4]), cells[6], cells[8]
        if verdict == "vanished":
            vanished.append(path)
            continue
        sources[path] = nlines
        counts[(mode, verdict)] = counts.get((mode, verdict), 0) + 1
        readings_total[mode] = readings_total.get(mode, 0) + max(readings, 0)
        if mode in ("lines", "offsets"):
            cuts_total += cuts
        if verdict in ("differing", "timeout"):
            bad.append(cells)
    big = len([1 for nlines in sources.values() if nlines > LINES_FULL])
    print("A4-GRAPH2 files %d | above %d lines %d | bound: lines up to %d lines; above, chunk and an even sample of line"
          " starts %s up to %d, a step within %.0f s" % (len(sources), LINES_FULL, big, LINES_FULL, "/".join(map(str, SAMPLE_STEPS)),
                                                        SAMPLE_MAX, STEP_BUDGET))
    print("A4-GRAPH2 resumed: sources read before this start %d | sources that left the tree before their reading %d"
          % (kept, len(vanished)))
    for mode in ("lines", "chunk", "offsets"):
        cells = ["%s %d" % (verdict, counts.get((mode, verdict), 0)) for verdict in ("equal", "differing", "print-refused", "timeout")]
        print("A4-GRAPH2 %s: readings %d | %s" % (mode, readings_total.get(mode, 0), " | ".join(cells)))
    print("A4-GRAPH2 cuts read in parts (lines and offsets): %d" % cuts_total)
    for cells in bad[:40]:
        print("BAD %s | %s | cuts %s | %s" % (cells[8][-90:], cells[2], cells[3], cells[6]))
    for path in vanished[:40]:
        print("VANISHED %s" % path[-90:])
    print("A4-GRAPH2-END")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
