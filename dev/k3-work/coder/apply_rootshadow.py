"""A method at the root takes the places of the root by the road of any group (17.3.9 and the paragraph after it): where
its caller has a name of its own, the caller still takes the root's place as a hidden formal and hands it on, instead
of the value of the graph (mac-opus's program: 75 for 79).

Delta over apply_rootcall.py, over the tree of 228 (need-shadow). Usage: python3 -I apply_rootshadow.py TREE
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


# the question who takes a place of the owner: a method at the root is its own reader, no group of the root stands for it. A bare name is looked for first: a call node bears the name
# of what it calls and is no method, so it is passed; a nearer method or group of that name is the one meant; else the one body of that name among the root's own cells
sub('''                found :@KernelLmx 0
                each :size_t 0U
                while: each < count
                    word :@KernelLmx Names\\arena_slot\\lookup(arena steps + each)
                    if: word = 0
                        return: 0
''', '''                found :@KernelLmx 0
                each :size_t 0U
                # a bare name is found as the call itself finds it: from the group of the method upward, never among the method's own statements
                if: state\\calls_alone != 0 && count = 1U && Names\\arena_slot\\lookup(arena steps) != 0 && node != 0 && node\\parent != 0 && Walk\\arena_group_name_to_int\\cut(arena node Names\\arena_slot\\lookup(arena steps)) = 0
                    called_word :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                    above :@KernelLmx node\\parent
                    nearer :int 0
                    while: nearer = 0 && above != 0 && above\\parent != 0 && (above != state\\code_root || Names\\arena_address\\lookup(arena (cast: (@) above)) != 0)
                        own_cells :@@ (cast: (@@) above\\storage)
                        own_at :size_t 0U
                        while: own_at < length(above)
                            if: Printer\\arena_place\\field(arena own_cells + own_at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena own_cells + own_at) = called_word
                                nearer := 1
                            own_at := own_at + 1U
                        above := above\\parent
                    if: nearer = 0 && above != 0
                        root_cells :@@ (cast: (@@) above\\storage)
                        root_at :size_t 0U
                        while: root_at < length(above)
                            if: Printer\\arena_place\\field(arena root_cells + root_at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena root_cells + root_at) = called_word
                                of_name :@KernelLmx (cast: (@KernelLmx) root_cells[root_at])
                                if: of_name != 0 && Records\\value\\type_of((cast: (@byte) of_name)) = Types\\arena_to_ref_lmx\\structure(arena) && length(of_name) != 0U && Unit\\state_slot_to_int\\holds_method(state root_cells + root_at) = 0
                                    return: Walk\\state_node_size_size_to_int_reach\\add(state of_name base 0U)
                            root_at := root_at + 1U
                while: each < count
                    word :@KernelLmx Names\\arena_slot\\lookup(arena steps + each)
                    if: word = 0
                        return: 0
''')
sub('''                return: Walk\\state_node_size_size_to_int_reach\\add(state Walk\\method_group_to_ref_lmx\\of(state found) base 0U)
''', '''                if: state\\calls_alone != 0 && (found\\parent\\parent = 0 || (found\\parent = state\\code_root && Names\\arena_address\\lookup(arena (cast: (@) state\\code_root)) = 0))
                    return: Walk\\state_node_size_size_to_int_reach\\add(state found base 0U)
                return: Walk\\state_node_size_size_to_int_reach\\add(state Walk\\method_group_to_ref_lmx\\of(state found) base 0U)
''')
sub('''                    if: Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @reading)) = 0
                        continue
                    if: (cast: (@byte) reading) != (cast: (@byte) group)
''', '''                    if: Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @reading)) = 0 && (reading\\parent != owner || (owner\\parent != 0 && (owner != state\\code_root || Names\\arena_address\\lookup(arena (cast: (@) owner)) != 0)))
                        continue
                    if: (cast: (@byte) reading) != (cast: (@byte) group)
''')
# a method of the root is its own body: its calls are read from it, those of a group from the methods it holds
sub('''                    if: Walk\\state_node_kind_mark_to_int_active\\called(state reading 1U base) != 0
                        answer := 1
''', '''                    if: Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @reading)) = 0
                        if: Walk\\state_node_size_size_to_int_reach\\calls(state reading base 0U) != 0
                            answer := 1
                    else:
                        if: Walk\\state_node_kind_mark_to_int_active\\called(state reading 1U base) != 0
                            answer := 1
''')
# the call of a method of the root: an input left out takes the value of the active frame of the SAME declaration. Where the name the caller sees is another declaration and the
# caller holds this one as a hidden formal, that formal is the place (17.3.9: the active value first, then the graph)
sub('''                                if: at < 64U && hidden_type != 0 && Walk\\arena_type_to_int\\array(arena hidden_type) = 0
                                    hidden := 1
''', '''                                if: at < 64U && hidden_type != 0 && Walk\\arena_type_to_int\\array(arena hidden_type) = 0
                                    hidden := 1
                        handed :int 0
                        if: active = 0 && hidden = 0 && sames <= 1U && state\\flat != 0 && state\\group != 0 && state\\group != group && (group\\parent = 0 || (group = state\\code_root && Names\\arena_address\\lookup(arena (cast: (@) group)) = 0))
                            handed_type :@KernelLmx Walk\\state_formal_to_ref_lmx\\declared(state formal_cell)
                            if: handed_type != 0 && Walk\\arena_type_to_int\\array(arena handed_type) = 0 && Walk\\state_owner_to_int_hidden\\taken(state group state\\group formal_name) != 0
                                handed := 1
                                if: LowerOut\\text_word_to_int\\add(text "lm_") != 0 || LowerOut\\text_lmx_to_int\\add(text formal_name) != 0 || LowerOut\\text_word_to_int\\add(text "[0]") != 0
                                    return: 2
''')
sub('''                        if: active = 0 && hidden = 0 && (needed[at] & 2) != 0
''', '''                        if: active = 0 && hidden = 0 && handed = 0 && (needed[at] & 2) != 0
''')
sub('''                        if: active = 0 && hidden = 0 && from_context = 0
''', '''                        if: active = 0 && hidden = 0 && handed = 0 && from_context = 0
''')
# the table of the needs: a statement of a method bears the name of what it calls and the look found that very statement; where a body of the name stands at the root, it is a call of it
sub('''                                    if: found != 0 && met_already = 0
                                        level_node := node
''', '''                                    if: found != 0 && (cast: (@byte) found) = (cast: (@byte) here@) && node\\parent != 0 && Walk\\arena_group_name_to_int\\cut(arena node word) = 0
                                        outer :@KernelLmx 0
                                        level_node := node\\parent
                                        while: outer = 0 && level_node != 0
                                            outer := Walk\\state_holder_name_to_ref_lmx\\level(state level_node word)
                                            level_node := level_node\\parent
                                        if: outer != 0 && outer\\parent != 0 && (outer\\parent\\parent = 0 || (outer\\parent = state\\code_root && Names\\arena_address\\lookup(arena (cast: (@) state\\code_root)) = 0))
                                            found := outer
                                    if: found != 0 && met_already = 0
                                        level_node := node
''')
# the look for a bare call's method that goes on into the root stops at an independent block, by the question the other names ask (LMX_semantics :260)
sub('''                if: state\\named = 0 && group = state\\group
                    above_level :@KernelLmx group\\parent
''', '''                if: state\\named = 0 && group = state\\group && Walk\\arena_group_name_to_int\\cut(arena group name) = 0
                    above_level :@KernelLmx group\\parent
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
# the interpreter: a method at the root takes the working value of the SAME declaration from its callers, not their own name of the same spelling
i = tree / 'lmx-dev/kernel-3/kernel/interpreter.lm2'
b3 = i.read_bytes()
v = b3.decode('utf-8').replace('\r\n', '\n')
old = '''                        kept_frame :@InterpreterFrame state\\frame
                        state\\frame := kept_frame\\caller
                        seen_by :@@ 0
                        if: Interpreter\\state_name_to_int\\selected(state name) = Interpreter\\flows\\next
                            seen_by := Interpreter\\state_name_to_ref_ref\\visible(state name)
                        state\\frame := kept_frame
                        if: seen_by != 0
                            source := (cast: (@byte) seen_by@)
'''
assert v.count(old) == 1, v.count(old)
v = v.replace(old, '''                        above_call :@InterpreterFrame state\\frame\\caller
                        held_by :@@ 0
                        while: above_call != 0 && held_by = 0
                            held_by := Interpreter\\frame_slot_name_to_ref_ref\\declared(above_call slot arena name)
                            if: held_by != 0
                                ready_there :int Interpreter\\state_from_found_to_int\\needed(state above_call held_by)
                                if: ready_there != Interpreter\\flows\\next
                                    return: ready_there
                                source := (cast: (@byte) held_by@)
                            above_call := above_call\\caller
''')
i.write_bytes(v.replace('\n', '\r\n' if b'\r\n' in b3 else '\n').encode('utf-8'))
print('applied rootshadow')
# the rows
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'rootshadow-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('rootshadow rows written')
