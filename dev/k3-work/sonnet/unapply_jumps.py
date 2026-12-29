#!/usr/bin/env python3
# Takes part 6 of the SLJIT parts (apply_jumps.py: `l1_jump`, `l1_label`) out of a tree that holds it, for a 232 without it: the three replacements of apply_jumps.py
# done backwards. Without the part a method with these forms is refused by words again. usage: python3 -I unapply_jumps.py TREE
import pathlib

here = pathlib.Path(__file__).resolve().with_name("apply_jumps.py")
source = here.read_text(encoding="utf-8")
old = "assert text.count(old) == count, (text.count(old), count, old)\n    text = text.replace(old, new)"
assert source.count(old) == 1
source = source.replace(old, "assert text.count(new) == count, (text.count(new), count, new[:80])\n    text = text.replace(new, old)")
source = source.replace('print("applied jumps")', 'print("jumps taken out")')
exec(compile(source, str(here), "exec"))
