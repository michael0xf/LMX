"""A piece written into a field and called (fable_pc, WALK-NOTES-20261222.md section 78; opus: the interpreter's half in 229): the field
holds the address of the Structure of the written code; a call of the field runs that code in the nearest active frame of the method that
wrote it. With no such activation (new places from the graph, section 78 point 2) the call is refused by words: not written yet, as are
transfers out of such code. Compiled code refuses by words as before. Over apply_field.py. Usage: python3 -I apply_stored.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/interpreter.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)


# the record of a written code keeps the group of the method that wrote it (its frame may be gone later)
swap('''                made :@@ (cast: (@@) Memory\\count_size\\allocate(2U sizeof(@)))
                if: made = 0
                    return: 0
                made[0] := (cast: (@) slot)
                made[1] := (cast: (@) state\\frame)
''', '''                made :@@ (cast: (@@) Memory\\count_size\\allocate(3U sizeof(@)))
                if: made = 0
                    return: 0
                made[0] := (cast: (@) slot)
                made[1] := (cast: (@) state\\frame)
                made[2] := (cast: (@) state\\frame\\group)
''')

# a piece written into a field of a Structure is the Structure of its written code
swap('''                stored_now :int Interpreter\\state_type_record_value_to_int\\stored(state of_record record state\\answer)
                if: stored_now != Interpreter\\flows\\next || want = 0
''', '''                if: named = 0 && state\\codes_count != 0U && of_record = Types\\arena_to_ref_lmx\\pointer(arena)
                    code_at :size_t 0U
                    while: code_at < state\\codes_count
                        if: (cast: (ulonglong) (cast: (uintptr_t) state\\codes[code_at])) = state\\answer\\magnitude
                            one_code :@@ (cast: (@@) state\\codes[code_at])
                            written_cell :@@ (cast: (@@) one_code[0])
                            head :@KernelLmx Names\\arena_slot\\lookup(arena written_cell)
                            if: head = 0 || (Printer\\arena_name_word\\equals(arena head "@") = 0 && Printer\\arena_name_word\\equals(arena head "\\\\") = 0)
                                state\\answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) written_cell@))
                            break
                        code_at := code_at + 1U
                stored_now :int Interpreter\\state_type_record_value_to_int\\stored(state of_record record state\\answer)
                if: stored_now != Interpreter\\flows\\next || want = 0
''')

# whatever road names it, a call that hands a written code's Structure runs it as that code
swap('''            handed:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) actuals\\storage)
                count :size_t length(actuals)
''', '''            handed:
                arena :@KernelArena state\\arena
                if: state\\codes_count != 0U && length(actuals) = 0U
                    stored_call :int Interpreter\\state_node_to_int_stored\\run(state callee)
                    if: stored_call != -1
                        return: stored_call
                cells :@@ (cast: (@@) actuals\\storage)
                count :size_t length(actuals)
''')

swap('''        state_slot_to_ref_lmx_aimed:
            state :@InterpreterState
''', '''        # the written code whose Structure node is, run in the nearest active frame of the method that wrote it: -1 where node is no written code of this run
        state_node_to_int_stored:
            state :@InterpreterState
            node :@KernelLmx
            return: int
            run:
                at :size_t 0U
                while: at < state\\codes_count
                    entry :@@ (cast: (@@) state\\codes[at])
                    written_cell :@@ (cast: (@@) entry[0])
                    if: (cast: (@byte) written_cell@) != (cast: (@byte) node)
                        at := at + 1U
                        continue
                    owner :@InterpreterFrame state\\frame
                    while: owner != 0 && (cast: (@byte) owner\\group) != (cast: (@byte) entry[2])
                        owner := owner\\caller
                    if: owner = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "the method that wrote this code has no activation: a call of it then is not interpreted yet")
                    back :@InterpreterFrame state\\frame
                    kept_from :@InterpreterFrame state\\declare_from
                    kept_into :@InterpreterFrame state\\declare_into
                    kept_joining :@InterpreterFrame state\\joining
                    state\\frame := owner
                    state\\joining := back
                    ran :int Interpreter\\state_slot_to_int\\performed(state written_cell)
                    state\\joining := kept_joining
                    state\\declare_from := kept_from
                    state\\declare_into := kept_into
                    state\\frame := back
                    if: ran = Interpreter\\flows\\yielded || ran = Interpreter\\flows\\returned || ran = Interpreter\\flows\\leaving || (ran >= Interpreter\\flows\\redone && ran <= Interpreter\\flows\\retried_to)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a transfer out of code held in a field is not interpreted yet")
                    if: ran = Interpreter\\flows\\next
                        state\\answer\\state := Static\\states\\none
                    return: ran
                return: -1
        ---
        state_slot_to_ref_lmx_aimed:
            state :@InterpreterState
''')

p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied stored')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'stored-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    name = r.split('\t')[1]
    (tree / 'lmx-dev/kernel-3/tests').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/tests' / name).write_bytes((HERE / 'kernel-3/tests' / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('stored rows written')
