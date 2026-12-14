#!/usr/bin/env python3
"""Write the layout records and the size operators without the C door.

    cnames.py ROOT [--apply]      ROOT holds kernel/ and tests/

  c.<record of layout.lm2>   ->  <record>        (a record of the layout registry is a type of the language)
  c.sizeof(...)              ->  sizeof(...)
  c.offsetof(...)            ->  offsetof(...)

Every edit is made on a name token at its exact (line, column). A C name that is not a layout record (memcpy, FILE,
pthread_t, LmxCallback ...) is left to the wrapper pass. Nothing is guessed from text: strings and comments are not tokens.
"""
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.setrecursionlimit(100000)


def boot(root):
    sys.path.insert(0, str(root / "lmx-dev/bootstrap"))


def sources_of(tree):
    files = sorted(list((tree / "kernel").glob("*.lm2")) + list((tree / "tests").glob("*.lm2")))
    common = Path(os.path.commonpath([p.parent for p in files]))
    return common, files


def main():
    tree = Path(sys.argv[1])
    apply = "--apply" in sys.argv
    repo = Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4])
    boot(repo)
    from syntax import parse_source
    common, files = sources_of(tree)
    texts = {p: p.read_text(encoding="utf-8-sig") for p in files}
    # the layout registry: the groups directly under the package `layout`
    layout_text = texts[tree / "kernel/layout.lm2"]
    layouts = set()
    for statement in parse_source(layout_text, "layout.lm2"):
        if statement.tokens and statement.tokens[0].text == "layout" and statement.tokens[1].text == ":":
            for child in statement.children:
                layouts.add(child.tokens[0].text)
    print("layout records:", len(layouts))
    edits = defaultdict(list)
    counts = Counter()

    def walk(statements, path):
        for st in statements:
            for tok in st.tokens:
                if tok.kind != "name" or not tok.text.startswith("c."):
                    continue
                name = tok.text[2:]
                if name in layouts:
                    kind = "record"
                elif name in ("sizeof", "offsetof"):
                    kind = name
                else:
                    continue
                counts[kind] += 1
                edits[path].append((tok.line, tok.column, tok.text, name))
            walk(st.children, path)

    for path, text in texts.items():
        walk(parse_source(text, str(path)), path)
    print(dict(counts), "| files:", len(edits))
    if not apply:
        return
    for path, items in edits.items():
        lines = texts[path].split("\n")
        for line, column, old, new in sorted(items, reverse=True):
            current = lines[line - 1]
            assert current[column - 1: column - 1 + len(old)] == old, (path, line, column, old)
            lines[line - 1] = current[: column - 1] + new + current[column - 1 + len(old):]
        path.write_bytes("\n".join(lines).encode("utf-8"))
    print("written:", len(edits), "files")


if __name__ == "__main__":
    main()
