"""Compare the executable functions of two translated C closures: every function that is not part of the source graph.

usage: c_bodies.py OLD.c NEW.c [--keep-numbering]

A function definition is a line at column 0 that ends with `{`, up to the next line `}`. The source graph is built by
lm_fill_scope_*, lm_build_graph and lm_register_methods; it carries source positions and the written boundaries and is left out.
The translator numbers the locals of a function by position (`local_l_name_156_hash`); that number moves when lines are inserted,
so it is removed before the comparison unless --keep-numbering is given.
"""
import re
import sys
from pathlib import Path

GRAPH = re.compile(r"\b(lm_fill_scope_\d+|lm_build_graph|lm_register_methods)\b")
LOCAL = re.compile(r"(local_l_[A-Za-z0-9_]*?)_\d+_[0-9a-f]{12}\b")
SKIP_HEAD = ("typedef", "struct", "union", "enum", "static const", "#")


def functions(path, normalise):
    lines = Path(path).read_text(encoding="utf-8", errors="replace").split("\n")
    result = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if line and not line[0].isspace() and line.endswith("{") and not line.startswith(SKIP_HEAD):
            j = i + 1
            while j < len(lines) and lines[j] != "}":
                j += 1
            name = line.split("(")[0].split()[-1].lstrip("*") if "(" in line else line
            body = "\n".join(lines[i:j + 1])
            result.setdefault(name, []).append(LOCAL.sub(r"\1", body) if normalise else body)
            i = j
        i += 1
    return result


def main():
    keep = "--keep-numbering" in sys.argv
    old = functions(sys.argv[1], not keep)
    new = functions(sys.argv[2], not keep)
    code_old = {n: v for n, v in old.items() if not GRAPH.search(n)}
    code_new = {n: v for n, v in new.items() if not GRAPH.search(n)}
    only_old = sorted(set(code_old) - set(code_new))
    only_new = sorted(set(code_new) - set(code_old))
    different = sorted(n for n in set(code_old) & set(code_new) if code_old[n] != code_new[n])
    print("executable functions: old", len(code_old), "new", len(code_new), "| only old", len(only_old), "| only new", len(only_new),
          "| same name, different text:", len(different))
    for name in only_old[:5]:
        print("  only old:", name[:120])
    for name in only_new[:5]:
        print("  only new:", name[:120])
    for name in different[:5]:
        for x, y in zip(code_old[name][0].split("\n"), code_new[name][0].split("\n")):
            if x != y:
                print("  differs:", name[:80], "\n    old:", x[:160], "\n    new:", y[:160])
                break


if __name__ == "__main__":
    main()
