#!/usr/bin/env python3
"""Item 6 v4 (v3 plus the faults check of groups, mac-haiku 26 December 2026; v3: the plain-head TYPE of a member through pointed(head), mac-haiku 26 December 2026), the group places of a catch, on kernel 223 (b194e2387), mac-haiku, 26 December 2026. Replaces v1 (apply_group.py),
which skipped a Frame's members: a member is an atom in the Frame's storage (builder arena_member_to_ref_ref: an atom declares its
own name), so v1 never counted it. Facts from mac-finder's reading of b194e2387 (walk.lm2:6958, 7012; layout.lm2:1090;
interpreter.lm2:5898-5912): a member's list entry has member_flag 1, its name is the declared name, its cell is its address in the
Frame's storage, and its head is the Frame's head word; the TYPE of a plain word such as int is the system TYPE (classify with no
structure; state_entry_to_ref_lmx\\typed on the interpreter side).
  walk.lm2         state_container_number_to_ref_ref\\place: the number-th list entry of the catch container; a member gives its name
                   and the TYPE of its head (0 where the head has levels or no TYPE is known); a declaration or record as before
  interpreter.lm2  state_container_to_int\\filled: every list entry in order; a member is filled with its name and the TYPE of
                   state_entry_to_ref_lmx\\typed; a declaration or record as before
Usage (from the repository root): python3 -B dev/k3-work/mac-haiku/catch-223/group/apply_group2.py KERNEL_DIR  (the kernel/ of a copy)
"""
import pathlib
import sys

K = pathlib.Path(sys.argv[1])
walk_p, interp_p = K / "walk.lm2", K / "interpreter.lm2"
walk, interp = walk_p.read_text(encoding="utf-8"), interp_p.read_text(encoding="utf-8")


def span(text, start, end_mark, last, label):
    if text.count(start) != 1 or text.count(end_mark) != 1:
        sys.exit(f"{label}: start {text.count(start)}, end {text.count(end_mark)}; expected 1 and 1")
    a = text.index(start)
    e = text.index(end_mark) + len(last)
    return a, e


W_START = "            place:\n                arena :@KernelArena state\\arena\n                cells :@@ (cast: (@@) container\\storage)\n"
W_END = "                return: 0\n        ---\n        state_name_taker_callee_serial_indent_text_to_int:\n"
a, e = span(walk, W_START, W_END, "                return: 0\n", "walk place")
W_NEW = r'''            place:
                arena :@KernelArena state\arena
                name@ := 0
                type@ := 0
                # the number-th place of the catch is the number-th place of the list an ordinary call makes from its container: a Frame's
                # member is one of them, named as declared, in its cell of the Frame, with the TYPE of the Frame's head (LMX_semantics :1834, :1859)
                list :@PlaceList Walk\state_places_ensure\ensure(state container)
                if: list = 0
                    return: 0
                if: number >= list\count
                    return: 0
                entry :@PlaceEntry (list\entries + number)
                cell :@@ entry\cell
                if: entry\member_flag != 0
                    name@ := entry\name
                    if: entry\levels = 0U
                        # classify gives no TYPE for a plain head (int) with status 0 (builder classify): the TYPE is the head's own, as the gate of the view takes it
                        member_status :int 0
                        member_type :@KernelLmx Walk\state_view_to_ref_lmx\classify(state entry\head @member_status 0 0 Walk\state_head_to_ref_lmx\base(state entry\head))
                        if: member_type = 0 && member_status = 0
                            member_type := Walk\state_head_to_ref_lmx\pointed(state entry\head)
                        if: member_status = 0
                            type@ := member_type
                    return: cell
                field :int Printer\arena_place\field(arena cell)
                if: field = Printer\field\declaration || field = Printer\field\record
                    named :@KernelLmx Names\arena_slot\lookup(arena cell)
                    if: field = Printer\field\declaration
                        Builder\arena_place_declared_to_ref_lmx\head(arena cell @named)
                    name@ := named
                    kept_found :@KernelLmx state\found
                    if: Walk\state_slot_to_int\kept(state cell) = 1
                        type@ := state\found
                    state\found := kept_found
                else:
                    name@ := entry\name
                return: cell
'''
walk = walk[:a] + W_NEW + walk[e:]

