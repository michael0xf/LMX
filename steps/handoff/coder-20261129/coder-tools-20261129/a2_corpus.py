# Working tool of coder for the slice P0/MIX A2: every source file under the roots given is read by the candidate's
# Graph tool whole and in parts (`p0 FILE parts HOW`, lm_graph_p0_parts_file), and the tool's own comparison is
# collected: the exit is 0 and `equal` is `readings` in the last line. Three readings per file:
#   lines    every line start is a cut, one reading closed by a zero-byte append that ends the source;
#   offsets  three cuts by a fixed rule (a quarter, a half, three quarters of the length), one reading;
#   each     every cut alone, two parts, for the cuts of the classes of Sol's item 10 found in the file: after a CR
#            that is not the last byte of the source, inside a UTF-8 sequence of several bytes, after a backslash,
#            between two backticks, between `c` and `.` and between `.` and the suffix of a `c.` head.
#   A file of more lines than A2_LINE_CUTS (2000) is read by A2_LINE_CUTS line starts spread evenly over the file:
#   the control of the tool mode counts the nodes of the tree at every answer `need more`, so a reading with every
#   line start of a file of a megabyte costs minutes (a2_cutcost.py: 35 ms a cut where the tree is whole).
#   python -I a2_corpus.py CAND_GRAPH OUT_TSV ROOT [ROOT ...]
import io
import os
import sys
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
LIMIT = 60
LINE_CUTS = int(os.environ.get("A2_LINE_CUTS", "2000"))
TIMEOUT = int(os.environ.get("A2_TIMEOUT", "1500"))


def run(exe, path, *words):
    try:
        done = subprocess.run([exe, "0", "entry", "0", "--", "p0", path, *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return "TIMEOUT", "", ""
    out = done.stdout.replace(b"\r\n", b"\n").split(b"\n")
    last = ""
    for line in out:
        if line.startswith(b"PARTS "):
            last = line.decode("ascii", "replace").strip()
    err = [line for line in done.stderr.replace(b"\r\n", b"\n").split(b"\n") if line.startswith(b"graph_trans: PARTS differ")]
    return done.returncode, last, err[0].decode("utf-8", "replace")[:160] if err else ""


def class_cuts(data):
    length = len(data)
    cuts = []
    i = 0
    while i < length:
        byte = data[i]
        if byte == 13 and i + 1 < length:
            cuts.append(i + 1)
        elif byte >= 0xC0:
            width = 2 if byte < 0xE0 else (3 if byte < 0xF0 else 4)
            for k in range(1, width):
                if i + k < length:
                    cuts.append(i + k)
        elif byte == 0x5C or byte == 0x60:
            cuts.append(i + 1)
        elif byte == 0x63 and i + 1 < length and data[i + 1] == 0x2E:
            cuts.append(i + 1)
            cuts.append(i + 2)
        i += 1
    cuts = sorted({cut for cut in cuts if 0 < cut < length})
    if len(cuts) > LIMIT:
        step = len(cuts) / float(LIMIT)
        cuts = sorted({cuts[int(k * step)] for k in range(LIMIT)})
    return cuts


def check(pair):
    index, path = pair
    with io.open(path, "rb") as handle:
        data = handle.read()
    length = len(data)
    results = []
    # The rule of the tool mode `lines`: a cut after every LF and after every CR that is not followed by LF.
    starts = [k for k in range(1, length) if data[k - 1] == 10 or (data[k - 1] == 13 and data[k] != 10)]
    capped = len(starts) > LINE_CUTS
    if capped:
        step = len(starts) / float(LINE_CUTS)
        spread = sorted({starts[int(k * step)] for k in range(LINE_CUTS)})
        code, last, why = run(GRAPH, path, "parts", "offsets:" + ",".join(str(cut) for cut in spread))
    else:
        code, last, why = run(GRAPH, path, "parts", "lines")
    results.append(("lines", code, last, why))
    words = [length // 4, length // 2, (3 * length) // 4]
    cuts = sorted({cut for cut in words if 0 < cut < length})
    if cuts:
        code, last, why = run(GRAPH, path, "parts", "offsets:" + ",".join(str(cut) for cut in cuts))
        results.append(("offsets", code, last, why))
    cuts = class_cuts(data)
    if os.environ.get("A2_NO_EACH"):
        cuts = []
    if cuts:
        code, last, why = run(GRAPH, path, "parts", "each:offsets:" + ",".join(str(cut) for cut in cuts))
        results.append(("each", code, last, why))
    return index, path, results, capped


def main():
    global GRAPH
    GRAPH, out_path = sys.argv[1:3]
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
    totals = {"lines": [0, 0, 0, 0], "offsets": [0, 0, 0, 0], "each": [0, 0, 0, 0]}
    bad = []
    capped_files = 0
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as out:
        with ThreadPoolExecutor(max_workers=6) as pool:
            for _, path, results, capped in pool.map(check, list(enumerate(files))):
                capped_files += 1 if capped else 0
                for mode, code, last, why in results:
                    cells = last.split(" ") if last else []
                    readings = int(cells[6]) if len(cells) >= 11 else -1
                    equal = int(cells[8]) if len(cells) >= 11 else -2
                    row = totals[mode]
                    row[0] += readings
                    row[1] += equal
                    if code == 0 and equal == readings:
                        row[2] += 1
                    else:
                        row[3] += 1
                        bad.append((path, mode, code, last, why))
                    out.write("%s\t%s\t%s\t%s\t%s\n" % (mode, code, readings, equal, path))
    for mode in ("lines", "offsets", "each"):
        readings, equal, ok, differ = totals[mode]
        print("A2-CORPUS %-7s files ok %d differing %d | readings %d equal %d" % (mode + ":", ok, differ, readings, equal))
    print("A2-CORPUS files %d" % len(files))
    print("A2-CORPUS by lines with every line start %d files; with %d line starts spread over the file %d files" % (
        len(files) - capped_files, LINE_CUTS, capped_files))
    for path, mode, code, last, why in bad[:60]:
        print("DIFFERENT %s | %s | exit %s | %s | %s" % (path.replace(os.sep, "/")[-90:], mode, code, last, why))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
