#!/usr/bin/env python3
"""patch-bound.py ACCEPTANCE_SCRIPT (haiku, 28 December 2026; opus: the Android runs under qemu need the bound of 1500 s and more memory than 1212 MB).

Only the copy of the acceptance script in the tree of the Android trial is changed: the tool run's bound 900 -> 1500 s, its virtual memory limit
1212 -> 4096 MiB, both on the lines of the tool run only. The compile steps (TinyCC, 300 s, 1212 MiB) are not touched. Exact replacements with asserts.
"""
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding="utf-8", newline="").read()
crlf = "\r\n" in text
text = text.replace("\r\n", "\n")

pairs = [
    ('ulimit -v $((1212 * 1024)) && LMX_TOOL_RECIPE=', 'ulimit -v $((4096 * 1024)) && LMX_TOOL_RECIPE=', 1),
    ('ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL"', 'ulimit -v $((4096 * 1024)) && exec timeout 1500 "$TOOL"', 2),
    ('exec timeout 900 "$TOOL" > "$folder/tool.out"', 'exec timeout 1500 "$TOOL" > "$folder/tool.out"', 1),
]
for old, new, expected in pairs:
    count = text.count(old)
    assert count == expected, ("not as expected", old[:60], count, expected)
    text = text.replace(old, new)

if crlf:
    text = text.replace("\n", "\r\n")
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("bound patched in the copy: tool run 1500 s, memory 4096 MiB")
