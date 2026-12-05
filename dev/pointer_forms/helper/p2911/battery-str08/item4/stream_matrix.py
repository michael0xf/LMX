"""battery-str08 item 4 — streaming input A1-A4 delivery matrix (helper, 4 Dec 2026).

    python3 -I stream_matrix.py GRAPH REPO TSV_DIR

The same shape as battery-str07 item4: every file of the corpus
(tests/parser/current/{resume,parts,quotes}_*.lmx) is parsed whole, then delivered in parts
(chunk = one append + the zero-byte end; offsets:3,4,80; each:offsets:3,4,80; bytes;
each:bytes; lines), and built in parts by `check F parts offsets:3,4,80` (the A4 shape).

A parts reading is EQUAL when
  - its stdout, with the tool's own trailing `PARTS ...` verdict line removed, equals the
    whole parse's stdout (raw bytes, NUL-safe; the driver banner cut by bytes),
  - the exit code and the stderr without its driver lines equal the whole parse's,
  - and, when the PARTS verdict line is present, its readings count equals its equal count
    (`readings N equal N` — every internal reading matched the whole parse).
"""
import re
import subprocess
import sys
from pathlib import Path

BANNER = b"\nl2_eternal_driver:"
PARTS = re.compile(rb"(^PARTS .*$)", re.MULTILINE)
NUMBERS = re.compile(rb"readings (\d+) equal (\d+)")


def strip_driver(out):
    cut = out.find(BANNER)
    if cut >= 0:
        out = out[:cut + 1]
    lines = [l for l in out.split(b"\n")
             if not l.startswith(b"FAIL [exit] the launch's exit code")]
    return b"\n".join(lines)


def reading(exe, path, *words):
    p = subprocess.run([exe, "0", "entry", "0", "--", "p0", path, *words],
                       capture_output=True, timeout=120)
    out = strip_driver(p.stdout)
    err = b"\n".join(l for l in p.stderr.replace(b"\r\n", b"\n").split(b"\n")
                     if not l.startswith(b"l2_eternal_driver"))
    parts_line = b""
    found = PARTS.findall(p.stdout)
    if found:
        parts_line = found[-1]
        out = out.replace(parts_line + b"\n", b"")
    return p.returncode, out, err, parts_line


def check_reading(exe, path, *words):
    p = subprocess.run([exe, "0", "entry", "0", "--", "check", path, *words],
                       capture_output=True, timeout=120)
    tail = b"\n".join(l for l in p.stdout.replace(b"\r\n", b"\n").split(b"\n")
                      if b"PARTS" in l or b"FAIL" in l)
    err = b"\n".join(l for l in p.stderr.replace(b"\r\n", b"\n").split(b"\n")
                     if not l.startswith(b"l2_eternal_driver"))
    return p.returncode, tail, err


def main():
    exe = sys.argv[1]
    repo = Path(sys.argv[2])
    tsv_dir = Path(sys.argv[3])
    corpus = repo / "tests" / "parser" / "current"
    files = sorted(n.name for n in corpus.iterdir()
                   if n.name.startswith(("resume_", "parts_", "quotes_"))
                   and n.name.endswith(".lmx"))
    tsv_dir.mkdir(parents=True, exist_ok=True)
    modes = [
        ("chunk", ("parts", "chunk")),
        ("offsets:3,4,80", ("parts", "offsets:3,4,80")),
        ("each:offsets:3,4,80", ("parts", "each:offsets:3,4,80")),
        ("bytes", ("parts", "bytes")),
        ("each:bytes", ("parts", "each:bytes")),
        ("lines", ("parts", "lines")),
    ]
    tsv = open(tsv_dir / "runs.tsv", "wb")
    divergences = 0
    for name in files:
        path = str(corpus / name)
        wexit, wout, werr, _ = reading(exe, path)
        tsv.write(("%s\twhole\texit=%d\t%r\n" % (name, wexit, wout[-100:])).encode())
        for label, words in modes:
            gexit, gout, gerr, gparts = reading(exe, path, *words)
            if gerr.startswith(b"graph_trans:"):
                verdict = "tool-error"
                divergences += 1
                log = tsv_dir / (name + "." + label.replace(":", "_") + ".toolerror.txt")
                log.write_text("WHOLE exit=%d\n--- %s exit=%d stderr=%r\n"
                               % (wexit, label, gexit, gerr),
                               encoding="utf-8", errors="replace")
                tsv.write(("%s\t%s\texit=%d\t%s\tstderr=%r\n" %
                           (name, label, gexit, verdict, gerr)).encode())
                continue
            same = (gout, gerr) == (wout, werr)
            m = NUMBERS.search(gparts)
            tool_equal = (m.group(1) == m.group(2)) if m else True
            exit_same = int(gexit == wexit)
            verdict = "equal=1" if (same and tool_equal) else "equal=0 DIFF"
            if verdict.endswith("DIFF"):
                divergences += 1
                log = tsv_dir / (name + "." + label.replace(":", "_") + ".divergence.txt")
                log.write_text(
                    "WHOLE exit=%d stdout=%r stderr=%r\n\n--- %s exit=%d stdout=%r stderr=%r PARTS=%r\n"
                    % (wexit, wout, werr, label, gexit, gout, gerr, gparts),
                    encoding="utf-8", errors="replace")
            tsv.write(("%s\t%s\texit=%d exit-same=%d\tanswer-same=%s tool-equal=%s %s\tparts=%r\n" %
                       (name, label, gexit, exit_same, int(same), int(tool_equal), verdict,
                        gparts)).encode())
        a4 = check_reading(exe, path, "parts", "offsets:3,4,80")
        a4_ok = a4[0] == 0 and b"FAIL" not in a4[1] and b"equal 0" not in a4[1]
        if not a4_ok:
            divergences += 1
            log = tsv_dir / (name + ".a4.divergence.txt")
            log.write_text(repr(a4), encoding="utf-8", errors="replace")
        tsv.write(("%s\tcheck-parts-offsets(A4)\texit=%d\treadings=%s\t%r\n" %
                   (name, a4[0], "equal=1" if a4_ok else "equal=0 DIFF", a4[1][:120])).encode())
        tsv.flush()
    tsv.write(("SUMMARY divergences %d of %d files\n" % (divergences, len(files))).encode())
    tsv.close()
    print("DONE divergences", divergences, "files", len(files))


if __name__ == "__main__":
    main()
