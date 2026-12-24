#!/usr/bin/env python3
"""instrument_sites.py (helper, 24 December 2026): a COUNTING build of a tool's C, for a measurement only (not merged).

usage: instrument_sites.py IN_C OUT_C NAME_REGEX [NAME_REGEX ...]

Every call site (an indented `NAME(`, not a prototype or a definition) of a function whose name matches one of the regular
expressions is counted by SITE, with the name of the function that holds the call (the caller) and the name of the callee:
`(ct_at(K), NAME(args))`, where the close parenthesis is found by a scan that skips string and character literals.
At the normal end of the run the counts are written to the file named by CT_OUT (default ct_sites.txt), one line per site:
`<calls> <site> <caller> <callee>`. The added code only counts; the tool's output must not change.
"""
import re
import sys

DEF = re.compile(r"^(?:static\s+|const\s+|inline\s+|extern\s+)*[A-Za-z_][\w\s\*]*?\b([A-Za-z_]\w*)\s*\([^;]*$")
MAIN_DEF = re.compile(r"^int main\(int argc, char \*\* argv\)\s*$")


def close_paren(text, open_at):
    """the index of the parenthesis that closes the one at open_at, skipping string and character literals"""
    depth = 0
    i = open_at
    n = len(text)
    while i < n:
        c = text[i]
        if c == '"' or c == "'":
            quote = c
            i += 1
            while i < n and text[i] != quote:
                if text[i] == "\\":
                    i += 1
                i += 1
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("no closing parenthesis from %d" % open_at)


def main():
    src_path, out_path = sys.argv[1], sys.argv[2]
    patterns = [re.compile(p) for p in sys.argv[3:]]
    text = open(src_path, encoding="utf-8", errors="replace").read()
    lines = text.split("\n")
    # the caller of each line: the last definition at column zero before it
    caller_of_line = []
    current = "(top)"
    for line in lines:
        if line and not line[0].isspace() and not line.startswith("#") and not line.startswith("/*") and not line.endswith(";"):
            m = DEF.match(line)
            if m:
                current = m.group(1)
        caller_of_line.append(current)
    # the positions of the call sites, in order
    line_starts = [0]
    for line in lines:
        line_starts.append(line_starts[-1] + len(line) + 1)
    sites = []  # (position of the name, callee, caller)
    for pat in patterns:
        for m in re.finditer(r"(?<![A-Za-z0-9_])(" + pat.pattern + r")\(", text):
            pos = m.start()
            line_no = text.count("\n", 0, pos)
            if not lines[line_no][:1].isspace():
                continue  # a prototype or a definition, at column zero
            sites.append((pos, m.group(1), caller_of_line[line_no], m.end() - 1))
    sites.sort()
    # wrap from the end, so that the positions before stay valid
    wrapped = text
    for index in range(len(sites) - 1, -1, -1):
        pos, callee, caller, open_at = sites[index]
        close_at = close_paren(text, open_at)
        wrapped = wrapped[:pos] + "(ct_at(%d), " % index + wrapped[pos:close_at + 1] + ")" + wrapped[close_at + 1:]
    # the runtime: the counts table, the counter, the dump at the normal end of main
    wlines = wrapped.split("\n")
    last_include = max(i for i, line in enumerate(wlines) if line.startswith("#include"))
    main_at = [i for i, line in enumerate(wlines) if MAIN_DEF.match(line)]
    assert len(main_at) == 1, main_at
    wlines[main_at[0]] = "int ct_real_main(int argc, char ** argv)"
    table = ["static unsigned long ct_site_n[%d];" % max(1, len(sites)),
             "static const char *ct_site_caller[%d] = {" % max(1, len(sites))]
    table += ['    "%s",' % s[2] for s in sites] or ['    "",']
    table += ["};",
              "static const char *ct_site_callee[%d] = {" % max(1, len(sites))]
    table += ['    "%s",' % s[1] for s in sites] or ['    "",']
    table += ["};",
              "static int ct_at(int id) { ct_site_n[id]++; return 0; }",
              "static void ct_dump(void) {",
              "    const char *path = getenv(\"CT_OUT\");",
              "    FILE *f = fopen(path ? path : \"ct_sites.txt\", \"w\");",
              "    int i;",
              "    if (!f) { return; }",
              "    for (i = 0; i < %d; i++) { fprintf(f, \"%%lu %%d %%s %%s\\n\", ct_site_n[i], i, ct_site_caller[i], ct_site_callee[i]); }" % len(sites),
              "    fclose(f);",
              "}"]
    prelude = ["#include <stdio.h>", "#include <stdlib.h>"] + table
    out = wlines[:last_include + 1] + prelude + wlines[last_include + 1:]
    out += ["", "int main(int argc, char ** argv)", "{", "    int r = ct_real_main(argc, argv);", "    ct_dump();",
            "    return r;", "}", ""]
    open(out_path, "w", encoding="utf-8").write("\n".join(out))
    print("call sites counted %d" % len(sites))


if __name__ == "__main__":
    main()
