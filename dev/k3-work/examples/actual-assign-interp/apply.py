#!/usr/bin/env python3
# THE INTERPRETER'S HALF of an assignment inside an actual (LMX_semantics :1217, opus, 28 December): `f(1 + (v := 2))` writes the input `v` of the RECEIVING call and
# gives 2 to the expression; a `v` of the caller is not touched. As the translator does: the assignments below an actual whose name is an input of the callee are kept
# before the actual is computed; computed, each gives its input. Base: 229 (96304a03b) and what follows it. Usage: apply.py KERNELFOLDER
import pathlib, sys


def lay_in(name, pairs):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    if crlf:
        t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


lay_in("layout.lm2", [
("""            frame :@InterpreterFrame
            result :@StaticValue
""", """            frame :@InterpreterFrame
            # the assignments inside the actuals of the calls being made that give an input of the callee: the cell, the place of the input's value, its mark
            received_cells :@@
            received_into :@size_t
            received_marks :@@
            received_count :size_t
            result :@StaticValue
"""),
])

GROUP = """        state_slot_root_callee_inputs_to_int:
            state :@InterpreterState
            slot :@@
            root :@@
            named_in :@KernelLmx
            inputs :size_t
            from :size_t
            present :@byte
            own :size_t
            return: int
            # the assignments `v := e` below an actual where `v` is an input of the callee are kept, with the place of that input; only the parts of the expression are
            # walked: a call inside has its own inputs
            registered:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group
                    return: Interpreter\\flows\\next
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                if: node = 0
                    return: Interpreter\\flows\\next
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                cells :@@ (cast: (@@) node\\storage)
                if: field = Printer\\field\\frame
                    walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: walking = 0 || word = 0 || Operations\\list_name_to_ref_sign\\row(walking\\ops word) = 0
                        return: Interpreter\\flows\\next
                    if: Printer\\arena_name_word\\equals(arena word ":=") != 0 && length(node) = 2U && Printer\\arena_place\\field(arena cells) = Printer\\field\\atom
                        target :size_t Interpreter\\state_group_label_number_to_size_t\\position(state named_in Names\\arena_slot\\lookup(arena cells) 0U)
                        if: target < inputs
                            if: target = own
                                return: Interpreter\\state_rule_to_int\\refuse(state "the call gives one input twice")
                            if: Walk\\state_slot_guarded_to_int\\within(walking root slot 0) = 1
                                return: Interpreter\\state_rule_to_int\\refuse(state "a named input assigned where C decides whether it is computed")
                            if: state\\received_cells = 0
                                state\\received_cells := (cast: (@@) Memory\\count_size\\allocate(64U sizeof(@)))
                                state\\received_into := (cast: (@size_t) Memory\\count_size\\allocate(64U sizeof(size_t)))
                                state\\received_marks := (cast: (@@) Memory\\count_size\\allocate(64U sizeof(@)))
                            if: state\\received_cells = 0 || state\\received_into = 0 || state\\received_marks = 0
                                return: Interpreter\\flows\\memory
                            if: state\\received_count >= 64U
                                return: Interpreter\\state_rule_to_int\\refuse(state "more than 64 assignments inside the actuals of the calls being made are not interpreted yet")
                            state\\received_cells[state\\received_count] := (cast: (@) slot)
                            state\\received_into[state\\received_count] := from + target
                            state\\received_marks[state\\received_count] := (cast: (@) (present + target))
                            state\\received_count := state\\received_count + 1U
                at :size_t 0U
                while: at < length(node)
                    flow :int Interpreter\\state_slot_root_callee_inputs_to_int\\registered(state cells + at root named_in inputs from present own)
                    if: flow != Interpreter\\flows\\next
                        return: flow
                    at := at + 1U
                return: Interpreter\\flows\\next
        ---
"""

ASSIGNED_HEAD = """            assigned:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
"""

lay_in("interpreter.lm2", [
    ("        state_callee_actuals_labels_to_int:\n", GROUP + "        state_callee_actuals_labels_to_int:\n"),
    ("""                inputs :size_t Interpreter\\state_group_label_to_size_t\\inputs(state callee\\parent 0)
                present :@byte""", """                kept_received :size_t state\\received_count
                inputs :size_t Interpreter\\state_group_label_to_size_t\\inputs(state callee\\parent 0)
                present :@byte"""),
    ("""                            listed_as :@KernelLmx 0
""", """                            named_of :@KernelLmx callee\\parent
                            if: labels != 0
                                named_of := labels
                            flow := Interpreter\\state_slot_root_callee_inputs_to_int\\registered(state valued valued named_of inputs from present target)
                            if: flow != Interpreter\\flows\\next
                                at := at + 1U
                                continue
                            listed_as :@KernelLmx 0
"""),
    ("""                if: flow = Interpreter\\flows\\next
                    if: holds_code != 0
                        Interpreter\\state_frame_to_int\\entered_block(state)
""", """                state\\received_count := kept_received
                if: flow = Interpreter\\flows\\next
                    if: holds_code != 0
                        Interpreter\\state_frame_to_int\\entered_block(state)
"""),
    (ASSIGNED_HEAD, """            # -1 where the assignment gives no input of a call being made (LMX_semantics :1217)
            received:
                k :size_t state\\received_count
                while: k != 0U
                    k := k - 1U
                    if: state\\received_cells[k] = (cast: (@) slot)
                        node :@KernelLmx (cast: (@KernelLmx) slot@)
                        flow :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) node\\storage) + 1)
                        if: flow != Interpreter\\flows\\next
                            return: flow
                        mark :@byte (cast: (@byte) state\\received_marks[k])
                        if: mark@ != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "the call gives one input twice")
                        Memory\\destination_source_count\\copy(state\\values + state\\received_into[k], state\\answer, sizeof(StaticValue))
                        mark@ := 1
                        return: Interpreter\\flows\\next
                return: -1
""" + ASSIGNED_HEAD),
    ("""                want :int state\\wanted
                state\\wanted := 0
                if: length(holder) != 2U
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
""", """                want :int state\\wanted
                state\\wanted := 0
                if: length(holder) != 2U
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                if: state\\received_count != 0U && Printer\\arena_name_word\\equals(arena word ":=") != 0
                    given_to :int Interpreter\\state_slot_to_int\\received(state slot)
                    if: given_to >= 0
                        # an assignment asked for its value says that it gave it
                        if: given_to = Interpreter\\flows\\next && want = 1
                            state\\wanted := 2
                        return: given_to
"""),
])
