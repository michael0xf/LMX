# Compare the line numbering of Python (split on LF) with awk for a file: find the first line where the texts differ.
#   python -I line_check.py FILE
import io
import sys

data = io.open(sys.argv[1], encoding="utf-8", newline="").read()
lines = data.split("\n")
print("python lines", len(lines), "| CR alone", data.count("\r") - data.count("\r\n"), "| BOM", data.startswith("﻿"),
      "| formfeed", data.count("\f"), "| vertical tab", data.count("\v"), "| NEL", data.count("\x85"), "| U+2028", data.count(" "))
first = None
for number, line in enumerate(lines[:400], 1):
    if number in (2464, 2465):
        print(number, repr(line[:90]))
