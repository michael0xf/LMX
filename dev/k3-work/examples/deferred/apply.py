#!/usr/bin/env python3
# deferred, forms 1 and 2 (examples, 25 December 2026; over 9685b27632): a declaration handed to an input written `@:` is a piece whether the receiver
# runs that input or not (LMX_semantics 7.7: passing it runs no initializer). Usage: apply.py KERNELFOLDER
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


# whether the actual at slot declares: a declaration cell, or a record with a name and a TYPE (`other :int 0`)
lay("""        state_slot_to_ref_ref_piece:
""", """        state_slot_to_int_declaring:
            state :@WalkState
            slot :@@
            return: int
            actual:
                arena :@KernelArena state\\arena
                if: Walk\\state_slot_to_ref_ref_piece\\declaration(state slot) != 0
                    return: 1
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\record
                    return: 0
                # a record under a name that does not spell its value declares that name (the writer of a literal asks the same)
                said :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                return: (cast: (int) (said != 0 && length(said) != 0U && Walk\\state_slot_to_int\\spelled(state slot) = 0))
        ---
        state_slot_to_ref_ref_piece:
""")

# a declaration handed to an input under `@:` that the method never names is not run and not read: nothing is written for it, the input holds nothing
lay("""                        if: taker != 0 && Walk\\state_group_name_to_int_piece\\handed(state group callee taker) != 0
""", """                        if: taker != 0 && Walk\\state_group_name_to_int_piece\\listed(state group 0 taker) != 0 && Walk\\state_method_reads_to_int\\method(state callee taker) = 0 && Walk\\state_slot_to_int_declaring\\actual(state target) != 0
                            i := i + 1U
                            continue
                        if: taker != 0 && Walk\\state_group_name_to_int_piece\\handed(state group callee taker) != 0
""")
lay("""                    # an input that the callee CALLS takes a PIECE: the actual is code, not a value; its record is made before the statement (state_slot_indent_text_to_int_piece)
""", """                    if: values[at] != 0 && Walk\\state_group_name_to_int_piece\\listed(state group 0 (cast: (@KernelLmx) names[at])) != 0 && Walk\\state_method_reads_to_int\\method(state state\\bind_callee (cast: (@KernelLmx) names[at])) = 0 && Walk\\state_slot_to_int_declaring\\actual(state values[at]) != 0
                        if: LowerOut\\text_char_to_int\\put(text '0') != 0
                            return: 2
                        at := at + 1U
                        continue
                    # an input that the callee CALLS takes a PIECE: the actual is code, not a value; its record is made before the statement (state_slot_indent_text_to_int_piece)
""")

open(folder / name, "w", newline="").write(text)
