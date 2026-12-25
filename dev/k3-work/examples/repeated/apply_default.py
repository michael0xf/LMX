#!/usr/bin/env python3
# repeated, the default (examples, 25 December 2026), over apply.py and apply_inputs.py. An input that the call leaves out and whose name another input bears takes what a single input takes:
# the value of the active frame of the same declaration (a method that calls itself), else its own place of the graph. Usage: apply.py, apply_inputs.py, apply_default.py KERNELFOLDER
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


# whether the body names the input: `(i)name` names it too (its parts stand inside the composite cell)
lay("""                    if: named = 0 && (kind = Printer\\field\\frame || kind = Printer\\field\\group || kind = Printer\\field\\square || kind = Printer\\field\\declaration || kind = Printer\\field\\disabled""",
    """                    if: named = 0 && (kind = Printer\\field\\composite || kind = Printer\\field\\frame || kind = Printer\\field\\group || kind = Printer\\field\\square || kind = Printer\\field\\declaration || kind = Printer\\field\\disabled""")

# the refusal of part 3 goes away
start = text.index("                # an input whose name another one bears is not looked for under that name")
end = text.index("                # THE CHECKS OF THIS CALL: those of the DATA of the group", start)
text = text[:start] + text[end:]

# the active frame is asked for the occurrence, and written by its own word
lay("""                        state\\wanted := formal_name
                        active :int 0
                        met :c.NameHit sys.c\\zero(c.NameHit)
                        if: Walk\\state_into_to_int\\find(state @met) = 1
""", """                        state\\wanted := formal_name
                        active :int 0
                        met :c.NameHit sys.c\\zero(c.NameHit)
                        # two inputs of one name: this one is the number again, from 0, and the frame is asked for that occurrence
                        again :size_t 0U
                        sames :size_t 0U
                        other :size_t 0U
                        while: other < counted
                            if: names[other] = names[at]
                                sames := sames + 1U
                                if: other < at
                                    again := again + 1U
                            other := other + 1U
                        if: sames > 1U
                            met\\asked := (cast: (int) (again)) + 1
                        if: Walk\\state_into_to_int\\find(state @met) = 1
""")
lay("""                        if: active != 0
                            filled :int Walk\\state_slot_text_to_int\\named(state slot text)
                            if: filled != 0
                                return: filled
""", """                        if: active != 0 && sames > 1U
                            if: Walk\\state_size_text_to_int\\mark(state again text) != 0 || LowerOut\\text_name_to_int\\add(text formal_name) != 0
                                return: 2
                        if: active != 0 && sames <= 1U
                            filled :int Walk\\state_slot_text_to_int\\named(state slot text)
                            if: filled != 0
                                return: filled
""")

open(folder / name, "w", newline="").write(text)
