"""The files of a list where the second count can find anything: a loose superset, by the text.

A file is kept where some name declared at the start of a line (`name :TYPE`, `name:`) is also written EARLIER in a value: after the colon
of a declaration or on the deeper lines under it; not as a step of a path and not as the name of a call's input. Comments and string literals are left out (a text inside a string is not translated).

    python3 -B prefilter.py LIST > KEPT        LIST: `path<TAB>entry`, paths from the root of the checkout
"""

import pathlib
import re
import sys

declared = re.compile(r"^\s*(?:\([^)]*\))?([A-Za-z_]\w*)\s*:(?!=)")
quoted = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'')
words = re.compile(r"(?<![\\\w])([A-Za-z_]\w*)(?!\w)(?!\s*:=)")
# heads of statements, not declarations
heads = {"if", "else", "while", "for", "return", "throws", "until", "retry", "test", "case", "switch", "cast", "include", "import", "sys", "c", "int", "char"}

kept = seen = 0
for line in open(sys.argv[1]):
    path = line.rstrip("\n").split("\t")[0]
    if not path or path.startswith("#"):
        continue
    seen += 1
    file = pathlib.Path(path)
    if not file.is_file():
        print("no file", path, file=sys.stderr)
        continue
    before = set()          # the names written in values: after the colon of a declaration, and on the deeper lines under a declaration with a value
    under = None            # the indentation of the last declaration that wrote something after its TYPE
    for text in file.read_text(errors="replace").splitlines():
        text = quoted.sub('""', text).split("#", 1)[0]
        if not text.strip():
            continue
        depth = len(text) - len(text.lstrip())
        here = declared.match(text)
        if here and here.group(1) not in heads:
            if here.group(1) in before:
                sys.stdout.write(line)
                kept += 1
                break
            rest = text[here.end():]
            before.update(words.findall(rest))
            under = depth if len(rest.split()) > 1 else None
        elif under is not None and depth > under:
            before.update(words.findall(text))
        else:
            under = None
print("files", seen, "kept", kept, file=sys.stderr)
