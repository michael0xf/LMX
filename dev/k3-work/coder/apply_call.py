"""`call(@C)` and `call(@A @C)` on the interpreter road (LMX_semantics 7.2.2): `code` names the target, `args` the
material its inputs are filled from, matched to them in the ordinary way; a user method named `call` wins.

Usage: python3 -I apply_call.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/interpreter.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)


sub('''                if: callee = 0 || callee\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals labels)
''', '''                if: callee = 0 && Printer\\arena_name_word\\equals(arena word "call") != 0
                    return: Interpreter\\state_slot_to_int_call\\material(state slot)
                if: callee = 0 || callee\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals labels)
''')

sub('''        state_destination_source_to_int:
''', '''        # `call(@C)` and `call(@A @C)`, by names `call(args := @A, code := @C)`: the elements of A, named or not, fill the inputs of C as written actuals do
        state_slot_to_int_call:
            state :@InterpreterState
            slot :@@
            return: int
            material:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                code_cell :@@ 0
                args_cell :@@ 0
                first_cell :@@ 0
                second_cell :@@ 0
                plain :size_t 0U
                at :size_t 0U
                while: at < length(holder)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: field = Printer\\field\\comment || field = Printer\\field\\skip || field = Printer\\field\\mark || field = Printer\\field\\string_mark
                        at := at + 1U
                        continue
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: field = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) cells[at])
                        sides :@@ (cast: (@@) pair\\storage)
                        named :@KernelLmx Names\\arena_slot\\lookup(arena sides)
                        if: length(pair) != 2U || named = 0 || (Printer\\arena_name_word\\equals(arena named "code") = 0 && Printer\\arena_name_word\\equals(arena named "args") = 0)
                            return: Interpreter\\state_rule_to_int\\refuse(state "call has two parameters, code and args (LMX_semantics 7.2.2)")
                        if: Printer\\arena_name_word\\equals(arena named "code") != 0
                            code_cell := sides + 1U
                        else:
                            args_cell := sides + 1U
                        at := at + 1U
                        continue
                    if: plain = 0U
                        first_cell := cells + at
                    if: plain = 1U
                        second_cell := cells + at
                    plain := plain + 1U
                    at := at + 1U
                if: plain = 1U && code_cell = 0
                    code_cell := first_cell
                if: plain = 2U && code_cell = 0 && args_cell = 0
                    args_cell := first_cell
                    code_cell := second_cell
                if: code_cell = 0 || plain > 2U
                    return: Interpreter\\state_rule_to_int\\refuse(state "call runs the code it is given: call(@C) or call(@A @C)")
                flow :int Interpreter\\state_slot_to_int\\computed(state code_cell)
                if: flow != Interpreter\\flows\\next
                    return: flow
                aimed :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                if: aimed = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call through a null pointer")
                method :@KernelLmx 0
                if: Arena\\arena_address\\held_value(arena aimed) = 0
                    method := NativeRows\\arena_address_to_ref_lmx\\coded(arena (cast: (@) aimed))
                else:
                    if: Arena\\arena_address\\in_array(arena aimed) = 0 && Records\\value\\type_of(aimed) = Types\\arena_to_ref_lmx\\structure(arena)
                        method := (cast: (@KernelLmx) aimed)
                if: method = 0 || method\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                material_of :@KernelLmx 0
                if: args_cell != 0
                    flow := Interpreter\\state_slot_to_int\\computed(state args_cell)
                    if: flow != Interpreter\\flows\\next
                        return: flow
                    material_of := (cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))
                    if: material_of = 0 || Records\\value\\type_of((cast: (@byte) material_of)) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "args of call names a Structure: @A")
                else:
                    material_of := Graph\\arena_parent_count\\create(arena 0 0U)
                    if: material_of = 0
                        return: Interpreter\\flows\\memory
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state method material_of 0)
        ---
        state_destination_source_to_int:
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied call')
# the rows
HERE = pathlib.Path(__file__).resolve().parent
table = HERE / 'call-rows.tsv'
rows = [r for r in table.read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    (tree / 'lmx-dev/kernel-3/tests').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/tests' / f).write_bytes((HERE / 'kernel-3/tests' / f).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
b = q.read_bytes()
nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {line.split('\t')[0] for line in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('call rows written')
