# Six controls of slice 1c become cases of the parser suite (their prints are taken from the producer that runs
# before the slice and reviewed against the input; the slice changes no answer). The source text is read from the
# probe directory written before the run. A head whose content the base keeps as written is NOT pinned: it is an
# observation of the current P0, not an assertion of admission (Sol).
#   python -I suite_1c_cases.py REPO BASE_GRAPH EXPECTATIONS_JSON PROBE_DIR [--write]
import io
import json
import os
import re
import subprocess
import sys

AUTHORITY = ("Slice 1c (coder, 2026-11-28; CODER-SOL-DESIGN-G1C-20261128-01; the boundary by Sol and Astra): the "
             "repeated count of the line breaks of a bounded body is removed; the answer of the P0 does not change. "
             "The print is that of the producer before the slice (coder-g1b01), reviewed against the input")

CASES = [
    ("group_line_nested", "c03_nested"),
    ("group_line_break_in_string", "c04_break_in_string"),
    ("group_line_inside_and_after", "c05_inside_and_after"),
    ("group_line_multiline", "c06_group_multiline"),
    ("group_line_square", "c07_square_group"),
    ("call_line_multiline", "c09_call_multiline"),
]


def run(graph, path, *words):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return done.returncode, done.stdout.replace(b"\r\n", b"\n"), done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")


def main():
    repo, graph, expectations, probes = sys.argv[1:5]
    write = "--write" in sys.argv[5:]
    folder = os.path.join(repo, "tests", "parser", "current")
    data = json.load(io.open(expectations, encoding="utf-8"))
    known = {entry["path"] for entry in data}
    entries = []
    bad = 0
    for name, probe in CASES:
        rel_source = "tests/parser/current/" + name + ".lmx"
        rel_tree = "tests/parser/current/" + name + ".tree"
        source = os.path.join(folder, name + ".lmx")
        if os.path.exists(source) or os.path.exists(os.path.join(folder, name + ".tree")) or rel_source in known:
            print("EXISTS, skipped:", name)
            bad += 1
            continue
        text = io.open(os.path.join(probes, probe + ".lmx"), encoding="utf-8", newline="").read()
        code, out, err = run(graph, os.path.join(probes, probe + ".lmx"), "flags")
        if code != 0 or "P0 parse error" in err:
            print("NOT ACCEPTED by the base:", name, err[-120:])
            bad += 1
            continue
        print("== %s | `%s`" % (name, text.strip().replace("\n", " / ")))
        print(out.decode("utf-8", "replace").rstrip("\n"))
        entries.append((name, text, rel_source, rel_tree))
    print("cases %d | entries to add %d | problems %d" % (len(CASES), len(entries), bad))
    if not write or bad:
        print("nothing written")
        return 1
    for name, text, rel_source, rel_tree in entries:
        io.open(os.path.join(repo, rel_source), "w", encoding="utf-8", newline="\n").write(text)
        code, out, err = run(graph, os.path.join(repo, rel_source), "flags")
        lines = [line for line in out.split(b"\n") if not line.startswith(b"l2_eternal_driver:")]
        while lines and lines[-1] == b"":
            lines.pop()
        io.open(os.path.join(repo, rel_tree), "wb").write(b"\n".join(lines) + b"\n")
        data.append({"path": rel_source, "flags": True, "exit": 0, "authority": AUTHORITY, "stdout_file": rel_tree})
    io.open(expectations, "w", encoding="utf-8", newline="\n").write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("written: %d sources and prints, expectations %d entries" % (len(entries), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
