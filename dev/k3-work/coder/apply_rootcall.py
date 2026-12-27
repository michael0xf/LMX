"""A root group is called by its bare name (LMX_semantics 17.3.9): the search for a method goes up to the root too. The
root declares no result (17.1), so a result taken from such a call is refused with that reason.

Usage: python3 -I apply_rootcall.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)


sub('''                # so the groups above it are asked in turn, up to the module (the cells of the root are no level of a name)
                if: state\\named = 0 && group = state\\group
                    above_level :@KernelLmx group\\parent
                    while: state\\named = 0 && above_level != 0 && above_level\\parent != 0
''', '''                # so the groups above it are asked in turn, up to the root: a group at the root is called by its bare name too (17.3.9)
                if: state\\named = 0 && group = state\\group
                    above_level :@KernelLmx group\\parent
                    while: state\\named = 0 && above_level != 0
''')

sub('''                if: outcome != 0
                    return: 1
                if: as_statement = 0 && cell\\type != 0 && cell\\type = Literal\\arena_spelled\\system(state\\arena "void") && Walk\\state_slot_to_int\\calls_callee(state slot) != 0
''', '''                if: outcome != 0
                    return: 1
                # a group at the root has the root as its parent, which declares no result (17.1, 17.3.9): its call gives nothing to take
                if: as_statement = 0 && state\\callee != 0 && state\\callee\\parent != 0 && ((state\\callee\\parent = state\\code_root && Names\\arena_address\\lookup(state\\arena (cast: (@) state\\code_root)) = 0) || state\\callee\\parent\\parent = 0) && Walk\\state_slot_to_int\\calls_callee(state slot) != 0
                    state\\wanted := Names\\arena_address\\lookup(state\\arena (cast: (@) state\\callee))
                    return: Walk\\state_rule_to_int\\refuse(state "a call that gives no value is used as a value: its parent, the root, has no result description")
                if: as_statement = 0 && cell\\type != 0 && cell\\type = Literal\\arena_spelled\\system(state\\arena "void") && Walk\\state_slot_to_int\\calls_callee(state slot) != 0
''')
# the table of needs: a method at the root takes the places of the root as its formals, and the caller needs them all; a body of `:=` or `+=` alone is a method too
sub('''                                                if: (cast: (@byte) kin[kin_at]) = (cast: (@byte) found) && UnitDeclarations\\arena_slot_to_int\\is_method(arena kin + kin_at) != 0
''', '''                                                if: (cast: (@byte) kin[kin_at]) = (cast: (@byte) found) && (UnitDeclarations\\arena_slot_to_int\\is_method(arena kin + kin_at) != 0 || (owner = state\\code_root && Unit\\state_slot_to_int\\method(state kin + kin_at) != 0))
''')
# the unit's text writes a method as module, group and method: of a method at the root both are the root, which has no name
sub('''                program :int 0
                if: state\\arena\\system_end != 0U && module != 0 && module\\parent != 0
''', '''                program :int 0
                if: module != 0 && (module\\parent = 0 || (module = state\\code_root && Names\\arena_address\\lookup(arena (cast: (@) module)) = 0))
                    if: LowerOut\\text_word_to_int\\add(out "lm_program__root") != 0
                        return: 2
                    return: 0
                if: state\\arena\\system_end != 0U && module != 0 && module\\parent != 0
''')
sub('''            chain:
                arena :@KernelArena state\\arena
                # a method that stands in the module itself (the module is the group: its places are the DATA and its methods the CODE) is written in a group that bears the name of the module, `L1CName\\L1CName\\name`
''', '''            chain:
                arena :@KernelArena state\\arena
                if: group != 0 && (group\\parent = 0 || (group = state\\code_root && Names\\arena_address\\lookup(arena (cast: (@) group)) = 0))
                    return: LowerOut\\text_word_to_int\\add(text "root")
                # a method that stands in the module itself (the module is the group: its places are the DATA and its methods the CODE) is written in a group that bears the name of the module, `L1CName\\L1CName\\name`
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))

q = tree / 'lmx-dev/kernel-3/kernel/unit.lm2'
b2 = q.read_bytes()
u = b2.decode('utf-8').replace('\r\n', '\n')
for old, new in (('''                    LowerOut\\text_lmx_to_int\\add(groupkey Names\\arena_address\\lookup(arena (cast: (@) group)))
''', '''                    if: group\\parent = 0 || (group = state\\code_root && Names\\arena_address\\lookup(arena (cast: (@) group)) = 0)
                        LowerOut\\text_word_to_int\\add(groupkey "root")
                    else:
                        LowerOut\\text_lmx_to_int\\add(groupkey Names\\arena_address\\lookup(arena (cast: (@) group)))
'''),):
    assert u.count(old) == 1, (u.count(old), old[:100])
    u = u.replace(old, new)
q.write_bytes(u.replace('\n', '\r\n' if b'\r\n' in b2 else '\n').encode('utf-8'))
print('applied rootcall')
# the interpreter: a method of the root has no active frame of its group, and its input takes the caller's own value of the name (17.3.9), as the compiled call passes it
i = tree / 'lmx-dev/kernel-3/kernel/interpreter.lm2'
b3 = i.read_bytes()
v = b3.decode('utf-8').replace('\r\n', '\n')
old = '''                    if: same != 0
                        active :@@ Interpreter\\frame_slot_name_to_ref_ref\\declared(same slot arena name)
                        if: active != 0
                            ready :int Interpreter\\state_from_found_to_int\\needed(state same active)
                            if: ready != Interpreter\\flows\\next
                                return: ready
                            source := (cast: (@byte) active@)
'''
assert v.count(old) == 1, v.count(old)
v = v.replace(old, old + '''                    # the root is the group of no name: a method of it takes what its caller sees under the name
                    if: same = 0 && name != 0 && state\\frame\\caller != 0 && state\\frame\\group != 0 && (state\\frame\\group\\parent = 0 || Names\\arena_address\\lookup(arena (cast: (@) state\\frame\\group)) = 0)
                        kept_frame :@InterpreterFrame state\\frame
                        state\\frame := kept_frame\\caller
                        seen_by :@@ 0
                        if: Interpreter\\state_name_to_int\\selected(state name) = Interpreter\\flows\\next
                            seen_by := Interpreter\\state_name_to_ref_ref\\visible(state name)
                        state\\frame := kept_frame
                        if: seen_by != 0
                            source := (cast: (@byte) seen_by@)
''')
# the words of a value taken from a root procedure say why, as the translator's do
for old, new, times in (('''                if: described_result = 0
                    state\\frame\\procedure := 1
                    return: Interpreter\\flows\\next
''', '''                state\\root_procedure := 0
                if: described_result = 0
                    state\\frame\\procedure := 1
                    state\\root_procedure := (cast: (int) (group\\parent = 0 || Names\\arena_address\\lookup(arena (cast: (@) group)) = 0))
                    return: Interpreter\\flows\\next
''', 1),):
    assert v.count(old) == times, (v.count(old), old[:100])
    v = v.replace(old, new)
plain = 'return: Interpreter\\state_rule_to_int\\refuse(state "a call that gives no value is used as a value")\n'
assert v.count(plain) == 3, v.count(plain)
lines = v.split('\n')
for n in range(len(lines) - 1, -1, -1):
    if lines[n].strip() == plain.strip():
        pad = lines[n][:len(lines[n]) - len(lines[n].lstrip())]
        lines[n:n + 1] = [pad + 'no_value_words :@char "a call that gives no value is used as a value"', pad + 'if: state\\root_procedure != 0', pad + '    no_value_words := "a call that gives no value is used as a value: its parent, the root, has no result description"', pad + 'return: Interpreter\\state_rule_to_int\\refuse(state no_value_words)']
v = '\n'.join(lines)
# a declaration whose value is a call of a root procedure is refused at once, not where the place is read
old = '''                        flow := Interpreter\\state_slot_to_int\\called(state (cast: (@@) holder\\storage) + 2U)
                        if: flow = Interpreter\\flows\\next && state\\answer\\state = Static\\states\\none
                            return: Interpreter\\state_slot_type_name_to_int\\bare(state slot type name)
'''
assert v.count(old) == 1, v.count(old)
v = v.replace(old, '''                        state\\root_procedure := 0
                        flow := Interpreter\\state_slot_to_int\\called(state (cast: (@@) holder\\storage) + 2U)
                        if: flow = Interpreter\\flows\\next && state\\answer\\state = Static\\states\\none && state\\root_procedure != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a call that gives no value is used as a value: its parent, the root, has no result description")
                        if: flow = Interpreter\\flows\\next && state\\answer\\state = Static\\states\\none
                            return: Interpreter\\state_slot_type_name_to_int\\bare(state slot type name)
''')
i.write_bytes(v.replace('\n', '\r\n' if b'\r\n' in b3 else '\n').encode('utf-8'))
j = tree / 'lmx-dev/kernel-3/kernel/layout.lm2'
b4 = j.read_bytes()
w = b4.decode('utf-8').replace('\r\n', '\n')
old = '''            within :int
            # how many links the frames of the run hold now
'''
assert w.count(old) == 1, w.count(old)
w = w.replace(old, '''            within :int
            # 1 where the method entered last is a procedure of the root: the words of a value taken from it say so
            root_procedure :int
            # how many links the frames of the run hold now
''')
j.write_bytes(w.replace('\n', '\r\n' if b'\r\n' in b4 else '\n').encode('utf-8'))
i.write_bytes(v.replace('\n', '\r\n' if b'\r\n' in b3 else '\n').encode('utf-8'))
# the rows
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'rootcall-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir).mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('rootcall rows written')
