#!/usr/bin/env python3
# slices (examples, 26 December 2026; opus): `part :[]int values[-1:4]` was read as a written list of three elements (-1, `:`, 4) and `values` was lost, so the C did not build. A square that bears a
# name is the index or the slice of that word, not a list: until the copy is written, the translator refuses it by words (the words that come out are those of the index, «A square suffix ...»). Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / "walk.lm2"
text = open(p, newline="").read()
old = """                if: square != 0
                    square_holder :@KernelLmx (cast: (@KernelLmx) square@)
"""
new = """                if: square != 0
                    # `values[1:4]` is a square that bears the word's name (`values[`, or `var[]` behind a complete item); a written list bears `[`
                    indexing :@KernelLmx Names\\arena_slot\\lookup(arena square)
                    if: indexing != 0 && length(indexing) > 1U && (((cast: (@char) indexing\\storage))[length(indexing) - 1U] = '[' || Walk\\lmx_text_to_int\\among(indexing "var[]") != 0)
                        LowerOut\\text_to_int\\release(element_text)
                        return: Walk\\state_form_to_int\\note(state "slice_value" "An index or a slice given as the value of an Array is not written yet.")
                    square_holder :@KernelLmx (cast: (@KernelLmx) square@)
"""
if "\r\n" in text:
    old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
assert text.count(old) == 1, text.count(old)
open(p, "w", newline="").write(text.replace(old, new))
