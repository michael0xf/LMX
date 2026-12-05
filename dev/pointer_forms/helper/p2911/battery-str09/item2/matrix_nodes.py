"""battery-str09 item 2 -- the delivery matrix on the block fixtures, `nodes` leg
(helper, 5 Dec 2026).  Same method as battery-str07 item 4 / battery-str08 item 4
(stream_matrix.py), reduced to the three block fixtures and run on the `nodes`
leg: the WHOLE parse must equal EVERY delivery (plan П2).

    python3 -I matrix_nodes.py GRAPH REPO OUT_PREFIX

Modes per file: whole `p0 F nodes`; parts chunk / offsets:3,4,80 / each:offsets
/ bytes / each:bytes / lines (all `p0 F nodes parts HOW`); and the A4 graph
build `check F parts offsets:3,4,80`.  A parts reading is EQUAL when its stdout
(the PARTS verdict line removed) equals the whole parse's stdout byte for byte,
the exit code and the stderr without driver lines equal, and the PARTS verdict
line counts every internal reading equal.
"""
import os
import re
import subprocess
import sys

BANNER = b"\nl2_eternal_driver:"
PARTS = re.compile(rb"(^PARTS .*$)", re.MULTILINE)

FIXTURES = ["quotes_block_n3.lmx", "quotes_block_n4.lmx", "quotes_block_n80.lmx"]


def modes_for(path):
    # The offsets must grow and lie inside the file (the tool refuses otherwise):
    # 3, 4, and a mid-file cut (battery-str07 item 4 used 3,4,80 on longer files).
    size = os.path.getsize(path)
    mid = max(5, size - 2)
    off = "offsets:3,4,%d" % mid
    return [
        ("chunk", ("parts", "chunk")),
        (off, ("parts", off)),
        ("each:" + off, ("parts", "each:" + off)),
        ("bytes", ("parts", "bytes")),
        ("each:bytes", ("parts", "each:bytes")),
        ("lines", ("parts", "lines")),
    ]


def strip_driver(out):
    cut = out.find(BANNER)
    if cut >= 0:
        out = out[:cut + 1]
    lines = [l for l in out.split(b"\n")
             if not l.startswith(b"FAIL [exit] the launch's exit code")]
    return b"\n".join(lines)


def clean_err(err):
    return b"\n".join(l for l in err.replace(b"\r\n", b"\n").split(b"\n")
                      if not l.startswith(b"l2_eternal_driver"))


def reading(exe, path, *words):
    p = subprocess.run([exe, "0", "entry", "0", "--", "p0", path, *words],
                       capture_output=True, timeout=120)
    out = strip_driver(p.stdout)
    parts_line = b""
    found = PARTS.findall(p.stdout)
    if found:
        parts_line = found[-1]
        out = out.replace(parts_line + b"\n", b"")
    return p.returncode, out, clean_err(p.stderr), parts_line


def check_reading(exe, path, *words):
    p = subprocess.run([exe, "0", "entry", "0", "--", "check", path, *words],
                       capture_output=True, timeout=120)
    tail = b"\n".join(l for l in p.stdout.replace(b"\r\n", b"\n").split(b"\n")
                      if b"PARTS" in l or b"FAIL" in l)
    return p.returncode, tail, clean_err(p.stderr)


def main():
    exe = sys.argv[1]
    repo = sys.argv[2]
    prefix = sys.argv[3]
    rows_out = []
    equal_total = diff_total = 0
    for name in FIXTURES:
        path = "%s/tests/parser/current/%s" % (repo, name)
        whole = reading(exe, path, "nodes")
        rows_out.append((name, "whole(nodes)", whole[0], len(whole[1]),
                         "BASE", whole[3].decode("utf-8", "replace")))
        for label, words in modes_for(path):
            got = reading(exe, path, "nodes", *words)
            ok = (got[0] == whole[0] and got[1] == whole[1] and got[2] == whole[2])
            m = re.search(rb"readings (\d+) equal (\d+)", got[3])
            counts_ok = bool(m) and m.group(1) == m.group(2)
            verdict = "EQUAL" if (ok and counts_ok) else "DIFF"
            if verdict == "EQUAL":
                equal_total += 1
            else:
                diff_total += 1
            detail = ""
            if verdict == "DIFF":
                detail = " exit %r vs %r; stdout %d vs %d bytes; stderr %r vs %r; parts=%r" % (
                    got[0], whole[0], len(got[1]), len(whole[1]),
                    got[2][:80], whole[2][:80], got[3][:100])
                with open("%s.%s.%s.diff.txt" % (prefix, name, label.replace(":", "_")), "wb") as d:
                    d.write(b"=== whole stdout ===\n" + whole[1] + b"\n=== delivery stdout ===\n" + got[1]
                            + b"\n=== whole stderr ===\n" + whole[2] + b"\n=== delivery stderr ===\n" + got[2]
                            + b"\n=== parts line ===\n" + got[3])
            rows_out.append((name, label, got[0], len(got[1]), verdict + counts_ok * " counts-equal",
                             got[3].decode("utf-8", "replace") + detail))
        # the A4 shape: the graph built whole and in parts, the prints compared
        off = modes_for(path)[1][0]
        got = check_reading(exe, path, "parts", off)
        verdict = "EQUAL" if (got[1].count(b"equal") >= 0 and b"FAIL" not in got[1] and got[0] == 0) else "DIFF"
        if verdict == "EQUAL":
            equal_total += 1
        else:
            diff_total += 1
        rows_out.append((name, "check parts offsets (A4)", got[0], 0, verdict,
                         got[1].decode("utf-8", "replace")[:200]))
    with open(prefix + ".tsv", "w", encoding="utf-8") as tsv:
        tsv.write("file\tmode\texit\tstdout-bytes\tverdict\tnote\n")
        for r in rows_out:
            tsv.write("%s\t%s\t%s\t%s\t%s\t%s\n" % r)
    print("DELIVERY MATRIX nodes: EQUAL %d, DIFF %d" % (equal_total, diff_total))
    for r in rows_out:
        if "DIFF" in r[4]:
            print("DIFF", r[0], r[1], r[2], r[5][:120])


if __name__ == "__main__":
    main()
