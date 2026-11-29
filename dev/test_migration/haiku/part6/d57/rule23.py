r"""Rule 23 transform for root reads main\data\NAME (SONNET-HAIKU-TESTMIG-20261129-57).

Int fields of the main area DATA that the root reads as main\data\NAME move into a named record Observed (created at the
top). Only the moved names are rewritten: main's body and the root use Observed\NAME for them.
Usage: python -I -B rule23.py <in file> <out file>
"""
import re
import sys
from pathlib import Path

BS = chr(92)
NL = chr(10)
WORD = "[A-Za-z_][A-Za-z_0-9]*"
ROOT_READ = re.compile("main" + re.escape(BS) + "data" + re.escape(BS) + "(" + WORD + ")")
FIELD = re.compile("^    int: (" + WORD + ") (-?[0-9]+)\s*$")
MAIN = re.compile("^\s*main:\s*$")
END_MAIN = re.compile("^\s*end: main\s*$")
AREA = re.compile("^@: \w+ \($|^@: \w+_case \($")


def rep(name):
    return lambda m: "Observed" + BS + name


def transform(text):
    lines = text.split(NL)
    reads = set(ROOT_READ.findall(text))
    m_idx = next((i for i, l in enumerate(lines) if MAIN.match(l)), None)
    if not reads or m_idx is None:
        return text, []
    start = max(i for i in range(m_idx) if AREA.match(lines[i]))
    moved, kept = [], []
    for i, l in enumerate(lines):
        mm = FIELD.match(l)
        if start < i < m_idx and mm and mm.group(1) in reads:
            moved.append((mm.group(1), mm.group(2)))
            continue
        kept.append(l)
    if not moved:
        return text, []
    names = [n for n, _ in moved]
    out, body = [], False
    for l in kept:
        if l.lstrip().startswith("#"):
            out.append(l)
            continue
        if MAIN.match(l):
            body = True
        s = l
        for n in names:
            s = re.sub("main" + re.escape(BS) + "data" + re.escape(BS) + n + "(?!\w)", rep(n), s)
        if body:
            for n in names:
                s = re.sub("(?<![\w" + re.escape(BS) + "])data" + re.escape(BS) + n + "(?!\w)", rep(n), s)
                s = re.sub("(?<![\w" + re.escape(BS) + "])" + n + "(?!\w)", rep(n), s)
        if END_MAIN.match(l):
            body = False
        out.append(s)
    top = 0
    while top < len(out) and out[top].lstrip().startswith("#"):
        top += 1
    idx = next((i for i, l in enumerate(out) if l.rstrip() == "@: Observed ("), None)
    if idx is not None:
        end = next(i for i in range(idx + 1, len(out)) if out[i].rstrip() == ")")
        present = {m.group(1) for m in (re.match(r"^\s*int: (" + WORD + ") ", out[i]) for i in range(idx + 1, end)) if m}
        add = ["    int: " + n + " " + v for n, v in moved if n not in present]
        out = out[:end] + add + out[end:]
    else:
        obs = ["@: Observed ("] + ["    int: " + n + " " + v for n, v in moved] + [")"]
        out = out[:top] + obs + out[top:]
    return NL.join(out), names


if __name__ == "__main__":
    src = Path(sys.argv[1]).read_text(encoding="utf-8")
    new, names = transform(src)
    Path(sys.argv[2]).write_text(new, encoding="utf-8", newline=NL)
    print("moved", names)
