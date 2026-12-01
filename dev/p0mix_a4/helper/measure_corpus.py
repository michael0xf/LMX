# Measures the corpus selected exactly as C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/a4_graph.py
# selects it (SUFFIXES line 16; walk + build2 skip + endswith at lines 57-63; sort at line 64), and
# reports size in bytes and line count per file (binary chunks; a line is terminated by LF).
#   python -I measure_corpus.py
import json
import os
import sys

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
ROOTS = [
    "C:/Nyasha_Planet/LMX/selfbuild/tools",
    "C:/Nyasha_Planet/LMX/selfbuild/src",
    "C:/Nyasha_Planet/LMX/tests/parser",
    "C:/Nyasha_Planet/LMX/selfbuild/tests",
    "C:/Nyasha_Planet/LMX/docs",
]
OUT_DIR = "C:/Nyasha_Planet/LMX/dev/p0mix_a4/helper"
CHUNK = 1 << 20


def measure(path):
    total = 0
    lines = 0
    with io_open(path) as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            total += len(block)
            lines += block.count(b"\n")
    return total, lines


def io_open(path):
    return open(path, "rb")


def main():
    files = []
    skipped_folders = 0
    for root in ROOTS:
        for folder, _, names in os.walk(root):
            if os.sep + "build2" in folder:
                skipped_folders += 1
                continue
            for name in names:
                if name.lower().endswith(SUFFIXES):
                    files.append(os.path.join(folder, name))
    files.sort()

    rows = []
    for path in files:
        size, lines = measure(path)
        rows.append((path.replace(os.sep, "/"), size, lines))

    total_files = len(rows)
    total_bytes = sum(r[1] for r in rows)
    total_lines = sum(r[2] for r in rows)
    counts = {
        "over_2000": sum(1 for r in rows if r[2] > 2000),
        "over_5000": sum(1 for r in rows if r[2] > 5000),
        "over_10000": sum(1 for r in rows if r[2] > 10000),
        "over_20000": sum(1 for r in rows if r[2] > 20000),
        "total_files": total_files,
        "total_bytes": total_bytes,
        "total_lines": total_lines,
    }

    with open(os.path.join(OUT_DIR, "sources.tsv"), "w", encoding="utf-8", newline="\n") as out:
        out.write("path\tbytes\tlines\n")
        for path, size, lines in rows:
            out.write("%s\t%d\t%d\n" % (path, size, lines))

    top = sorted(rows, key=lambda r: (-r[2], r[0]))[:40]
    with open(os.path.join(OUT_DIR, "top40.md"), "w", encoding="utf-8", newline="\n") as out:
        for path, size, lines in top:
            out.write("%s %d %d\n" % (path, size, lines))

    with open(os.path.join(OUT_DIR, "counts.json"), "w", encoding="utf-8", newline="\n") as out:
        json.dump(counts, out, indent=2)
        out.write("\n")

    print("SELECTION files %d | skipped build2 folders %d" % (total_files, skipped_folders))
    for root in ROOTS:
        per_root = [r for r in rows if r[0].lower().startswith(root.lower())]
        print("ROOT %s files %d bytes %d lines %d" % (
            root, len(per_root), sum(r[1] for r in per_root), sum(r[2] for r in per_root)))
    print("COUNTS " + json.dumps(counts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