I_START = "            filled:\n                arena :@KernelArena state\\arena\n                cells :@@ (cast: (@@) container\\storage)\n"
I_END = "                return: Interpreter\\flows\\next\n        ---\n        state_structure_name_to_int:\n"
a2, e2 = span(interp, I_START, I_END, "                return: Interpreter\\flows\\next\n", "interpreter filled")
I_NEW = r'''            filled:
                arena :@KernelArena state\arena
                # the places of the catch are those of a call: the list the builder makes from its DATA, a Frame's members among them, in their order
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                list :@PlaceList 0
                if: walking != 0
                    list := Walk\state_places_ensure\ensure(walking container)
                if: list = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
                number :size_t 0U
                at :size_t 0U
                while: at < list\count
                    entry :@PlaceEntry (list\entries + at)
                    cell :@@ entry\cell
                    field :int Printer\arena_place\field(arena cell)
                    if: entry\member_flag != 0 || field = Printer\field\declaration || field = Printer\field\record
                        name :@KernelLmx 0
                        type :@KernelLmx 0
                        if: entry\member_flag != 0
                            name := entry\name
                            type := Interpreter\state_entry_to_ref_lmx\typed(state entry)
                        else:
                            if: field = Printer\field\declaration
                                head :@KernelLmx Builder\arena_place_declared_to_ref_lmx\head(arena cell @name)
                                if: head != 0
                                    type := Interpreter\state_word_to_ref_lmx\typed(state head)
                            else:
                                # `bad :int` is a record with no value, whose TYPE stands under it; a record that holds one is a place with a value of its own
                                name := Names\arena_slot\lookup(arena cell)
                                written_as :@KernelTypeFields (cast: (@KernelTypeFields) Records\value\type_of((cast: (@byte) (cell)@))\storage)
                                if: written_as\family != Types\arena_to_ref_lmx\absent_size(arena)
                                    return: Interpreter\state_rule_to_int\refuse(state "a place of a catch with a value of its own is not interpreted yet")
                                type := (cast: (@KernelLmx) (written_as\target)@)
                        if: type = 0 || name = 0
                            return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
                        flow :int Interpreter\flows\next
                        if: number < state\payload_count
                            record :@byte Interpreter\state_type_value_to_ref_byte\record(state type state\payload + number)
                            if: record = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
                            flow := Interpreter\state_slot_name_record_to_int\declare(state cell name record)
                        else:
                            flow := Interpreter\state_slot_type_name_to_int\bare(state cell type name)
                        if: flow != Interpreter\flows\next
                            return: flow
                        number := number + 1U
                    at := at + 1U
                if: number < state\payload_count
                    return: Interpreter\state_rule_to_int\refuse(state "a failure carries more values than its catch has places")
                return: Interpreter\flows\next
'''
interp = interp[:a2] + I_NEW + interp[e2:]

# ---- v4: the faults check of a catch's bodies (walk.lm2 state_slot_indent_text_to_int_faults): a Frame whose head is a TYPE, such as
# `int: code extra`, is a group of places (its gate of the places view is open, as the call takes it), not a handler; it is skipped
# like a declaration. Other cells keep the check. The same test for every reader: the places view (mac-opus, 26 December 2026).
FAULTS_OLD = ("                    if: field != Printer\\field\\frame || name = 0 || Builder\\arena_word_to_int\\statement(arena name) != 0 || Types\\arena_spelling\\system(arena name) != 0\n")
FAULTS_NEW = ("                    if: field = Printer\\field\\frame && name != 0 && Walk\\state_places_view_gate\\gate(state name 0U) != 0\n"
              "                        i := i + 1U\n"
              "                        continue\n"
              "                    if: field != Printer\\field\\frame || name = 0 || Builder\\arena_word_to_int\\statement(arena name) != 0 || Types\\arena_spelling\\system(arena name) != 0\n")
assert walk.count(FAULTS_OLD) == 1, walk.count(FAULTS_OLD)
walk = walk.replace(FAULTS_OLD, FAULTS_NEW, 1)
walk_p.write_text(walk, encoding="utf-8")
walk_p.write_text(walk, encoding="utf-8")
interp_p.write_text(interp, encoding="utf-8")
print("item 6 v2 (group places of a catch) applied to", K)
