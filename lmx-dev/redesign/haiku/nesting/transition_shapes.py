"""Shape check of every transition reference on the rebuilt catalogue (scratch tool, read-only on the catalogue).

Each transition is one of: an adjacent call (same file, line and written path as a token call), a pointer reference
written with @ before its name, or unexplained. Transitions whose name is followed by a space and "(" are counted
separately, because the call counter does not treat that form as a call.
usage: transition_shapes.py TOKENS_TSV
"""
import sqlite3
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
DB = ROOT / "build2/lmx_dev/catalogue/catalogue.sqlite"
TOKENS = Path(sys.argv[1])
SEPARATORS = set(" \t")
NAME_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_")


def preceded_by_at(source: str, last: str) -> bool:
    start = 0
    while True:
        at = source.find(last, start)
        if at < 0:
            return False
        before = at - 1
        while before >= 0 and (source[before] in NAME_CHARS or source[before] in ("\\", " ", "\t")):
            before -= 1
        if before >= 0 and source[before] == "@":
            return True
        start = at + 1


def main() -> None:
    con = sqlite3.connect("file:" + DB.as_posix() + "?mode=ro", uri=True)
    files = {fid: path for fid, path in con.execute("SELECT id, path FROM file")}
    calls = set()
    for row in TOKENS.read_text(encoding="utf-8").splitlines()[1:]:
        f, l, p = row.split("\t")
        calls.add((f, int(l), p))
    shapes = Counter()
    unexplained = []
    cache = {}
    for name, line, fid in con.execute(
            "SELECT r.name, n.line, n.file FROM ref r JOIN node n ON n.id = r.node WHERE r.via = 'transition'"):
        path = files[fid]
        lines = cache.setdefault(path, (ROOT / path).read_text(encoding="utf-8").splitlines())
        src = lines[line - 1]
        last = name.split(chr(92))[-1]
        if any(f == path and l == line and (p == name or p.endswith(chr(92) + last) or name.endswith(chr(92) + p))
               for f, l, p in calls):
            shapes["adjacent call"] += 1
        elif preceded_by_at(src, last):
            shapes["@ pointer reference"] += 1
        elif (last + " (") in src:
            shapes["spaced form, not a call"] += 1
            unexplained.append((path.split("/")[-1], line, name))
        else:
            shapes["unexplained"] += 1
            unexplained.append((path.split("/")[-1], line, name))
    print(dict(shapes))
    print("listed:", len(unexplained))
    for item in unexplained[:12]:
        print("  ", item)


if __name__ == "__main__":
    main()
