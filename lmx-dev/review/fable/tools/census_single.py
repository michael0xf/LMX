"""Count single declarations `name :TYPE ...` and how many stand inside a branch or a loop.

From the repository root:

    python -B lmx-dev/review/fable/tools/census_single.py lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests

The count reads lines and indentation only.  A declaration is "inside a branch or a
loop" when one of its enclosing heads begins with `if:`, `else:`, `while:` or `for:`.
It is a measure of how often the form occurs, not a check of the sources.
"""
from pathlib import Path
import re
import sys

SINGLE = re.compile(r"^ +[A-Za-z_][A-Za-z_0-9]* :\S+( .*)?$")
BRANCH = ("if:", "else:", "while:", "for:")


def census(root: Path) -> None:
    files = sorted(root.glob("*.lm2"))
    singles = nested = 0
    first = None
    for path in files:
        heads: list[tuple[int, str]] = []
        for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            indent = len(line) - len(line.lstrip(" "))
            while heads and heads[-1][0] >= indent:
                heads.pop()
            if SINGLE.match(line):
                singles += 1
                if any(head.startswith(BRANCH) for _, head in heads):
                    nested += 1
                    if first is None:
                        first = "%s:%d" % (path.name, number)
            heads.append((indent, line.strip()))
    print("%s: %d files, %d single declarations, %d inside a branch or a loop (first: %s)"
          % (root.as_posix(), len(files), singles, nested, first))


for argument in sys.argv[1:]:
    census(Path(argument))
