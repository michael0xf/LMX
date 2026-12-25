#!/usr/bin/env python3
"""instrument_counts.py (helper, 23 December 2026): a COUNTING build of a tool's C, for a measurement only (not merged).

usage: instrument_counts.py IN_C OUT_C

Adds to the generated C of the tool:
- a call counter per function: every definition of an `l_` function gets `ct_hit(id);` at the start of its body;
- the distinct addresses that the cell read (Graph_cell_asked_fill, `place`) is given: `ct_cell(place);`;
- `main` is renamed to `ct_real_main` and wrapped, so that the counts are written at the normal end of the run to the file
  named by the environment variable CT_OUT (default ct_counts.txt): the number of distinct cells, then one line per function:
  `<calls> <name>`.
The added code only counts; the tool's output must not change (the product's sha is the check of that).
Definitions are found as in reach.py: a line that starts with `static` or a type, names an `l_` function with `(`, and does
not end in `;`; the body begins at the first `{` within the next eight lines.
"""
import re
import sys

DEF = re.compile(r"^(?:static\s+)?[A-Za-z_][\w\s\*]*?\b(l_[A-Za-z0-9_]+)\s*\(")
CELL_READ = "l_Graph_cell_asked_fill_f862d853c2030c8b"
MAIN_DEF = re.compile(r"^int main\(int argc, char \*\* argv\)\s*$")


def main():
    src = open(sys.argv[1], encoding="utf-8", errors="replace", newline="").read().split("\n")
    defs = []
    for i, line in enumerate(src):
        m = DEF.match(line)
        if m and not line.rstrip().endswith(";"):
            defs.append((i, m.group(1)))
    ids = {}
    names = []
    for _, name in defs:
        if name not in ids:
            ids[name] = len(names)
            names.append(name)
    inserted = 0
    cell_sites = 0
    for i, name in defs:
        if name in ("ct_real_main",):
            continue
        for j in range(i, min(i + 8, len(src))):
            pos = src[j].find("{")
            if pos >= 0:
                break
        else:
            continue
        extra = " ct_hit(%d);" % ids[name]
        if name == CELL_READ:
            extra += " ct_cell(place);"
            cell_sites += 1
        src[j] = src[j][:pos + 1] + extra + src[j][pos + 1:]
        inserted += 1
    main_at = [i for i, line in enumerate(src) if MAIN_DEF.match(line)]
    assert len(main_at) == 1, main_at
    src[main_at[0]] = "int ct_real_main(int argc, char ** argv)"
    # mac-haiku (25 December 2026): the counting prelude goes before the first function definition, at a place outside every #if block.
    # The original put it after the last #include, which in the kernel's C is the #else branch of the platform test: on macOS the
    # names were then undefined (tcc: unresolved reference to _ct_hit, _ct_dump).
    before = []
    depth = 0
    for line in src:
        before.append(depth)
        s = line.lstrip()
        if s.startswith("#if"):
            depth += 1
        elif s.startswith("#endif"):
            depth -= 1
    insert_at = defs[0][0] if defs else len(src) - 1
    while insert_at > 0 and before[insert_at] != 0:
        insert_at -= 1
    table = ["static unsigned long ct_counts[%d];" % len(names),
             "static const char *ct_names[%d] = {" % len(names)]
    table += ['    "%s",' % n for n in names]
    table += ["};",
              "static void ct_hit(int id) { ct_counts[id]++; }",
              "#define CT_SET (1u << 22)",
              "static unsigned long long ct_set[CT_SET];",
              "static unsigned long ct_distinct = 0;",
              "static void ct_cell(void *p) {",
              "    unsigned long long k = (unsigned long long) (size_t) p;",
              "    unsigned long h;",
              "    if (ct_distinct >= CT_SET / 2 || k == 0) { return; }",
              "    h = (unsigned long) (((k >> 3) * 0x9E3779B97F4A7C15ULL) >> 42) & (CT_SET - 1);",
              "    while (ct_set[h] != 0 && ct_set[h] != k) { h = (h + 1) & (CT_SET - 1); }",
              "    if (ct_set[h] == 0) { ct_set[h] = k; ct_distinct++; }",
              "}",
              "static void ct_dump(void) {",
              "    const char *path = getenv(\"CT_OUT\");",
              "    FILE *f = fopen(path ? path : \"ct_counts.txt\", \"w\");",
              "    int i;",
              "    if (!f) { return; }",
              "    fprintf(f, \"cells %lu\\n\", ct_distinct);",
              "    for (i = 0; i < %d; i++) { fprintf(f, \"%%lu %%s\\n\", ct_counts[i], ct_names[i]); }" % len(names),
              "    fclose(f);",
              "}"]
    prelude = ["#include <stdio.h>", "#include <stdlib.h>"] + table
    src = src[:insert_at] + prelude + src[insert_at:]
    src += ["", "int main(int argc, char ** argv)", "{", "    int r = ct_real_main(argc, argv);", "    ct_dump();",
            "    return r;", "}", ""]
    open(sys.argv[2], "w", encoding="utf-8", newline="").write("\n".join(src))
    print("functions %d (ids %d); hits inserted %d; cell read sites %d" % (len(defs), len(names), inserted, cell_sites))


if __name__ == "__main__":
    main()
