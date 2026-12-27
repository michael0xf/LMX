# apply_method_node.py KERNEL_FOLDER (slice S1 of WALK-NOTES-20261222.md, section 69, over join228): a method with no machine code keeps its node in every place of an
# interpreted frame and of the graph; words stay where machine code is needed: an actual of `c.…` and a signature input of a compiled method
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert s.count(old) == count, (name, old[:100], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
REFUSED = r'''return: Interpreter\state_rule_to_int\refuse(state "the address of a method that has no machine code here cannot go where its TYPE is lost")'''
edit("interpreter.lm2", [
# the place keeps the node
(r"""                    lost :longlong Interpreter\state_type_value_to_longlong\bare(state type value)
                    if: lost = -1LL
                        """ + REFUSED + r"""
                    if: lost != 0LL
                        address := (cast: (uintptr_t) lost)
""", r"""                    lost :longlong Interpreter\state_type_value_to_longlong\kept(state type value)
                    if: lost != 0LL
                        address := (cast: (uintptr_t) lost)
""", 1),
(r"""                    number :longlong Interpreter\state_type_value_to_longlong\bare(state type value)
                    if: number = -1LL
                        """ + REFUSED + r"""
                    if: number != 0LL
""", r"""                    number :longlong Interpreter\state_type_value_to_longlong\kept(state type value)
                    if: number != 0LL
""", 1),
(r"""                    lost :longlong Interpreter\state_type_value_to_longlong\bare(state type value)
                    if: lost = -1LL
                        return: 0
""", r"""                    lost :longlong Interpreter\state_type_value_to_longlong\kept(state type value)
""", 1),
(r"""                        number :longlong Interpreter\state_type_value_to_longlong\bare(state any method_side)
                        if: number = -1LL
                            """ + REFUSED + r"""
""", r"""                        number :longlong Interpreter\state_type_value_to_longlong\kept(state any method_side)
""", 1),
(r"""                    lost :longlong Interpreter\state_type_value_to_longlong\bare(state kind answer)
                    if: lost = -1LL
                        """ + REFUSED + r"""
""", r"""                    lost :longlong Interpreter\state_type_value_to_longlong\kept(state kind answer)
""", 1),
(r"""                        number :longlong Interpreter\state_type_value_to_longlong\bare(state kind answer)
                        if: number = -1LL
                            """ + REFUSED + r"""
""", r"""                        number :longlong Interpreter\state_type_value_to_longlong\kept(state kind answer)
""", 1),
# the words are now said only where machine code is needed, and name the ways to have it
(r"""                        c.snprintf(said 256U "the running program holds no machine code of a method whose address is taken as `@`: %.*s" (cast: (int) length(called)) (cast: (@char) called\storage))""",
 r"""                        c.snprintf(said 256U "the running program holds no machine code of a method that compiled code is given: %.*s (sys.compile with sys.endturn makes it)" (cast: (int) length(called)) (cast: (@char) called\storage))""", 1),
# the new asker beside `bare`
(r"""                    Memory\address\free(said)
                    return: -1LL
                return: (cast: (longlong) (cast: (uintptr_t) code))
""", r"""                    Memory\address\free(said)
                    return: -1LL
                return: (cast: (longlong) (cast: (uintptr_t) code))
            # THE SAME FOR A PLACE OF AN INTERPRETED FRAME OR OF THE GRAPH (WALK-NOTES-20261222.md, section 69, S1): a method with no machine code keeps its node there,
            # so no words are left behind; the machine code where the running program holds it, else 0
            kept:
                words :@char state\library_rule
                address :longlong Interpreter\state_type_value_to_longlong\bare(state type value)
                if: address = -1LL
                    state\library_rule := words
                    return: 0LL
                return: address
""", 1),
# an input of a SIGNATURE: compiled code calls it straight, so a method without machine code stands as words (`placed` of join228 answers 1); an input `@` is given the
# value as it goes, the node too (a walker of a graph hands a method node on)
(r"""                # an input of a signature whose method has no machine code: the callee is interpreted
                if: Calls\arena_formals_count_actuals_codes_to_int\placed(arena formals count actuals codes) != 0
                    Memory\address\free(actuals)
                    Memory\address\free(codes)
                    Memory\address\free(answered)
                    Memory\address\free(failed)
                    return: Interpreter\flows\next
""", r"""                # an input of a signature is called straight by compiled code: a method without machine code is refused by words (WALK-NOTES-20261222.md, section 69)
                if: Calls\arena_formals_count_actuals_codes_to_int\placed(arena formals count actuals codes) != 0
                    Memory\address\free(actuals)
                    Memory\address\free(codes)
                    Memory\address\free(answered)
                    Memory\address\free(failed)
                    return: Interpreter\state_rule_to_int\refuse(state "compiled code calls the method of its input straight, and this method has no machine code here (sys.compile with sys.endturn makes it)")
""", 1),
])
print("ok a method with no machine code keeps its node")
