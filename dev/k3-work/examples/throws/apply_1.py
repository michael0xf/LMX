#!/usr/bin/env python3
# the failures of an operation, part 1 (examples, 26 December 2026; fable_pc THROWS-LISTS-OF-OPERATIONS-20261226): a call from the root asks for the callee's list before it refuses (an empty list:
# an ordinary call), and the list of an operator of the table of operations, `copy(@`[*]`\throws)`, is empty (what the machine performs declares no failure). Over b194e2387 (223). Usage: KERNELFOLDER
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


lay("""                if: state\\group = 0
                    return: Walk\\state_form_to_int\\note(state "throws entry (a call that can fail in the code of the root)" 0)
""", """                # the root declares nothing outward: a callee whose list is empty cannot fail, and is called as any other
                if: state\\group = 0
                    listless :c.FailureList sys.c\\zero(c.FailureList)
                    read_all :int Walk\\state_method_faults_to_int\\listed(state callee @listless)
                    named_count :size_t listless\\count
                    Memory\\address\\free(listless\\names)
                    if: read_all != 0
                        return: read_all
                    if: named_count != 0U
                        return: Walk\\state_form_to_int\\note(state "throws entry (a call that can fail in the code of the root)" 0)
""")

lay("""                                    target :@KernelLmx Walk\\state_method_slot_whole_to_ref_lmx\\described(state method (cast: (@@) copied\\storage) @whole)
""", """                                    if: Walk\\state_slot_to_int_machine\\operator(state (cast: (@@) copied\\storage)) != 0
                                        i := i + 1U
                                        continue
                                    target :@KernelLmx Walk\\state_method_slot_whole_to_ref_lmx\\described(state method (cast: (@@) copied\\storage) @whole)
""")

lay("""        state_holder_to_int_faults:
            state :@WalkState
""", """        # 1 where the target of `copy` is `@`op`\\throws` of an operator of the table of operations: its list is empty
        state_slot_to_int_machine:
            state :@WalkState
            slot :@@
            return: int
            operator:
                arena :@KernelArena state\\arena
                head :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || head = 0 || Printer\\arena_name_word\\equals(arena head "@") = 0 || length((cast: (@KernelLmx) slot@)) != 1U
                    return: 0
                inner :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                inner := Walk\\state_grouped_to_ref_ref\\left(state inner)
                step_word :@KernelLmx Names\\arena_slot\\lookup(arena inner)
                if: Printer\\arena_place\\field(arena inner) != Printer\\field\\frame || step_word = 0 || Printer\\arena_name_word\\equals(arena step_word "\\\\") = 0
                    return: 0
                way :@KernelLmx (cast: (@KernelLmx) inner@)
                if: length(way) != 2U
                    return: 0
                steps :@@ (cast: (@@) way\\storage)
                sign :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                last :@KernelLmx Names\\arena_slot\\lookup(arena steps + 1U)
                if: sign = 0 || last = 0 || Printer\\arena_name_word\\equals(arena last "throws") = 0
                    return: 0
                chars :@char (cast: (@char) sign\\storage)
                if: length(sign) >= 3U && chars[0] = '`' && chars[length(sign) - 1U] = '`'
                    sign := Names\\arena_bytes_count\\intern(arena chars + 1U length(sign) - 2U)
                row :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\ops sign)
                return: (cast: (int) (row != 0 && row\\kind != 0))
        ---
        state_holder_to_int_faults:
            state :@WalkState
""")

open(p, "w", newline="").write(text)
