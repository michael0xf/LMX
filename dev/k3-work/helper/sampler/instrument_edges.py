#!/usr/bin/env python3
"""instrument_edges.py (helper, 23 December 2026): a COUNTING build of a tool's C, for a measurement only (not merged).

usage: instrument_edges.py IN_C OUT_C TARGET [TARGET ...]

TARGET is the exact name of an l_ function of the C (as the translator's C names it, with its hash). Every call site `NAME(`
of a target, and every call site of a caller of a target (one level up), is counted by the function whose body holds the call:
`NAME(` inside the body of F becomes `(ct_edge(ID_F, IDX_NAME), NAME)(`. The counts are written at exit to the file named by
the environment variable CT_EDGES, one line per pair: `caller callee count`. The added code only counts; the tool's output
must not change (the product's sha is the check of that).

Bodies are found as in instrument_counts.py (a definition line of an l_ function, its `{` within the next eight lines), and
their end by counting braces, skipping string and character literals and comments.
"""
import re
import sys

DEF = re.compile(r"^(?:static\s+)?[A-Za-z_][\w\s\*]*?\b(l_[A-Za-z0-9_]+)\s*\(")
INCLUDE = re.compile(r"^#include")
MAIN_DEF = re.compile(r"^int main\(int argc, char \*\* argv\)\s*$")


def close_of(lines, open_line, open_col):
    """The line index of the brace that closes the `{` at (open_line, open_col)."""
    depth = 0
    in_str = None
    in_block = False
    i = open_line
    while i < len(lines):
        line = lines[i]
        j = open_col if i == open_line else 0
        while j < len(line):
            ch = line[j]
            nxt = line[j + 1] if j + 1 < len(line) else ""
            if in_block:
                if ch == "*" and nxt == "/":
                    in_block = False
                    j += 2
                    continue
            elif in_str:
                if ch == "\\":
                    j += 2
                    continue
                if ch == in_str:
                    in_str = None
            else:
                if ch == "/" and nxt == "/":
                    break
                if ch == "/" and nxt == "*":
                    in_block = True
                    j += 2
                    continue
                if ch in "\"'":
                    in_str = ch
                elif ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        return i
            j += 1
        i += 1
    raise SystemExit("unclosed body from line %d" % (open_line + 1))


def bodies(lines):
    """(name, first line index of the body, last line index of the body) for every definition of an l_ function."""
    found = []
    i = 0
    while i < len(lines):
        m = DEF.match(lines[i]) if lines[i][:1] not in (" ", "\t") else None
        if m and not lines[i].rstrip().endswith(";"):
            for k in range(i, min(i + 8, len(lines))):
                pos = lines[k].find("{")
                if pos >= 0:
                    found.append((m.group(1), k, pos))
                    i = k
                    break
        i += 1
    spans = []
    for name, k, pos in found:
        spans.append((name, k, close_of(lines, k, pos)))
    return spans


def main():
    src, out = sys.argv[1], sys.argv[2]
    targets = sys.argv[3:]
    if not targets:
        raise SystemExit(__doc__)
    with open(src, encoding="utf-8", errors="replace") as f:
        lines = f.read().split("\n")
    spans = bodies(lines)
    names = []
    seen = set()
    for name, first, last in spans:
        if name not in seen:
            seen.add(name)
            names.append(name)
    index = {name: n for n, name in enumerate(names)}
    owner = [None] * len(lines)
    for name, first, last in spans:
        for k in range(first, last + 1):
            owner[k] = name
    for t in targets:
        if t not in index:
            raise SystemExit("target not defined in the C: %s" % t)
    # the level-one callers: the functions whose bodies call a target
    call_of = {}
    for t in targets:
        call_of[t] = re.compile(r"(?<![A-Za-z0-9_])%s\(" % re.escape(t))
    callers = []
    for name, first, last in spans:
        body = "\n".join(lines[first:last + 1])
        if any(call_of[t].search(body) for t in targets) and name not in targets and name not in callers:
            callers.append(name)
    table = list(targets) + [c for c in callers if c not in targets]
    tindex = {name: n for n, name in enumerate(table)}
    pattern = re.compile(r"(?<![A-Za-z0-9_])(%s)\(" % "|".join(re.escape(t) for t in table))
    sites = 0
    out_lines = []
    for k, line in enumerate(lines):
        if owner[k] is not None and line[:1] in (" ", "\t") and pattern.search(line):
            caller_id = index[owner[k]]

            def repl(m, caller_id=caller_id):
                nonlocal sites
                sites += 1
                return "(ct_edge(%d, %d), %s)(" % (caller_id, tindex[m.group(1)], m.group(1))
            line = pattern.sub(repl, line)
        out_lines.append(line)
    # the table and the dump, after the last include
    last_inc = max(i for i, line in enumerate(out_lines) if INCLUDE.match(line))
    block = [
        "#include <stdio.h>",
        "#include <stdlib.h>",
        "static unsigned long ct_edge_counts[%d][%d];" % (len(table), len(names)),
        "static const char *ct_target_names[%d] = {%s};" % (len(table), ", ".join('"%s"' % t for t in table)),
        "static const char *ct_caller_names[%d] = {%s};" % (len(names), ", ".join('"%s"' % n for n in names)),
        "static void ct_edge(int caller, int target) { ct_edge_counts[target][caller]++; }",
        "static void ct_edges_dump(void) {",
        "    const char *path = getenv(\"CT_EDGES\");",
        "    FILE *f = fopen(path ? path : \"ct_edges.txt\", \"w\");",
        "    int t; int c;",
        "    if (f == 0) return;",
        "    for (t = 0; t < %d; t++) { for (c = 0; c < %d; c++) {" % (len(table), len(names)),
        "        if (ct_edge_counts[t][c] != 0) fprintf(f, \"%s %s %lu\\n\", ct_caller_names[c], ct_target_names[t], ct_edge_counts[t][c]);",
        "    } }",
        "    fclose(f);",
        "}",
    ]
    out_lines[last_inc + 1:last_inc + 1] = block
    # the table is written by main's wrapper after the program's main returns: TinyCC does not run a constructor's atexit
    # registration in this build (the first counted run wrote no file), so the wrapper does it, as instrument_counts.py does
    if any(line == "int ct_real_main(int argc, char ** argv)" for line in out_lines):
        # the input is already a counting build of instrument_counts.py: its main wrapper writes the cells; the edges are
        # written by the same wrapper, after its own dump
        dumps = [i for i, line in enumerate(out_lines) if line == "    ct_dump();"]
        if len(dumps) != 1:
            raise SystemExit("the main wrapper of the counting build: %d dump lines" % len(dumps))
        out_lines[dumps[0]] = "    ct_dump();\n    ct_edges_dump();"
    else:
        main_at = [i for i, line in enumerate(out_lines) if MAIN_DEF.match(line)]
        if len(main_at) != 1:
            raise SystemExit("main definitions found: %d" % len(main_at))
        out_lines[main_at[0]] = "int ct_real_main(int argc, char ** argv)"
        out_lines += ["", "int main(int argc, char ** argv)", "{", "    int r = ct_real_main(argc, argv);",
                      "    ct_edges_dump();", "    return r;", "}"]
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(out_lines))
    print("targets %d (level one callers %d), functions %d, call sites counted %d"
          % (len(targets), len(table) - len(targets), len(names), sites))
    for t in table:
        print("  %s" % t)


if __name__ == "__main__":
    main()
