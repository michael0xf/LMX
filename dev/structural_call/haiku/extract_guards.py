"""Extract the refusal conditions of the write route functions (FABLE-HAIKU-CONST-WRITE-GUARDS-20261129-02). Read-only.

Prints, for each named function (fn: NAME ... end: NAME), every line with `if:`, `while:`, `return:`, `throw` or `refuse`
with its file and line number, and the function's header line. Usage: python -I -B extract_guards.py [NAME ...]
"""
import re
import sys
from pathlib import Path

SRC = Path("C:/Nyasha_Planet/LMX/selfbuild/src/l2src")
FILES = ["lmx_graph.lm2", "lmx_graph_run.lm2", "lmx_graph_copy_owned.lm2", "lmx_merge_owned.lm2", "lmx_range.lm2",
         "l2_graph_tool.lm2", "l2_graph_build.lm2", "l2_graph_retype.lm2", "lmx_value_owned.lm2", "lmx_arena_refs.lm2"]
HEADER = re.compile(r"^fn:\s*([A-Za-z_]\w*)")
END = re.compile(r"^end:\s*([A-Za-z_]\w*)")
COND = re.compile(r"^\s*(if:|while:|return:|throw|refuse)")


def functions():
    for name in FILES:
        path = SRC / name
        if not path.exists():
            continue
        lines = path.read_text(encoding="utf-8").split("\n")
        current = None
        start = 0
        for i, line in enumerate(lines, 1):
            m = HEADER.match(line)
            if m:
                current, start = m.group(1), i
                continue
            e = END.match(line)
            if e and current and e.group(1) == current:
                yield name, current, start, i, lines[start - 1:i]
                current = None


def main():
    wanted = set(sys.argv[1:])
    for fname, fn, start, end, body in functions():
        if wanted and fn not in wanted:
            continue
        print(f"== {fname}:{start} fn {fn} ({end - start + 1} lines)")
        for k, line in enumerate(body, start):
            if COND.match(line) or "const" in line or "immutable" in line or "mark" in line:
                print(f"   {fname}:{k}: {line.strip()[:150]}")


if __name__ == "__main__":
    main()
