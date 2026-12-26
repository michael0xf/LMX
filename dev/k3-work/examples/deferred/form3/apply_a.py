#!/usr/bin/env python3
# form 3, the translator (examples, 25 December 2026; way A of fable_pc). Step 1: `step :@` is the input `@: step` declares, and takes code as it does.
# Usage: apply_a.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
name = "walk.lm2"
text = open(folder / name, newline="").read()
crlf = "\r\n" in text


def lay(old, new):
    global text
    if crlf:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)


lay("""                            member := member + 1U
                    at := at + 1U
                return: 0
        ---
        state_slot_name_to_int_piece:
""", """                            member := member + 1U
                    # `name :@` alone is the same declaration as `@: name`: a record of the name with no value, of TYPE @
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = name
                        typed :@KernelLmx Printer\\arena_record_part_to_ref_lmx\\text(arena Printer\\arena_slot_to_ref_byte\\recorded(arena cells + at) Printer\\part\\type 0U)
                        if: typed != 0 && Printer\\arena_name_word\\equals(arena typed "@") != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_slot_name_to_int_piece:
""")

lay("""                            member := member + 1U
                    at := at + 1U
                return: 0
        ---
        arena_name_to_int:
""", """                            member := member + 1U
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = name
                        typed :@KernelLmx Printer\\arena_record_part_to_ref_lmx\\text(arena Printer\\arena_slot_to_ref_byte\\recorded(arena cells + at) Printer\\part\\type 0U)
                        if: typed != 0 && Printer\\arena_name_word\\equals(arena typed "@") != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        arena_name_to_int:
""")

open(folder / name, "w", newline="").write(text)
