"""A light check of the call paths of the groups that the given files declare: every `Group\\name\\…\\method(` names a chain
of names that its file declares, each one level deeper than the one before. Usage: paths_check.py <file> [<file> ...]

Shape of a file: `Group:` at column 0; under it names at 4, 8, 12 spaces and so on (`    sub:`, `        method:`,
`            deeper:`), each a line of its own that ends with the colon. A formal (`name :TYPE`), a `return:` line and a
control head (`if: …`, `else:`) are not names. A call path leaves out the group and ends with the last name."""
import re
from pathlib import Path
import sys

TOP = re.compile(r"^([A-Z][A-Za-z0-9]*):\s*$")
NAME = re.compile(r"^( *)([a-z][A-Za-z0-9_]*):\s*$")
CALL = re.compile(r"([A-Z][A-Za-z0-9]*)((?:\\[A-Za-z0-9_]+)+)\(")
BACKSLASH = chr(92)
# `return:` is a result line and `else:` a control head; `os`, `win` and `default` are the branches of the target, which a
# call path leaves out (Platform\target\name() is declared under os, win)
NOT_NAMES = {"return", "else", "os", "win", "default"}

texts = {name: Path(name).read_text(encoding="utf-8") for name in sys.argv[1:]}
declared: dict[str, set] = {}
for name, text in texts.items():
    group, stack = None, []
    for line in text.split("\n"):
        top = TOP.match(line)
        if top:
            group, stack = top.group(1), []
            declared.setdefault(group, set())
            continue
        found = NAME.match(line)
        if group is None or not found:
            continue
        depth = len(found.group(1))
        # every name-like line closes the names of its own depth and deeper, counted or not (a branch of the target is a level)
        stack = [entry for entry in stack if entry[0] < depth]
        if found.group(2) in NOT_NAMES:
            continue
        stack.append((depth, found.group(2)))
        declared[group].add(BACKSLASH.join(entry[1] for entry in stack))

bad = 0
for name, text in texts.items():
    for match in CALL.finditer(text):
        group, middle = match.group(1), match.group(2)
        if group not in declared:
            continue
        path = middle[1:]
        if path not in declared[group]:
            bad += 1
            line = text.count("\n", 0, match.start()) + 1
            print("%s:%d  %s%s%s(  is not declared as a chain of names" % (Path(name).name, line, group, BACKSLASH, path))
print("call paths not declared:", bad)
