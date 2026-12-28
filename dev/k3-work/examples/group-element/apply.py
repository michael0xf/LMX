#!/usr/bin/env python3
# `S\int[k]`: element k of the declaring group of TYPE `int` of S, on a path step (LMX_semantics :300, :426: the group is a dense `[n]int` under the name `int`).
# The k-th name the group declares, which S holds as its own field, is that element: the step is read as `int\NAME`. A literal index; another one is refused as before.
# Base: 6a9eb0ed1 (228). Usage: apply.py KERNELFOLDER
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


lay_in("walk.lm2", [
("""        state_slot_to_int_array:
""", """        state_square_name_to_ref_lmx:
            state :@WalkState
            container :@KernelLmx
            name :@KernelLmx
            body :@KernelLmx
            return: @KernelLmx
            # the step `int[` with its body `[k]`: the k-th name, from 0, that the declaring group of TYPE `int` of container declares; 0 where this is no such step
            member:
                arena :@KernelArena state\\arena
                if: container = 0 || name = 0 || body = 0 || length(name) < 2U || length(body) != 1U
                    return: 0
                # directly under `case:` a head that is a TYPE word names a branch Structure and no group (LMX_grammar.en.md :1148-1151)
                outer :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) container))
                if: outer != 0 && Printer\\arena_name_word\\equals(arena outer "case") != 0
                    return: 0
                chars :@char (cast: (@char) name\\storage)
                if: chars[length(name) - 1U] != '['
                    return: 0
                head :@KernelLmx Names\\arena_bytes_count\\intern(arena chars length(name) - 1U)
                if: head = 0 || Types\\arena_bytes_description\\get(arena (cast: (@char) head\\storage) length(head)) = 0
                    return: 0
                index :@@ (cast: (@@) body\\storage)
                if: Printer\\arena_place\\field(arena index) != Printer\\field\\literal
                    return: 0
                digits :@KernelLmx Names\\arena_slot\\lookup(arena index)
                if: digits = 0 || Printer\\arena_name\\composite(arena digits) != 0 || length(digits) = 0U || length(digits) > 9U
                    return: 0
                spelled :@char (cast: (@char) digits\\storage)
                number :size_t 0U
                d :size_t 0U
                while: d < length(digits)
                    if: spelled[d] < '0' || spelled[d] > '9'
                        return: 0
                    number := number * 10U + (cast: (size_t) (spelled[d] - '0'))
                    d := d + 1U
                cells :@@ (cast: (@@) container\\storage)
                at :size_t 0U
                while: at < length(container)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = head
                        group :@KernelLmx (cast: (@KernelLmx) cells[at])
                        seen :size_t 0U
                        m :size_t 0U
                        while: m < length(group)
                            declared :@KernelLmx Walk\\state_member_to_ref_lmx\\declared(state group m)
                            if: declared != 0
                                if: seen = number
                                    return: declared
                                seen := seen + 1U
                            m := m + 1U
                        return: 0
                    at := at + 1U
                return: 0
        ---
        state_slot_to_int_array:
"""),
("""                passed_word :@KernelLmx 0
                if: head_wanted != 0 && head_number = -2 && state\\headed_in = out\\container
                    passed_word := head_wanted
""", """                passed_word :@KernelLmx 0
                if: head_wanted != 0 && head_number = -2 && state\\headed_in = out\\container
                    passed_word := head_wanted
                if: field = Printer\\field\\square && out\\container != 0
                    element :@KernelLmx Walk\\state_square_name_to_ref_lmx\\member(state out\\container name (cast: (@KernelLmx) step@))
                    if: element != 0
                        passed_word := Names\\arena_bytes_count\\intern(arena (cast: (@char) name\\storage) length(name) - 1U)
                        name := element
                        state\\wanted := element
                        field := Printer\\field\\atom
"""),
])

lay_in("interpreter.lm2", [
("""                closing :@@ steps + length(holder) - 1U
                if: Interpreter\\state_slot_to_int\\subscript(state closing) != 0 && Interpreter\\state_slot_to_int\\behind_group(state closing) = 0
""", """                closing :@@ steps + length(holder) - 1U
                # `S\\int[k]`: element k of a declaring group of one TYPE is read as `int\\NAME`, before the step is taken for an element of an Array
                group_member :@KernelLmx 0
                if: base != 0 && Printer\\arena_place\\field(arena closing) = Printer\\field\\square
                    walking_square :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: walking_square != 0
                        group_member := Walk\\state_square_name_to_ref_lmx\\member(walking_square base Names\\arena_slot\\lookup(arena closing) (cast: (@KernelLmx) closing@))
                if: group_member = 0 && Interpreter\\state_slot_to_int\\subscript(state closing) != 0 && Interpreter\\state_slot_to_int\\behind_group(state closing) = 0
"""),
("""                    last :@KernelLmx Names\\arena_slot\\lookup(arena steps + length(holder) - 1U)
                    cells :@@ (cast: (@@) base\\storage)
                    at :size_t 0U
""", """                    last :@KernelLmx Names\\arena_slot\\lookup(arena steps + length(holder) - 1U)
                    if: group_member != 0
                        group_head := Names\\arena_bytes_count\\intern(arena (cast: (@char) last\\storage) length(last) - 1U)
                        last := group_member
                    cells :@@ (cast: (@@) base\\storage)
                    at :size_t 0U
"""),
])
