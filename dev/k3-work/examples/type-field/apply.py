#!/usr/bin/env python3
# `type(Record\first)`: the TYPE of a scalar field reached by a path (examples, 26 December 2026; mac-opus): the writer already reads it from the field's record (Records\value\type_of); only the walk's check
# refused all but an Array. Over 225 with texts/index-entry and mac-numbers' parts. Usage: apply.py KERNELFOLDER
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


# the field of the graph that a path of names reaches, told once for the check and for the writer: the owner's Structure and the field's cell; no pointer on the way
helper = """        # the field of the graph that the path at slot reaches without a pointer: the Structure that holds it into owner_into, its cell; 0 otherwise
        state_type_path_to_ref_ref:
            state :@WalkState
            slot :@@
            owner_into :@@KernelLmx
            return: @@
            field:
                arena :@KernelArena state\\arena
                owner_into@ := 0
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "\\\\") = 0
                    return: 0
                whole :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(whole) < 2U || Walk\\state_slot_to_int\\lexical(state slot) != 0
                    return: 0
                last :@@ (cast: (@@) whole\\storage) + length(whole) - 1U
                if: Printer\\arena_place\\field(arena last) != Printer\\field\\atom
                    return: 0
                # names only: a Structure by its name, its levels, the field; a pointer variable is no Structure and is not passed
                steps :@@ (cast: (@@) whole\\storage)
                kept_named :int state\\named
                owner :@KernelLmx 0
                at :size_t 0U
                while: at + 1U < length(whole)
                    if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom
                        owner := 0
                        break
                    step_name :@KernelLmx Names\\arena_slot\\lookup(arena steps + at)
                    state\\named := 0
                    if: at = 0U
                        owner := Walk\\state_name_to_ref_lmx\\structure(state step_name)
                    else:
                        owner := Walk\\state_holder_name_to_ref_lmx\\level(state owner step_name)
                    if: owner = 0 || state\\named != 1
                        owner := 0
                        break
                    at := at + 1U
                state\\named := kept_named
                if: owner = 0
                    return: 0
                kept_sought :@KernelLmx state\\wanted
                kept_seen :@KernelLmx state\\found
                state\\wanted := Names\\arena_slot\\lookup(arena last)
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\level := 2
                Walk\\state_container_limit_into_to_int\\scan(state owner (cast: (size_t) -1) @met)
                state\\wanted := kept_sought
                state\\found := kept_seen
                cell :@@ 0
                if: met\\hits = 1
                    cell := met\\cell
                if: cell = 0
                    return: 0
                owner_into@ := owner
                return: cell
        ---
        state_path_steps_name_to_ref_ref_array:
"""
lay("""        state_path_steps_name_to_ref_ref_array:
""", helper)

lay("""                given :@KernelLmx at\\type
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                if: outcome != 0
                    return: outcome
                if: given = 0 || Walk\\arena_type_to_int\\array(arena given) = 0 || Walk\\arena_type_to_int\\pointer(arena given) != 0
                    return: Walk\\state_form_to_int\\note(state "the TYPE of a value that is no Array, as a value" 0)
""", """                given :@KernelLmx at\\type
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                if: outcome != 0
                    return: outcome
                # a declared field of the graph reached by a path tells the TYPE its record holds (LMX_semantics 13.2); no value of it is read
                field_owned :@KernelLmx 0
                if: given = 0 || Walk\\arena_type_to_int\\array(arena given) = 0 || Walk\\arena_type_to_int\\pointer(arena given) != 0
                    if: given = 0 || Walk\\state_type_path_to_ref_ref\\field(state asked_slot @field_owned) = 0
                        return: Walk\\state_form_to_int\\note(state "the TYPE of a value that is no Array, as a value" 0)
""")

lay("""                    described_written :int Walk\\state_slot_text_to_int\\node(state operands text)
                    if: described_written != 0
                        return: described_written
""", """                    # a scalar field reached by a path: the address of its record, not its value
                    path_owner :@KernelLmx 0
                    path_cell_of :@@ Walk\\state_type_path_to_ref_ref\\field(state operands @path_owner)
                    described_written :int 0
                    if: path_cell_of != 0 && Walk\\state_array_cell_to_int\\kind(state path_cell_of) = 0
                        path_whole :@KernelLmx (cast: (@KernelLmx) operands@)
                        path_last :@@ (cast: (@@) path_whole\\storage) + length(path_whole) - 1U
                        described_written := Walk\\state_owner_slot_pointer_name_text_to_int\\read(state path_owner path_cell_of 0 Names\\arena_slot\\lookup(arena path_last) text)
                    else:
                        described_written := Walk\\state_slot_text_to_int\\node(state operands text)
                    if: described_written != 0
                        return: described_written
""")
open(p, "w", newline="").write(text)
