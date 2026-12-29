#!/usr/bin/env python3
"""patch-no-ulimit.py ACCEPTANCE_SCRIPT (haiku, 28 December 2026; opus: no ulimit -v for the qemu runs, the Android allocator reserves 8 GB of addresses, not of memory).

Only the copy of the acceptance script in the tree of the Android trial: the three tool-run lines lose their memory limit prefix
`ulimit -v $((4096 * 1024)) && ` (set by patch-bound.py). Idempotent: a second run finds no prefix and changes nothing. Exact replacements with asserts.
"""
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding="utf-8", newline="").read()
crlf = "\r\n" in text
text = text.replace("\r\n", "\n")
prefix = "ulimit -v $((4096 * 1024)) && "
count = text.count(prefix)
if count == 0:
    print("no prefix found: nothing to change (already patched or not patched by patch-bound)")
else:
    assert count == 3, ("not as expected", count)
    text = text.replace(prefix, "")
    if crlf:
        text = text.replace("\n", "\r\n")
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("memory prefix removed from the three tool-run lines")
