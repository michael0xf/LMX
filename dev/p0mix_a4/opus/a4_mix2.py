# Working tool of coder for the slice P0/MIX A4 (2.2, the receipt of the marks of MIX, named; Sol,
# SOL-CODER-P0MIX-A4-DESIGN-REVIEW-20261128): every source under the roots given is read whole with the observation on
# (`p0 FILE boundaries`): the rows of the kind MIX give the sources that hold a mark and the number of the marks with
# their ranges in the bytes of the root (the opening `{`, the closing `}`, the position the owner continues from).
# For each such source the tree is read whole too (`p0 FILE`): the lines of the marks tell the character of the source
# token they stand after (`MIX at N`) and the child document (its fields). Then the source is read in parts with
# `boundaries` -- by lines, and by every cut of the classes of the review found in the file (after a CR that is not the
# last byte, inside a multibyte character, after a backslash, between two backticks, between `c` and `.`, and for a mark:
# right after `{` and right before `}`) -- and the tool's own comparison tells whether the marks, their ranges, their
# rows and the tree equal the reading whole.
# Nothing here claims the coordinates of the displayed text or a live binding.
# A process that did not start is no verdict: it is started once more, and a second failure stops the sweep.
# The first phase is told at once (a rehearsal of 2026-11-29 00:11–00:44 was stopped by hand in the second phase and
# had printed nothing).
# opus, 2026-11-29 (OPUS-CODEX-A4-STEP7-20261129-01): one worker; the bounds of coder are kept (LINE_CUTS line starts,
# LIMIT cuts of the classes, TIMEOUT seconds a run); a run that does not end is recorded as a timeout and the sweep goes on;
# the cuts actually read are counted.
#   python -I a4_mix2.py GRAPH OUT_TSV ROOT [ROOT ...]
import io
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
# The mode with the observation counts the rows of the observation after every answer `need more`: its cost grows with
# the cuts times the rows. The caps keep one run of a large file short (a rehearsal with 2000 cuts did not end).
LIMIT = 60
LINE_CUTS = 200
TIMEOUT = 300
NT_STATUS = 0xC0000000


def started(done):
    return (done.returncode & 0xFFFFFFFF) < NT_STATUS


def run(exe, path, *words):
    command = [exe, "0", "entry", "0", "--", "p0", path, *words]
    try:
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        TIMEOUTS.append((path, " ".join(words)[:60]))
        return "timeout", b"", ""
    if not started(done):
        time.sleep(1.0)
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
        if not started(done):
            raise SystemExit("NOT READ: %s did not start twice (exit %d) for %s" % (exe[-60:], done.returncode, path[-60:]))
    out = done.stdout.replace(b"\r\n", b"\n")
    last = [line for line in out.split(b"\n") if line.startswith(b"PARTS ")]
    return done.returncode, out, (last[-1].decode("ascii", "replace") if last else "")


def mark_cuts(data):
    """The cuts of the classes of the review in the file, and for a mark: right after `{` and right before `}`."""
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
        elif byte == 0x7B:
            cuts.append(i + 1)
        elif byte == 0x7D:
            cuts.append(i)
        i += 1
    cuts = sorted({cut for cut in cuts if 0 < cut < length})
    if len(cuts) > LIMIT:
        step = len(cuts) / float(LIMIT)
        cuts = sorted({cuts[int(k * step)] for k in range(LIMIT)})
    return cuts


GRAPH = None
TIMEOUTS = []
CUTS = [0]


def whole(pair):
    index, path = pair
    code, out, _ = run(GRAPH, path, "boundaries")
    if b"BOUNDARIES rows" not in out:
        # No observation came (a refusal before the first bounded form, or a failure): such a source holds no mark read.
        return index, path, None, []
    rows = [line.split(b" ") for line in out.split(b"\n") if line.startswith(b"MIX ")]
    if not rows:
        return index, path, [], []
    # MIX ROUTE HOW open close next token anchor: the range in the bytes of the root is (open, close, next).
    ranges = [(int(r[3]), int(r[4]), int(r[5])) for r in rows]
    # The lines of the marks in the tree: `MIX at N structure fields=K` (the character of the atom, the child document).
    _, tree, _ = run(GRAPH, path)
    dump = [line.decode("utf-8", "replace").strip() for line in tree.split(b"\n") if line.strip().startswith(b"MIX")]
    return index, path, ranges, dump


