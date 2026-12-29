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


# the builder: the number is not converted; the declaration keeps it as written
edit("builder.lm2", r'''                if: Records\value\type_of(tail) = Types\arena_to_ref_lmx\literal_spelling(arena)
                    held :@@ (cast: (@@) tail)
''', r'''                if: Records\value\type_of(tail) = Types\arena_to_ref_lmx\literal_spelling(arena)
                    # a pair that the actor's table converts by a receiver: no record is made, and the number stays as written
                    actor :@KernelArena arena
                    running :@KernelLmx Thread\ref_lmx\current()
                    if: running != 0
                        mine :@KernelArena Thread\item_to_ref_KernelArena\arena(running)
                        if: mine != 0 && mine\root != 0
                            actor := mine
                    own :@byte Literal\arena_literal\typed(arena tail)
                    if: own != 0 && ConversionTable\arena_from_to_to_ref\receiver(actor Records\value\type_of(own) type) != 0
                        return: 0
                    held :@@ (cast: (@@) tail)
''')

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
io.open(test, "w", encoding="utf-8", newline="").write(s)
print("ok a written number with a receiver is left to the declaration")
