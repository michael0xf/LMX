#!/usr/bin/env python3
# the value of a declaration is taken whole or refused (examples, 26 December 2026; opus): an Array declared from a value whose piece is no written list, no written text and no Array to copy was left
# zeros where the piece was not an atom, a frame or a group (`p :[2][2]int (a .(0)* b)`: the grouped value is opened to what is inside, and the answer was 0). Now every value piece that is not taken
# is refused by words, with the name of the place; a comment and a mark are no piece of the value. Over 224 (a705e6c4e). Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / "walk.lm2"
text = open(p, newline="").read()


def lay(old, new):
    global text
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (old[:90], text.count(old))
    text = text.replace(old, new)


lay("""                        if: Printer\\arena_place\\field(arena given_cells + given_at) != Printer\\field\\string_mark
                            given_parts := given_parts + 1U
                            given_last := Walk\\state_grouped_to_ref_ref\\left(state given_cells + given_at)
""", """                        piece_kind :int Printer\\arena_place\\field(arena given_cells + given_at)
                        if: piece_kind != Printer\\field\\string_mark && piece_kind != Printer\\field\\comment && piece_kind != Printer\\field\\mark && piece_kind != Printer\\field\\disabled_group && piece_kind != Printer\\field\\disabled_square && piece_kind != Printer\\field\\disabled_mark
                            given_parts := given_parts + 1U
                            given_last := Walk\\state_grouped_to_ref_ref\\left(state given_cells + given_at)
""")

start = text.index("                    if: source_cell = 0 && chars_text = 0 && given_parts = 3U && given_last != 0 && (")
end = text.index("\n", start)
line = text[start:end].rstrip("\r")
assert text.count(line) == 1
text = text.replace(line, "                    if: source_cell = 0 && chars_text = 0 && given_parts >= 3U && given_last != 0")

lay("""                        return: Walk\\state_form_to_int\\note(state "an Array declared from a value that is no written list and no Array name" 0)
                if: source_cell != 0
""", """                        # the words are of the place, not of what an earlier reading of the value said
                        if: state\\ruled = 0
                            state\\form := 0
                            state\\form_sentence := 0
                            state\\wanted := name
                        return: Walk\\state_form_to_int\\note(state "an Array declared from a value that is no written list and no Array name" 0)
                if: source_cell != 0
""")

open(p, "w", newline="").write(text)
