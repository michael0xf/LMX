# B3: count series of 4+ identical characters from {", =, *} that are NOT at
# column 0, i.e. on indented lines or inside double-quoted spans of a line.
# Scope: selfbuild/{src,tools,tests}, dev overlays (tree1c, leaf_writer l1_3,
# pointer_forms src/tools/s5), l1src, docs/spec. Files: .lm1 .lm2 .lm3 .lmx.
# Output: TSV (path, line, sample) + catalog table to stdout.
import os
import re

ROOT = r"C:/Nyasha_Planet/LMX"
OUT = os.path.join(ROOT, "dev/pointer_forms/helper/p2911/triple-quotes-series.tsv")

SCOPES = [
    ("selfbuild/src", "selfbuild/src"),
    ("selfbuild/tools", "selfbuild/tools"),
    ("selfbuild/tests", "selfbuild/tests"),
    ("dev/leaf_writer/opus/l1/tree1c", "dev/leaf_writer/opus/l1/tree1c"),
    ("dev/leaf_writer/sonnet/l1_3", "dev/leaf_writer/sonnet/l1_3"),
    ("dev/leaf_writer/helper/l1_3", "dev/leaf_writer/helper/l1_3"),
    ("dev/leaf_writer/haiku/l1_3", "dev/leaf_writer/haiku/l1_3"),
    ("dev/pointer_forms/sonnet/src", "dev/pointer_forms/sonnet/src"),
    ("dev/pointer_forms/sonnet/tools", "dev/pointer_forms/sonnet/tools"),
    ("dev/pointer_forms/sonnet/s5", "dev/pointer_forms/sonnet/s5"),
    ("dev/pointer_forms/helper/src", "dev/pointer_forms/helper/src"),
    ("dev/pointer_forms/helper/tools", "dev/pointer_forms/helper/tools"),
    ("dev/pointer_forms/helper/s5", "dev/pointer_forms/helper/s5"),
    ("dev/pointer_forms/haiku/src", "dev/pointer_forms/haiku/src"),
    ("dev/pointer_forms/haiku/tools", "dev/pointer_forms/haiku/tools"),
    ("dev/pointer_forms/haiku/s5", "dev/pointer_forms/haiku/s5"),
    ("l1src", "l1src"),
    ("docs/spec", "docs/spec"),
]

EXTS = {".lm1", ".lm2", ".lm3", ".lmx"}
SERIES = re.compile(r'([="*])\1{3,}')


def files_under(rel):
    base = os.path.join(ROOT, rel)
    if not os.path.isdir(base):
        return None
    out = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames.sort()
        for fn in sorted(filenames):
            if os.path.splitext(fn)[1].lower() in EXTS:
                out.append(os.path.join(dirpath, fn))
    return out


def scan(path):
    """Return list of (lineno, sample, series_count) for hit lines."""
    hits = []
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.rstrip("\r\n")
            indented = bool(re.match(r"^[ \t]", line))
            count = 0
            sample = None
            for m in SERIES.finditer(line):
                s = m.start()
                # inside quotes: odd number of double quotes before the series
                inside = (line[:s].count('"') % 2) == 1
                if indented or inside:
                    count += 1
                    if sample is None:
                        sample = line[:60]
            if count:
                hits.append((lineno, sample, count))
    return hits


def main():
    rows = []
    table = []
    total_scanned = 0
    for label, rel in SCOPES:
        fs = files_under(rel)
        if fs is None:
            table.append((label, "ABSENT", "-", "-"))
            continue
        total_scanned += len(fs)
        nfiles = 0
        nseries = 0
        for p in fs:
            h = scan(p)
            if h:
                nfiles += 1
                for lineno, sample, k in h:
                    nseries += k
                    relp = os.path.relpath(p, ROOT).replace("\\", "/")
                    rows.append((relp, lineno, sample))
        table.append((label, nfiles, nseries, len(fs)))

    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write("path\tline\tsample\n")
        for p, ln, s in rows:
            s = s.replace("\t", " ").replace("\r", " ")
            f.write(f"{p}\t{ln}\t{s}\n")

    print("catalog\tfiles_with_series\ttotal_series\tfiles_scanned")
    tf = ts = 0
    for label, a, b, c in table:
        print(f"{label}\t{a}\t{b}\t{c}")
        if isinstance(a, int):
            tf += a
            ts += b
    print()
    print(f"TOTAL files_with_series={tf} total_series={ts} files_scanned={total_scanned} tsv_rows={len(rows)}")
    print(f"TSV {OUT}")
    print()
    print("FIRST 30 FILES (path:line: sample):")
    seen = set()
    for p, ln, s in rows:
        if p in seen:
            continue
        seen.add(p)
        print(f"{p}:{ln}: {s}")
        if len(seen) >= 30:
            break


if __name__ == "__main__":
    main()
