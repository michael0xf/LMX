# apply_receiver_constant.py TREE (after apply_receiver.py, over the 234 tree), plan 74 (a): a written number whose pair with the declared TYPE has a receiver is left as
# written by the builder and the declaration is computed: the receiver is called once when the declaration is run (fable_pc; semantics :191 - the builder runs no user code and
# puts no built-in rule in its place)
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def edit(name, old, new):
    path = os.path.join(kernel, name)
    s = io.open(path, "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")
    assert s.count(old) == 1, (name, s.count(old), old[:160])
    io.open(path, "w", encoding="utf-8", newline="").write(s.replace(old, new))


# the builder: the number is not converted; the declaration keeps it as written. A written number reaches `value` either as its spelling or already as the record of its
# own TYPE, so both are asked
edit("builder.lm2", r'''                if: Records\value\type_of(tail) = Types\arena_to_ref_lmx\literal_spelling(arena)
                    held :@@ (cast: (@@) tail)
''', r'''                # a pair that the actor's table converts by a receiver: no record is made, and the number stays as written
                own :@byte tail
                if: Records\value\type_of(tail) = Types\arena_to_ref_lmx\literal_spelling(arena)
                    own := Literal\arena_literal\typed(arena tail)
                if: own != 0 && Builder\arena_from_to_to_int\received(arena Records\value\type_of(own) type) != 0
                    return: 0
                if: Records\value\type_of(tail) = Types\arena_to_ref_lmx\literal_spelling(arena)
                    held :@@ (cast: (@@) tail)
''')

# a number that stands as a record of its own TYPE is made a record of the declared TYPE here: the same question before it is
edit("builder.lm2", r'''                numeric :@KernelLmx Types\item_to_ref_lmx\numeric(type)
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                if: numeric = Types\arena_to_ref_lmx\floating_class(arena) || (''', r'''                written_in :@KernelLmx Types\arena_record_to_ref_lmx\numeric(arena value)
                if: written_in != 0 && written_in != type && Builder\arena_from_to_to_int\received(arena written_in type) != 0
                    return: 0
                numeric :@KernelLmx Types\item_to_ref_lmx\numeric(type)
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                if: numeric = Types\arena_to_ref_lmx\floating_class(arena) || (''')

# the walk: such a declaration is computed, as one that holds a name or an expression
edit("walk.lm2", r'''                    if: field = Printer\field\atom || field = Printer\field\frame || field = Printer\field\group
                        return: 1
                    at := at + 1U
                return: 0
''', r'''                    if: field = Printer\field\atom || field = Printer\field\frame || field = Printer\field\group
                        return: 1
                    at := at + 1U
                # a number that the builder left as written because the actor converts it by a receiver
                if: length(declared) = 3U && cells[2] != 0
                    written_as :@byte (cast: (@byte) cells[2])
                    actor :@KernelArena arena
                    running :@KernelLmx Thread\ref_lmx\current()
                    if: running != 0
                        mine :@KernelArena Thread\item_to_ref_KernelArena\arena(running)
                        if: mine != 0 && mine\root != 0
                            actor := mine
                    if: Records\value\type_of(written_as) != type && ConversionTable\arena_from_to_to_ref\receiver(actor Records\value\type_of(written_as) type) != 0
                        return: 1
                return: 0
''')

# the interpreter: the declaration that is run converts its value by the row
edit("interpreter.lm2", r'''                if: Interpreter\state_type_value_to_int_route\none(state type state\answer) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the initial value to the declared TYPE")
''', r'''                initial_by :int Interpreter\state_type_value_to_int_route\received(state type state\answer)
                if: initial_by != Interpreter\flows\next
                    return: initial_by
                if: Interpreter\state_type_value_to_int_route\none(state type state\answer) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the initial value to the declared TYPE")
''')

# the test: a text read after the row converts a written number by the receiver too
test = os.path.join(tree, "lmx-dev", "kernel-3", "tests", "conversion_receiver.lm2")
s = io.open(test, "r", encoding="utf-8", newline="").read()
old = "        return: wrong\n"
assert s.count(old) == 1, s.count(old)
s = s.replace(old, "        # a written number: the builder leaves it, the declaration calls the receiver when it is run\n        if: ConversionReceiver\\text_expected\\gives(\"P:\\n    return: int\\n    run:\\n        v :double 7\\n        if: v = 3.0\\n            return: 30\\n        return: 70\\n\", (cast: (ulonglong) 30)) = 0\n            c.printf(\"a written number was not received\\n\")\n            wrong := wrong + 1\n" + old)

# a path from outside reads such a declaration's record and computes nothing: refused in the words of a computed declaration; the control before the row reads 7.0
path_text = r'''"P:\n    return: int\n    Inner:\n        a :double 7\n    ---\n    run:\n        if: P\\Inner\\a = 7.0\n            return: 30\n        return: 70\n"'''
words = r'''"the field is a computed declaration: a path reads its record and computes nothing (LMX_semantics, an explicit path)"'''
start = s.index("    text_expected:\n")
stop = s.index("    return: int\n    run:\n", start + len("    text_expected:\n") + s[start:].index("        gives:\n"))
refused = s[start:stop].replace("    text_expected:\n", "    text_refused:\n").replace("        expected :ulonglong\n", "        words :@char\n")
a = refused.index("            right :int (cast: (int) (flow = Interpreter\\flows\\returned")
b = refused.index("            Memory\\address\\free(value)\n", a)
refused = refused[:a] + "            right :int (cast: (int) (rule != 0 && Memory\\text\\measure(rule) = Memory\\text\\measure(words) && Memory\\left_right_count\\compare(rule words Memory\\text\\measure(words)) = 0))\n            if: right = 0\n                c.printf(\"flow %d\\n\" flow)\n                if: rule != 0\n                    Platform\\text\\line(rule)\n" + refused[b:]
s = s[:stop] + refused + s[stop:]
before = "        n :size_t length(sys.conversions)\n"
assert s.count(before) == 1
s = s.replace(before, "        if: ConversionReceiver\\text_expected\\gives(" + path_text + ", (cast: (ulonglong) 30)) = 0\n            return: 103\n" + before)
assert s.count(old) == 1
s = s.replace(old, "        if: ConversionReceiver\\text_refused\\gives(" + path_text + ", " + words + ") = 0\n            c.printf(\"a path read a computed declaration\\n\")\n            wrong := wrong + 1\n" + old)
io.open(test, "w", encoding="utf-8", newline="").write(s)
print("ok a written number with a receiver is left to the declaration")
