#!/usr/bin/env python3
# label, one reading everywhere (examples, 25 December 2026; over apply.py): `label := name :TYPE value` is that in brackets, on a line of its own and in a
# vertical list alike (grammar :836; semantics :1253 «the same complete form»). Usage: apply.py KERNELFOLDER, then apply_line.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
name = "reader.lm2"
text = open(folder / name, newline="").read()
old = """                if: last != 0 && ops\\waiting = 0 && ops\\holder != 0 && (text[state\\open\\opened] = '(' || state\\open\\line = state\\line)
"""
new = """                if: last != 0 && ops\\waiting = 0 && ops\\holder != 0
"""
if "\r\n" in text:
    old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
open(folder / name, "w", newline="").write(text)