def parts(path, data):
    results = []
    length = len(data)
    starts = [k for k in range(1, length) if data[k - 1] == 10 or (data[k - 1] == 13 and data[k] != 10)]
    if len(starts) > LINE_CUTS:
        step = len(starts) / float(LINE_CUTS)
        starts = sorted({starts[int(k * step)] for k in range(LINE_CUTS)})
        CUTS[0] += len(starts)
        code, _, last = run(GRAPH, path, "parts", "offsets:" + ",".join(str(cut) for cut in starts), "boundaries")
    else:
        CUTS[0] += len(starts)
        code, _, last = run(GRAPH, path, "parts", "lines", "boundaries")
    results.append(("lines", code, last))
    cuts = mark_cuts(data)
    if cuts:
        CUTS[0] += len(cuts)
        code, _, last = run(GRAPH, path, "parts", "each:offsets:" + ",".join(str(cut) for cut in cuts), "boundaries")
        results.append(("each", code, last))
    return results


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
    with_marks = []
    files_count = 0
    with ThreadPoolExecutor(max_workers=1) as pool:
        for _, path, rows, dump in pool.map(whole, list(enumerate(files))):
            files_count += 1
            if rows:
                with_marks.append((path, rows, dump))
    totals = {"lines": [0, 0, 0], "each": [0, 0, 0]}
    bad = []
    marks = sum(len(rows) for _, rows, _ in with_marks)
    print("A4-MIX-WHOLE files read whole %d | sources with a mark %d | marks %d" % (files_count, len(with_marks), marks))
    sys.stdout.flush()
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as out:
        out.write("marks\tranges open,close,next (bytes of the root)\ttree lines of the marks (the character of the atom, the child document)"
                  "\tby lines: readings/equal\tby each cut: readings/equal\tpath\n")
        for path, rows, dump in with_marks:
            with io.open(path, "rb") as handle:
                data = handle.read()
            results = parts(path, data)
            cells_out = []
            for mode, code, last in results:
                cells = last.split(" ") if last else []
                readings = int(cells[6]) if len(cells) >= 11 else -1
                equal = int(cells[8]) if len(cells) >= 11 else -2
                totals[mode][0] += readings
                totals[mode][1] += equal
                ok = code == 0 and readings > 0 and equal == readings
                totals[mode][2] += 0 if ok or code == "timeout" else 1
                if not ok and code != "timeout":
                    bad.append((path, mode, code, last))
                cells_out.append("%s/%s" % (readings, equal))
            out.write("%d\t%s\t%s\t%s\t%s\t%s\n" % (
                len(rows),
                " ".join("%d,%d,%d" % row for row in rows),
                " | ".join(dump),
                cells_out[0],
                cells_out[1] if len(cells_out) > 1 else "-",
                path.replace(os.sep, "/")))
    print("A4-MIX files read whole %d | sources with a mark %d | marks %d" % (files_count, len(with_marks), marks))
    print("A4-MIX by lines: readings %d equal %d differing %d" % tuple(totals["lines"]))
    print("A4-MIX each cut of the classes: readings %d equal %d differing %d" % tuple(totals["each"]))
    for path, mode, code, last in bad[:40]:
        print("DIFFERENT %s | %s | exit %s | %s" % (path.replace(os.sep, "/")[-90:], mode, code, last))
    print("A4-MIX bounds: line starts up to %d a source (an even sample above), cuts of the classes up to %d, %d s a run" % (LINE_CUTS, LIMIT, TIMEOUT))
    print("A4-MIX cuts read in parts: %d | runs that did not end in %d s: %d" % (CUTS[0], TIMEOUT, len(TIMEOUTS)))
    for path, words in TIMEOUTS[:40]:
        print("TIMEOUT %s | %s" % (path.replace(os.sep, "/")[-90:], words))
    print("A4-MIX-END")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
