#!/usr/bin/env python3
# repeated, the owner (examples, 25 December 2026), over kernel 217 (9685b27632) and apply_default.py. A method below the owner reads and writes the owner's repeated place as `(i)name`: its hidden
# formals are `lm_name`, `lm_lm_1_name`, and a call passes each. Usage: apply_default.py KERNELFOLDER, then apply_owner.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
name = "walk.lm2"
text = open(folder / name, newline="").read()
crlf = "\r\n" in text


def lay(old, new, count=1):
    global text
    if crlf:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == count, (old, text.count(old))
    text = text.replace(old, new)


# which of the places of one name this one is
lay("""        state_size_text_to_int:
""", """        state_places_name_size_to_size_t:
            state :@WalkState
            holder :@KernelLmx
            limit :size_t
            name :@KernelLmx
            return: size_t
            # how many of the places of holder before place number limit bear name: the number of that place among those of its name
            again:
                list :@PlaceList Walk\\state_places_ensure\\ensure(state holder)
                if: list = 0
                    return: 0U
                count :size_t 0U
                at :size_t 0U
                while: at < limit && at < list\\count
                    entry :@PlaceEntry (list\\entries + at)
                    if: entry\\name = name
                        count := count + 1U
                    at := at + 1U
                return: count
        ---
        state_size_text_to_int:
""")

# the lookup tells an owner's place apart
lay("""                if: into\\place = 2 && into\\owner = state\\group
                    return: 4
""", """                if: into\\place = 2 && into\\owner = state\\group
                    return: 4
                if: into\\place = 2 && into\\owner != 0 && into\\owner\\parent != 0
                    return: 5
""")
lay("""                if: asked != 1 && asked != 4
""", """                if: asked != 1 && asked != 4 && asked != 5
""", count=2)

# its text: the hidden formal of the owner's place, `lm_` before the word of the occurrence
lay("""                if: Walk\\state_size_text_to_int\\mark(state (cast: (size_t) (met\\asked - 1)) text) != 0
                    return: 2
""", """                if: asked = 5
                    owner :@KernelLmx met\\owner
                    while: owner != 0 && owner != state\\group && owner\\parent != 0 && Modifiers\\arena_name_to_int\\modifier(state\\arena Names\\arena_address\\lookup(state\\arena (cast: (@) owner))) != 0
                        owner := owner\\parent
                    above :@KernelLmx state\\group
                    while: above != 0 && above != owner
                        above := above\\parent
                    if: above = 0 || owner = state\\group || state\\flat = 0
                        return: Walk\\state_form_to_int\\note(state "occurrence_place" "An occurrence `(i)name` of a name that no local declares is not written yet in a method.")
                    if: LowerOut\\text_word_to_int\\add(text "lm_") != 0 || Walk\\state_size_text_to_int\\mark(state (cast: (size_t) (met\\asked - 1)) text) != 0 || LowerOut\\text_lmx_to_int\\add(text state\\wanted) != 0 || LowerOut\\text_word_to_int\\add(text "[0]") != 0
                        return: 2
                    return: 0
                if: Walk\\state_size_text_to_int\\mark(state (cast: (size_t) (met\\asked - 1)) text) != 0
                    return: 2
""")

# what a method below needs of its owner: the parts of `(i)name` stand inside the composite cell, and name the place too
lay("""                    if: field = Printer\\field\\frame || field = Printer\\field\\group || field = Printer\\field\\square || field = Printer\\field\\declaration || field = Printer\\field\\disabled_group || field = Printer\\field\\disabled_square""",
    """                    if: field = Printer\\field\\composite || field = Printer\\field\\frame || field = Printer\\field\\group || field = Printer\\field\\square || field = Printer\\field\\declaration || field = Printer\\field\\disabled_group || field = Printer\\field\\disabled_square""")

# the header of a method below the owner
lay("""                        if: LowerOut\\text_word_to_int\\add(text "lm_") != 0 || LowerOut\\text_lmx_to_int\\add(text state\\want_name) != 0 || LowerOut\\text_word_to_int\\add(text " :@") != 0
                            return: 2
""", """                        if: LowerOut\\text_word_to_int\\add(text "lm_") != 0 || Walk\\state_size_text_to_int\\mark(state Walk\\state_places_name_size_to_size_t\\again(state up index state\\want_name) text) != 0 || LowerOut\\text_lmx_to_int\\add(text state\\want_name) != 0 || LowerOut\\text_word_to_int\\add(text " :@") != 0
                            return: 2
""")

# what a call passes for it
lay("""                        if: hops != 0U && LowerOut\\text_word_to_int\\add(text "lm_") != 0
                            return: 2
                        if: LowerOut\\text_lmx_to_int\\add(text state\\want_name) != 0
                            return: 2
""", """                        if: hops != 0U && LowerOut\\text_word_to_int\\add(text "lm_") != 0
                            return: 2
                        if: Walk\\state_size_text_to_int\\mark(state Walk\\state_places_name_size_to_size_t\\again(state above index state\\want_name) text) != 0
                            return: 2
                        if: LowerOut\\text_lmx_to_int\\add(text state\\want_name) != 0
                            return: 2
""")

open(folder / name, "w", newline="").write(text)
