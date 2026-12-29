#!/usr/bin/env python3
# A REFERENCE IS NO STRUCTURE (opus, 29 December, row admit_c5_flat_letter: `xs[1] := @Other`, `xs :[2]Model`): with a Structure's name, path or element on the
# left, the group assignment took ANY pointer on the right and assigned the cells it pointed to; 232 refused. A call's answer (`copy(@B)`, `merge(...)`, a
# method) is the only expression whose pointer stands for the Structure; `@X`, `X@`, a pointer held by a name, a path or an element is a reference and is refused,
# in 232's words. A written group on the left is unchanged. Over base233. Usage: fix_address_value.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = r'''                else:
                    flow := Interpreter\state_slot_to_int\computed(state right)
                    if: flow != Interpreter\flows\next
                        return: flow
                    if: Interpreter\state_type_to_int\pointered(state state\answer\type) != 0 && state\answer\magnitude != 0ULL
                        given := (cast: (@KernelLmx) (cast: (uintptr_t) state\answer\magnitude))
'''
new = r'''                else:
                    # a Structure on the left takes a group or a call's answer, never a reference: `@X` written, a pointer held by a name, a path or an element
                    if: Printer\arena_place\field(arena cells) != Printer\field\group
                        answering :@@ right
                        if: Printer\arena_place\field(arena right) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena right) "\\") != 0
                            steps_of :@KernelLmx (cast: (@KernelLmx) right@)
                            answering := (cast: (@@) steps_of\storage) + (length(steps_of) - 1U)
                        called :@KernelLmx Names\arena_slot\lookup(arena answering)
                        if: Printer\arena_place\field(arena answering) != Printer\field\frame || called = 0 || Printer\arena_name_word\equals(arena called "@") != 0 || Printer\arena_name_word\equals(arena called "var@") != 0 || Interpreter\state_slot_to_int\subscript(state answering) != 0
                            return: Interpreter\state_rule_to_int\refuse(state "an assignment to a Structure of this form is not interpreted yet")
                    flow := Interpreter\state_slot_to_int\computed(state right)
                    if: flow != Interpreter\flows\next
                        return: flow
                    if: Interpreter\state_type_to_int\pointered(state state\answer\type) != 0 && state\answer\magnitude != 0ULL
                        given := (cast: (@KernelLmx) (cast: (uintptr_t) state\answer\magnitude))
'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: a reference is no Structure on the right of a Structure's assignment")
