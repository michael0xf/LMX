# B3 cross-check: LOOSE upper bound. A line counts if it is indented OR the
# run sits inside a double-quoted span (odd number of " before it), and it
# contains 4 consecutive chars from {", =, *} — identical runs NOT required.
# The strict scan (identical runs) can only find a subset of these lines.
import os
import re

ROOT = r"C:/Nyasha_Planet/LMX"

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
LOOSE = re.compile(r'[="*]{4}')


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


def scan_loose(path):
    hits = []
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.rstrip("\r\n")
            indented = bool(re.match(r"^[ \t]", line))
            for m in LOOSE.finditer(line):
                s = m.start()
                inside = (line[:s].count('"') % 2) == 1
                if indented or inside:
                    hits.append((lineno, line[:70]))
                    break
    return hits


def main():
    for label, rel in SCOPES:
        fs = files_under(rel)
        if fs is None:
            print(f"{label}\tABSENT")
            continue
        nfiles = 0
        samples = []
        for p in fs:
            h = scan_loose(p)
            if h:
                nfiles += 1
                relp = os.path.relpath(p, ROOT).replace("\\", "/")
                for ln, s in h:
                    samples.append(f"{relp}:{ln}: {s.strip()[:80]}")
        print(f"{label}\tloose_files={nfiles}")
        for s in samples:
            print(f"    {s}")


if __name__ == "__main__":
    main()
