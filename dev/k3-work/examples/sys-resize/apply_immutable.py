#!/usr/bin/env python3
# The second half of the sys.resize mend: `sys.resize` of an Array under `immutable` is refused in the words of 9.3.2 before the method runs (its body would end
# the program by c.abort); `sys.reserve` changes neither the length nor the values and takes it. Needs the sets of the modifiers (ModifierMarks, a part of 234):
# lay after apply.py and the modifier parts. One method is named, `resize`. Usage: apply_immutable.py KERNELFOLDER/kernel
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
t = t.replace("\r\n", "\n")


def swap(old, new):
    global t
    assert t.count(old) == 1, (old[:160], t.count(old))
    t = t.replace(old, new)


swap(r'''                state\received_count := kept_received
                if: flow = Interpreter\flows\next
                    if: holds_code != 0
                        Interpreter\state_frame_to_int\entered_block(state)
''', r'''                state\received_count := kept_received
                # `sys.resize` of an immutable Array refuses in words before the method runs (LMX_semantics 9.3.2)
                if: flow = Interpreter\flows\next && of_sys != 0 && sys_group != 0 && Printer\arena_name_word\equals(arena sys_group "resize") != 0
                    operand_at :size_t (cast: (size_t) (arena_first != 0))
                    if: operand_at < inputs && present[operand_at] != 0
                        operand_given :@StaticValue state\values + from + operand_at
                        operand_node :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) operand_given\magnitude))
                        # asked in the arena of the Thread, the one the method is given as `arena`
                        if: operand_node != 0 && ModifierMarks\arena_word_node_to_int\under(Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current()) ModifierMarks\words\immutable_word operand_node) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics 9.3.2)")
                if: flow = Interpreter\flows\next
                    if: holds_code != 0
                        Interpreter\state_frame_to_int\entered_block(state)
''')

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: sys.resize of an immutable Array is refused in words")
