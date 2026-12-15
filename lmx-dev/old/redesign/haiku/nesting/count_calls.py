"""Independent call-site count over the kernel draft sources (scratch tool; no catalogue, no text search).

A call site is a token path name (\\ name)* with "(" written right after it, in the same line and column-adjacent. The start of a path
is the first name (the token before it is not a backslash). Strings and comments are not code. The count is by
token position, so calls nested in expressions are included.
usage: count_calls.py REPO_ROOT OUT_TSV
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "lmx-dev" / "bootstrap"))

from syntax import lex  # noqa: E402

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])


def is_name(token) -> bool:
    return token.kind == "name"


def is_punct(token, text: str) -> bool:
    return token.kind != "string" and token.text == text


def call_sites(source: str, rel: str):
    tokens = [t for t in lex(source, rel) if t.kind not in ("comment",)]
    sites = []
    i = 0
    while i < len(tokens):
        token = tokens[i]
        if is_name(token) and not (i > 0 and is_punct(tokens[i - 1], "\\")):
            j = i
            while j + 2 < len(tokens) and is_punct(tokens[j + 1], "\\") and is_name(tokens[j + 2]):
                j += 2
            last = tokens[j]
            if j + 1 < len(tokens) and is_punct(tokens[j + 1], "(") and tokens[j + 1].line == last.line                     and tokens[j + 1].column == last.column + len(last.text):
                path = "".join(tokens[k].text if tokens[k].kind == "name" else "\\" for k in range(i, j + 1))
                sites.append((token.line, path))
            i = j + 1
            continue
        i += 1
    return sites


def main() -> None:
    files = sorted(list((ROOT / "lmx-dev/kernel-draft/kernel").glob("*.lm2"))
                   + list((ROOT / "lmx-dev/kernel-draft/tests").glob("*.lm2")))
    total = 0
    per_file = Counter()
    rows = []
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        for line, text in call_sites(path.read_text(encoding="utf-8"), rel):
            total += 1
            per_file[rel] += 1
            rows.append((rel, line, text))
    with OUT.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("file\tline\tpath\n")
        for rel, line, text in rows:
            handle.write(f"{rel}\t{line}\t{text}\n")
    print("files", len(files), "call sites", total)


if __name__ == "__main__":
    main()
