#!/usr/bin/env python3
# `sys.thread(@G\H\Taker)`: the operand named by a path reaches the methods of the Structure it names, as `@Taker` does, so that a letter may name them.
# usage: python3 -I apply_threadpath.py TREE (over 224)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
def edit(name,pairs):
    p=K/name; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    s=b.decode('utf-8').replace('\r\n','\n')
    for old,new in pairs:
        assert s.count(old)==1,(name,s.count(old),old[:100])
        s=s.replace(old,new)
    p.write_bytes(s.replace('\n',nl).encode('utf-8'))
old='''                if: field = Printer\\field\\frame && word != 0 && Printer\\arena_name_word\\equals(arena word "@") != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    word := Names\\arena_slot\\lookup(arena (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage))
                else:
                    if: field != Printer\\field\\atom || word = 0 || Builder\\arena_word_to_size_t\\ats(arena word) = 0U || Builder\\arena_word_to_size_t\\ats(arena word) >= length(word)
                        return: 0
                    word := Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) + Builder\\arena_word_to_size_t\\ats(arena word) length(word) - Builder\\arena_word_to_size_t\\ats(arena word))
                if: word = 0
'''
new='''                # `@(A\\B)`, `@A\\B` and `@Name` name the Structure
                operand :@@ slot
                signed :int 0
                if: field = Printer\\field\\frame && word != 0 && Printer\\arena_name_word\\equals(arena word "@") != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    operand := (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                    signed := 1
                    word := Names\\arena_slot\\lookup(arena operand)
                if: Printer\\arena_place\\field(arena operand) = Printer\\field\\frame && operand@ != 0 && Operations\\list_node_to_int\\usage(state\\ops (cast: (@KernelLmx) operand@)) = 5
                    word := Walk\\state_path_name_to_ref_lmx\\joined(state (cast: (@KernelLmx) operand@) signed)
                else:
                    if: signed = 0
                        if: field != Printer\\field\\atom || word = 0 || Builder\\arena_word_to_size_t\\ats(arena word) = 0U || Builder\\arena_word_to_size_t\\ats(arena word) >= length(word)
                            return: 0
                        word := Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) + Builder\\arena_word_to_size_t\\ats(arena word) length(word) - Builder\\arena_word_to_size_t\\ats(arena word))
                if: word = 0
'''
p=K/'walk.lm2'; b=p.read_bytes(); s=b.decode('utf-8').replace('\r\n','\n')
assert s.count(old)==1,s.count(old)
group='''        # the names of a path joined by `\\`; where the path is written `@A\\B` its first word carries the sign
        state_path_name_to_ref_lmx:
            state :@WalkState
            path :@KernelLmx
            signed :int
            return: @KernelLmx
            joined:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) path\\storage)
                out :@LowerText LowerOut\\to_ref_text\\new()
                if: out = 0
                    return: 0
                steps :size_t 0U
                while: steps < length(path)
                    step :@KernelLmx 0
                    held :@@ cells + steps
                    bare :int 0
                    if: steps = 0U && Printer\\arena_place\\field(arena held) = Printer\\field\\frame && held@ != 0 && length((cast: (@KernelLmx) held@)) = 1U
                        headed :@KernelLmx Names\\arena_slot\\lookup(arena held)
                        if: headed != 0 && Printer\\arena_name_word\\equals(arena headed "@") != 0
                            held := (cast: (@@) ((cast: (@KernelLmx) held@))\\storage)
                            bare := 1
                    if: Printer\\arena_place\\field(arena held) = Printer\\field\\atom
                        step := Names\\arena_slot\\lookup(arena held)
                    if: step = 0 || (steps != 0U && LowerOut\\text_char_to_int\\put(out '\\\\') != 0)
                        LowerOut\\text_to_int\\release(out)
                        return: 0
                    from :size_t 0U
                    if: steps = 0U && signed = 0 && bare = 0
                        from := Builder\\arena_word_to_size_t\\ats(arena step)
                        if: from = 0U || from >= length(step)
                            LowerOut\\text_to_int\\release(out)
                            return: 0
                    if: LowerOut\\text_bytes_count_to_int\\add(out (cast: (@char) step\\storage) + from length(step) - from) != 0
                        LowerOut\\text_to_int\\release(out)
                        return: 0
                    steps := steps + 1U
                made :@KernelLmx Names\\arena_bytes_count\\intern(arena out\\bytes out\\used)
                LowerOut\\text_to_int\\release(out)
                return: made
        ---
'''
anchor='        # the methods of the Structure behind `@S`'
assert s.count(anchor)==1,s.count(anchor)
s=s.replace(old,new).replace(anchor,group+anchor)
p.write_bytes(s.replace('\n','\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
# the operand of `sys.thread` names a Structure, never a method: `@G\\H\\Taker`
b=p.read_bytes(); s=b.decode('utf-8').replace('\r\n','\n')
for old,new in [('if: state\\flat != 0 && Walk\\state_slot_to_int\\callable(state (cast: (@@) @named_method)) != 0\n                        referred :int',
                 'if: state\\flat != 0 && Walk\\state_slot_to_int\\callable(state (cast: (@@) @named_method)) != 0 && Walk\\arena_holder_to_int\\addressed(arena holder) != 2\n                        referred :int'),
                ('outcome :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) holder\\storage) held)\n                if: outcome = 0 && (kind = Operations\\kinds\\arithmetic',
                 'outcome :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) holder\\storage) held)\n                if: outcome = 0 && kind = Operations\\kinds\\address && held\\view != 0 && Walk\\arena_holder_to_int\\addressed(arena holder) = 2\n                    return: Walk\\state_form_to_int\\note(state "a place of a group of methods behind a pointer to its Structure" 0)\n                if: outcome = 0 && (kind = Operations\\kinds\\arithmetic')]:
    assert s.count(old)==1,(s.count(old),old[:90])
    s=s.replace(old,new)
p.write_bytes(s.replace('\n','\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
# the bare path `@G\H\Taker` as the operand of `sys.thread` is written as `@(G\H\Taker)` is; a path through a pointer into a group of methods is refused
b=p.read_bytes(); s=b.decode('utf-8').replace('\r\n','\n')
def sub(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:90])
    s=s.replace(old,new)
# the node resolver drops the sign of the first step there
sub('''                        if: step_name = 0 || (steps != 0U && LowerOut\\text_char_to_int\\put(spelled '\\\\') != 0) || LowerOut\\text_name_to_int\\add(spelled step_name) != 0
''','''                        if: steps = 0U && addressed = 2
                            held_first :@@ cells + steps
                            if: step_name = 0 && Printer\\arena_place\\field(arena held_first) = Printer\\field\\frame && held_first@ != 0 && length((cast: (@KernelLmx) held_first@)) = 1U
                                step_name := Names\\arena_slot\\lookup(arena (cast: (@@) ((cast: (@KernelLmx) held_first@))\\storage))
                            if: step_name != 0 && Builder\\arena_word_to_size_t\\ats(arena step_name) != 0U && Builder\\arena_word_to_size_t\\ats(arena step_name) < length(step_name)
                                signs_of :size_t Builder\\arena_word_to_size_t\\ats(arena step_name)
                                step_name := Names\\arena_bytes_count\\intern(arena (cast: (@char) step_name\\storage) + signs_of length(step_name) - signs_of)
                        if: step_name = 0 || (steps != 0U && LowerOut\\text_char_to_int\\put(spelled '\\\\') != 0) || LowerOut\\text_name_to_int\\add(spelled step_name) != 0
''')
# its TYPE
sub('''                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                    addressed :@KernelLmx (cast: (@KernelLmx) slot@)
''','''                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && slot@ != 0 && Walk\\state_thread_path_to_int\\bare(state slot) != 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := Types\\arena_item\\pointer(arena Walk\\state_owner_to_ref_lmx\\described(state Walk\\state_data_to_ref_lmx\\node(state slot 2)))
                    out\\open := 0
                    return: 0
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                    addressed :@KernelLmx (cast: (@KernelLmx) slot@)
''')
# and its text
sub('''                if: name != 0 && Walk\\lmx_text_to_int\\among(name "var[]") != 0
                    return: indexed_text()
''','''                if: Walk\\state_thread_path_to_int\\bare(state slot) != 0
                    reached_node :@KernelLmx Walk\\state_data_to_ref_lmx\\node(state slot 2)
                    held_callee :@KernelLmx state\\bind_callee
                    held_word :@KernelLmx state\\want_name
                    state\\bind_callee := state\\method
                    state\\want_name := Names\\arena_address\\lookup(arena (cast: (@) reached_node))
                    written_node :int Walk\\state_owner_text_to_int\\graph_node(state reached_node text)
                    state\\bind_callee := held_callee
                    state\\want_name := held_word
                    return: written_node
                if: name != 0 && Walk\\lmx_text_to_int\\among(name "var[]") != 0
                    return: indexed_text()
''')
sub('''                    model :@KernelLmx Walk\\state_data_to_ref_lmx\\node(state (cast: (@@) holder\\storage) Walk\\arena_holder_to_int\\addressed(arena holder))
                    if: model != 0
                        kept_callee_of :@KernelLmx state\\bind_callee
''','''                    model :@KernelLmx Walk\\state_data_to_ref_lmx\\node(state (cast: (@@) holder\\storage) Walk\\arena_holder_to_int\\addressed(arena holder))
                    if: model = 0 && Walk\\arena_holder_to_int\\addressed(arena holder) = 2 && Walk\\state_path_model_to_int\\grouped(state (cast: (@KernelLmx) (cast: (@@) holder\\storage)@)) != 0
                        return: Walk\\state_form_to_int\\note(state "a place of a group of methods behind a pointer to its Structure" 0)
                    if: model != 0
                        kept_callee_of :@KernelLmx state\\bind_callee
''')
groups='''        # 1 where the slot is the operand of `sys.thread` written as a path whose first step carries the sign, naming a Structure
        state_thread_path_to_int:
            state :@WalkState
            slot :@@
            return: int
            bare:
                arena :@KernelArena state\\arena
                if: slot = 0 || slot@ = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                path :@KernelLmx (cast: (@KernelLmx) slot@)
                head :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: head = 0 || Printer\\arena_name_word\\equals(arena head "\\\\") = 0 || length(path) < 2U || Walk\\arena_holder_to_int\\addressed(arena path) != 2
                    return: 0
                first :@@ (cast: (@@) path\\storage)
                word :@KernelLmx Names\\arena_slot\\lookup(arena first)
                signed :int 0
                if: Printer\\arena_place\\field(arena first) = Printer\\field\\atom && word != 0 && Builder\\arena_word_to_size_t\\ats(arena word) != 0U
                    signed := 1
                if: Printer\\arena_place\\field(arena first) = Printer\\field\\frame && word != 0 && Printer\\arena_name_word\\equals(arena word "@") != 0
                    signed := 1
                if: signed = 0
                    return: 0
                return: (cast: (int) (Walk\\state_data_to_ref_lmx\\node(state slot 2) != 0))
        ---
        # 1 where the path goes through a pointer place into a group of methods of its model
        state_path_model_to_int:
            state :@WalkState
            path :@KernelLmx
            return: int
            grouped:
                arena :@KernelArena state\\arena
                if: path = 0 || Records\\value\\type_of((cast: (@byte) path)) != Types\\arena_to_ref_lmx\\structure(arena) || length(path) < 2U
                    return: 0
                cells :@@ (cast: (@@) path\\storage)
                if: Printer\\arena_place\\field(arena cells) != Printer\\field\\atom
                    return: 0
                state\\wanted := Names\\arena_slot\\lookup(arena cells)
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                if: state\\wanted = 0 || Walk\\state_into_to_int\\find(state @met) != 1 || met\\cell = 0
                    return: 0
                model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_cell(state 0 met\\cell)
                steps :size_t 1U
                while: model != 0 && steps < length(path)
                    step :@KernelLmx 0
                    if: Printer\\arena_place\\field(arena cells + steps) = Printer\\field\\atom
                        step := Names\\arena_slot\\lookup(arena cells + steps)
                    if: step = 0
                        return: 0
                    model := Walk\\state_holder_name_to_ref_lmx\\level(state model step)
                    steps := steps + 1U
                if: model = 0
                    return: 0
                return: Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @model))
        ---
'''
sub('        # the methods of the Structure behind `@S`',groups+'        # the methods of the Structure behind `@S`')
p.write_bytes(s.replace('\n','\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied threadpath')
