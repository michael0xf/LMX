"""A text read by `sys.fromLmx` groups the operators that the READING actor has registered in `sys.operators` (plan 48 (a); apply_operatorstore.py
holds the table). At the start of a reading the Reader takes, from each record whose `template` writes `left` and `right` both 1, the path of the
method its `operation` holds; a registered path written between two operands is a sign of the highest expression priority, left to right, and the node
is headed by the path; the walk and the interpreter call the method that head names. A text does not register for itself (the author: an operator is not
used in the text that defines it). Over apply_operatorstore.py. Usage: python3 -I apply_operatorread.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])


def edit(name, pairs):
    import os
    if os.environ.get('ONLY') and name.split('.')[0] not in os.environ['ONLY'].split(','):
        return
    p = tree / 'lmx-dev/kernel-3/kernel' / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


edit('layout.lm2', [
    ('''            block_level :size_t
        # one open list of the reader''', '''            block_level :size_t
            # the table of the user operators: the paths the root `sys.operators:` of the text registers, and how many stand
            users :@@KernelLmx, user_count :size_t, user_used :@@KernelLmx, used_count :size_t
        # one open list of the reader'''),
    ('''            linear :int
        # what the walk gives a node''', '''            linear :int
            # the row of every head that a registered user operator wrote (a path `P\\m`): the highest expression priority, left to right
            user_row :@ExpressionSign
        # what the walk gives a node'''),
])

edit('operations.lm2', [
    ('''                if: list\\pre_increment = 0 || list\\post_increment = 0 || list\\pre_decrement = 0 || list\\post_decrement = 0 || list\\post_address = 0
                    Memory\\address\\free(list)
                    return: 0
                return: list
''', '''                if: list\\pre_increment = 0 || list\\post_increment = 0 || list\\pre_decrement = 0 || list\\post_decrement = 0 || list\\post_address = 0
                    Memory\\address\\free(list)
                    return: 0
                own :@ExpressionSign (cast: (@ExpressionSign) Arena\\arena_count_alignment\\allocate(arena sizeof(ExpressionSign) sys.alignof(ExpressionSign)))
                if: own = 0
                    Memory\\address\\free(list)
                    return: 0
                own\\name := 0
                own\\uses := Operand\\uses\\infix
                own\\priority := 145
                own\\rightward := 0
                own\\threshold := 145
                own\\kind := Operations\\kinds\\other
                list\\user_row := own
                return: list
'''),
    ('''                    if: list\\signs[at]\\name = base
                        return: list\\signs + at
                    at += 1U
                return: 0
''', '''                    if: list\\signs[at]\\name = base
                        return: list\\signs + at
                    at += 1U
                if: Operations\\arena_name_to_int_user\\written(list\\arena base) != 0
                    return: list\\user_row
                return: 0
'''),
    ('''        ---
        list_to_int:
            list :@OperationList
''', '''        ---
        arena_name_to_int_user:
            arena :@KernelArena
            name :@KernelLmx
            return: int
            # 1 for the head of a node that a registered user operator wrote, characters with a `\\` inside (the step alone is one byte), 0 otherwise
            written:
                if: name = 0 || length(name) < 3U
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                bytes :@char (cast: (@char) name\\storage)
                at :size_t 1U
                while: at + 1U < length(name)
                    if: bytes[at] = '\\\\'
                        return: 1
                    at += 1U
                return: 0
        ---
        list_to_int:
            list :@OperationList
'''),
])

GATHER = '        state_to_int_users:\n            state :@ReadState\n            return: int\n            # THE OPERATORS OF THE ACTOR THAT READS: each record of `sys.operators` whose `operation` holds a method of a named Structure and whose `template`\n            # writes `left` and `right` both 1 puts the method\'s path, as a text spells it (`P\\m`), into the table. 0, or 1 where memory is short or more than\n            # 256 are registered\n            gathered:\n                if: state\\arena = 0 || state\\arena\\root = 0\n                    return: 0\n                roots :@KernelRootFields (cast: (@KernelRootFields) state\\arena\\root\\storage)\n                if: roots\\operators = 0\n                    return: 0\n                table :@KernelLmx (cast: (@KernelLmx) (roots\\operators)@)\n                if: table = 0\n                    return: 0\n                entries :@@KernelLmx (cast: (@@KernelLmx) table\\storage)\n                i :size_t 0U\n                while: i < length(table)\n                    record :@KernelLmx entries[i]\n                    i += 1U\n                    if: record = 0\n                        continue\n                    operation :@KernelLmx Reader\\state_record_to_ref_lmx\\held(state record "operation")\n                    template :@KernelLmx Reader\\state_record_to_ref_lmx\\held(state record "template")\n                    if: operation = 0 || template = 0\n                        continue\n                    if: Reader\\state_record_to_int\\side(state template "left") != 1 || Reader\\state_record_to_int\\side(state template "right") != 1\n                        continue\n                    path :@KernelLmx Reader\\state_method_to_ref_lmx\\path(state operation)\n                    if: path = 0\n                        continue\n                    if: state\\users = 0\n                        state\\users := (cast: (@@KernelLmx) Arena\\arena_count_alignment\\allocate(state\\scratch 256U * sizeof(@) sys.alignof(@)))\n                        if: state\\users = 0\n                            return: 1\n                    known :size_t 0U\n                    while: known < state\\user_count && state\\users[known] != path\n                        known += 1U\n                    if: known < state\\user_count\n                        continue\n                    if: state\\user_count >= 256U\n                        return: 1\n                    state\\users[state\\user_count] := path\n                    state\\user_count := state\\user_count + 1U\n                return: 0\n        ---\n        state_record_to_ref_lmx:\n            state :@ReadState\n            record :@KernelLmx\n            name :@char\n            return: @KernelLmx\n            # the Structure or method that the field `name` of the record holds, 0 where it holds none\n            held:\n                cells :@@ (cast: (@@) record\\storage)\n                i :size_t 0U\n                while: i < length(record)\n                    slot :@@ cells + i\n                    i += 1U\n                    bound :@KernelLmx Names\\arena_slot\\lookup(state\\arena slot)\n                    if: bound = 0 || Printer\\arena_name\\composite(state\\arena bound) != 0 || Printer\\arena_name_word\\equals(state\\arena bound name) = 0\n                        continue\n                    value :@byte (cast: (@byte) slot@)\n                    if: value = 0\n                        return: 0\n                    if: Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\structure(state\\arena)\n                        return: (cast: (@KernelLmx) value)\n                    address :@ (cast: (@@) value)@\n                    if: address = 0\n                        return: 0\n                    # a field declared with a method holds the address of its machine code: the method is the one that code was made from (NativeRows)\n                    if: Arena\\arena_address\\held_value(state\\arena address) = 0\n                        return: NativeRows\\arena_address_to_ref_lmx\\coded(state\\arena address)\n                    return: (cast: (@KernelLmx) address)\n                return: 0\n        ---\n        state_record_to_int:\n            state :@ReadState\n            form :@KernelLmx\n            name :@char\n            return: int\n            # the int that the field `name` of the form writes, -1 where the form writes none\n            side:\n                cells :@@ (cast: (@@) form\\storage)\n                i :size_t 0U\n                while: i < length(form)\n                    slot :@@ cells + i\n                    i += 1U\n                    bound :@KernelLmx Names\\arena_slot\\lookup(state\\arena slot)\n                    if: bound = 0 || Printer\\arena_name\\composite(state\\arena bound) != 0 || Printer\\arena_name_word\\equals(state\\arena bound name) = 0\n                        continue\n                    value :@byte (cast: (@byte) slot@)\n                    if: value = 0 || Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\structure(state\\arena)\n                        return: -1\n                    return: (cast: (@int) value)@\n                return: -1\n        ---\n        state_method_to_ref_lmx:\n            state :@ReadState\n            method :@KernelLmx\n            return: @KernelLmx\n            # the path of `method` as a text spells it, its name after the names of the Structures that hold it; 0 where a level has no name or it stands at the\n            # root (a root method is not written as a path: a part of its own)\n            path:\n                level :@KernelLmx method\n                total :size_t 0U\n                levels :size_t 0U\n                while: level != 0 && level\\parent != 0 && levels < 64U\n                    word :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) level))\n                    if: word = 0 || Printer\\arena_name\\composite(state\\arena word) != 0\n                        return: 0\n                    total += length(word) + 1U\n                    levels += 1U\n                    level := level\\parent\n                if: levels < 2U\n                    return: 0\n                total -= 1U\n                spelled :@char (cast: (@char) Arena\\arena_count_alignment\\allocate(state\\scratch total 1U))\n                if: spelled = 0\n                    return: 0\n                at :size_t total\n                level := method\n                while: level != 0 && level\\parent != 0\n                    part :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) level))\n                    at -= length(part)\n                    Memory\\destination_source_count\\copy(spelled + at (cast: (@char) part\\storage) length(part))\n                    level := level\\parent\n                    if: level != 0 && level\\parent != 0\n                        at -= 1U\n                        spelled[at] := \'\\\\\'\n                return: Names\\arena_bytes_count\\intern(state\\arena spelled total)\n        ---\n'
RECOGNISE = '        state_at_stop_to_int_user:\n            state :@ReadState\n            size_t: at stop\n            return: int\n            # a registered user operator at `at`, its path written whole and not as a call, between two operands (LMX_semantics :621, :650): -1 where there is\n            # none, so the word is read as any other; 0, or 1 where the reading is refused\n            operator:\n                text :@char state\\text\n                past :size_t at\n                going :int 1\n                while: going != 0\n                    next :size_t Scan\\text_end_index_start_to_size_t\\scan_compact_atom_piece(text stop past)\n                    going := 0\n                    if: next > past\n                        past := next\n                        if: past + 1U < stop && text[past] = \'\\\\\' && Scan\\character\\is_word_start_byte(text[past + 1U]) != 0\n                            past := past + 1U\n                            going := 1\n                name :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena text + at past - at)\n                if: name = 0\n                    return: -1\n                found :size_t 0U\n                while: found < state\\user_count && state\\users[found] != name\n                    found += 1U\n                if: found >= state\\user_count\n                    return: -1\n                if: past < stop && (text[past] = \'(\' || text[past] = \'[\' || text[past] = \':\' || text[past] = \'\\\\\' || text[past] = \'@\')\n                    return: -1\n                k :size_t past\n                while: k < stop && Text\\value\\is_horizontal_space(text[k]) != 0\n                    k += 1U\n                right :int 0\n                if: k < stop && Text\\value\\is_line_break(text[k]) = 0\n                    ahead_byte :char text[k]\n                    if: Scan\\character\\is_word_start_byte(ahead_byte) != 0 || Text\\value\\is_decimal_digit(ahead_byte) != 0 || ahead_byte = \'"\' || ahead_byte = \'\\\'\' || ahead_byte = \'`\' || ahead_byte = \'(\' || ahead_byte = \'[\' || ahead_byte = \'@\' || ahead_byte = \'\\\\\'\n                        right := 1\n                    if: (ahead_byte = \'-\' || ahead_byte = \'!\' || ahead_byte = \'~\' || ahead_byte = \'+\') && k + 1U < stop && Text\\value\\is_field_space(text[k + 1U]) = 0 && Text\\value\\is_line_break(text[k + 1U]) = 0 && text[k + 1U] != \'=\'\n                        right := 1\n                ops :@OperationList state\\open\\ops\n                left :int (cast: (int) (ops\\last != 0 && ops\\waiting = 0))\n                if: left = 0 || right = 0\n                    return: -1\n                outcome :int Operations\\list_name_to_int\\infix(ops name)\n                if: outcome < 0\n                    return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")\n                if: outcome != 0\n                    return: Reader\\state_ops_to_int\\refused(state ops outcome at)\n                state\\open\\mark := 1\n                state\\at := past\n                return: 0\n        ---\n'
edit('reader.lm2', [
    ('''                return: piece()
            # A disabled Structure''', '''                if: state\\user_count != 0U && Scan\\character\\is_word_start_byte(c) != 0
                    taken :int Reader\\state_at_stop_to_int_user\\operator(state at stop)
                    if: taken >= 0
                        return: taken
                return: piece()
            # A disabled Structure'''),
    ('''                state\\hold := Graph\\arena_parent_count\\create(arena 0 0U)
''', '''                state\\hold := Graph\\arena_parent_count\\create(arena 0 0U)
                if: Reader\\state_to_int_users\\gathered(state) != 0
                    Document\\document_to_int\\out_of_memory(document)
                    return: document
'''),
    ('''        ---
        state_list_index_to_int:
''', '''        ---
''' + GATHER + RECOGNISE + '''        state_list_index_to_int:
'''),
])
# the walk: a node headed by a path is a call of the method that path names, its cells the actuals (no sign row for it here)
edit('walk.lm2', [
    ('''                state\\ops := ops
''', '''                state\\ops := ops
                ops\\user_row := 0
'''),
    ('''                    return: Walk\\state_form_to_int\\note(state "a counted step that is called" 0)
                state\\wanted := name
''', '''                    return: Walk\\state_form_to_int\\note(state "a counted step that is called" 0)
                if: field = Printer\\field\\frame && Operations\\arena_name_to_int_user\\written(arena name) != 0
                    out\\container := Walk\\state_name_to_ref_lmx_user\\container(state name)
                    if: out\\container = 0
                        return: Walk\\state_rule_to_int\\refuse(state "the path of this user operator names no method here")
                    name := Walk\\state_name_to_ref_lmx_user\\last(state name)
                    if: name = 0
                        return: 2
                state\\wanted := name
'''),
    ('''        state_step_out_to_int:
''', '''        state_name_to_ref_lmx_user:
            state :@WalkState
            name :@KernelLmx
            return: @KernelLmx
            # the head of a node that a registered user operator wrote is the path of its method, `P\\m` : `container` gives the
            # Structure that holds the method, found from the level of the group outward, and `last` the name of the method in it
            container:
                arena :@KernelArena state\\arena
                bytes :@char (cast: (@char) name\\storage)
                size :size_t length(name)
                at :size_t 0U
                found :@KernelLmx 0
                first :int 1
                while: at < size
                    end :size_t at
                    while: end < size && bytes[end] != '\\\\'
                        end += 1U
                    if: end >= size
                        break
                    part :@KernelLmx Names\\arena_bytes_count\\intern(arena bytes + at end - at)
                    if: part = 0
                        return: 0
                    if: first != 0
                        holder :@KernelLmx state\\group
                        while: holder != 0 && found = 0
                            state\\named := 0
                            found := Walk\\state_holder_name_to_ref_lmx\\level(state holder part)
                            if: state\\named != 1
                                found := 0
                            holder := holder\\parent
                        first := 0
                    else:
                        state\\named := 0
                        found := Walk\\state_holder_name_to_ref_lmx\\level(state found part)
                        if: state\\named != 1
                            found := 0
                    if: found = 0
                        return: 0
                    at := end + 1U
                return: found
            last:
                arena :@KernelArena state\\arena
                bytes :@char (cast: (@char) name\\storage)
                at :size_t length(name)
                while: at > 0U && bytes[at - 1U] != '\\\\'
                    at -= 1U
                return: Names\\arena_bytes_count\\intern(arena bytes + at length(name) - at)
        ---
        state_step_out_to_int:
'''),
])
# the interpreter: a node headed by a path is a call (no sign row for it here), and the method is found by the path's steps
edit('interpreter.lm2', [
    ('''                    state\\list := Operations\\arena_signs_count_to_ref_list\\open(arena signs signed)
''', '''                    state\\list := Operations\\arena_signs_count_to_ref_list\\open(arena signs signed)
                    if: state\\list != 0
                        state\\list\\user_row := 0
'''),
    ('''                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)
                    if: callee != 0 && callee\\parent != 0
''', '''                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)
                    if: callee = 0 && Operations\\arena_name_to_int_user\\written(arena word) != 0
                        callee := Interpreter\\state_name_to_ref_lmx_user\\held(state word)
                        if: callee = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "the path of this user operator names no method here")
                    if: callee != 0 && callee\\parent != 0
'''),
    ('''        state_holder_to_int_context:
''', '''        state_name_to_ref_lmx_user:
            state :@InterpreterState
            name :@KernelLmx
            return: @KernelLmx
            # the method that the head of a user operator's node names, the path `P\\m`, step by step; 0 where it names none
            held:
                arena :@KernelArena state\\arena
                bytes :@char (cast: (@char) name\\storage)
                size :size_t length(name)
                at :size_t 0U
                base :@KernelLmx 0
                first :int 1
                while: at <= size
                    end :size_t at
                    while: end < size && bytes[end] != '\\\\'
                        end += 1U
                    part :@KernelLmx Names\\arena_bytes_count\\intern(arena bytes + at end - at)
                    if: part = 0
                        return: 0
                    if: first != 0
                        base := Interpreter\\state_name_to_ref_lmx\\begun(state part)
                        first := 0
                    else:
                        base := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base part)
                    if: base = 0 || end >= size
                        return: base
                    at := end + 1U
                return: 0
        ---
        state_holder_to_int_context:
'''),
])
edit('exchange.lm2', [])
import os
q = tree / 'lmx-dev/kernel-3/kernel/exchange.lm2'
raw = q.read_bytes()
text = raw.decode('utf-8').replace('\r\n', '\n')
import re
text, made = re.subn(r'( +)state\\list := Operations\\arena_signs_count_to_ref_list\\open\(arena signs signed\)\n', lambda m: m.group(0) + m.group(1) + 'if: state\\list != 0\n' + m.group(1) + '    state\\list\\user_row := 0\n', text)
assert made == 2, made
if not os.environ.get('ONLY') or 'exchange' in os.environ['ONLY'].split(','):
    q.write_bytes(text.replace('\n', '\r\n' if b'\r\n' in raw else '\n').encode('utf-8'))
# s0618/01a: a text that registers an operator does not use it; where its `return:` writes the path between two parts, the refusal says why
q = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
raw = q.read_bytes()
walk = raw.decode('utf-8').replace('\r\n', '\n')
once = """                    if: Walk\\arena_list_to_size_t\\operands(arena body) > 1U
                        return: Walk\\state_rule_to_int\\refuse(state "return: takes one value; several are written as a group")
"""
assert walk.count(once) == 2, walk.count(once)
walk = walk.replace(once, """                    if: Walk\\arena_list_to_size_t\\operands(arena body) > 1U
                        if: Walk\\state_list_to_int_own_operator\\used(state body) != 0
                            return: Walk\\state_rule_to_int\\refuse(state "a method defined in this text cannot serve as an operator in it: operators are built before the text that uses them (LMX_semantics 6.2); put it into a package built earlier, or register it at run and read the text by sys.fromLmx")
                        return: Walk\\state_rule_to_int\\refuse(state "return: takes one value; several are written as a group")
""")
helpers = """        state_list_to_int_own_operator:
            state :@WalkState
            list :@KernelLmx
            return: int
            # 1 where a part that stands between others in the written list is a path that a root `sys.operators:` of the same text registers: an operator is not
            # used in the text that defines it (LMX_semantics 6.2)
            used:
                arena :@KernelArena state\\arena
                if: list = 0 || length(list) < 3U
                    return: 0
                # the root of the text being translated (a list's `parent` is a header, not containment: it does not lead to the root)
                top :@KernelLmx state\\code_root
                if: top = 0
                    return: 0
                parts :@@ (cast: (@@) list\\storage)
                blocks :@@ (cast: (@@) top\\storage)
                i :size_t 1U
                while: i + 1U < length(list)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena parts + i)
                    if: name != 0 && Printer\\arena_name_word\\equals(arena name "\\\\") != 0
                        k :size_t 0U
                        while: k < length(top)
                            block :@KernelLmx Names\\arena_slot\\lookup(arena blocks + k)
                            if: block != 0 && Printer\\arena_name_word\\equals(arena block "sys.operators") != 0
                                if: Walk\\state_path_to_int_own\\written(state (cast: (@KernelLmx) blocks[k]) (cast: (@KernelLmx) parts[i]) 0U) != 0
                                    return: 1
                            k := k + 1U
                    i := i + 1U
                return: 0
        ---
        state_path_to_int_own:
            state :@WalkState
            within :@KernelLmx
            path :@KernelLmx
            depth :size_t
            return: int
            # 1 where `within` writes, at any level, the path that `path` writes
            written:
                arena :@KernelArena state\\arena
                if: within = 0 || depth > 32U || Records\\value\\type_of((cast: (@byte) within)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) within\\storage)
                i :size_t 0U
                while: i < length(within)
                    child :@KernelLmx (cast: (@KernelLmx) cells[i])
                    if: child != 0 && Records\\value\\type_of((cast: (@byte) child)) = Types\\arena_to_ref_lmx\\structure(arena)
                        word :@KernelLmx Names\\arena_slot\\lookup(arena cells + i)
                        if: word != 0 && Printer\\arena_name_word\\equals(arena word "\\\\") != 0 && Walk\\state_paths_to_int_same\\same(state child path) != 0
                            return: 1
                        if: written(state child path depth + 1U) != 0
                            return: 1
                    i := i + 1U
                return: 0
        ---
        state_paths_to_int_same:
            state :@WalkState
            left :@KernelLmx
            right :@KernelLmx
            return: int
            # 1 where the two paths write the same names step by step
            same:
                arena :@KernelArena state\\arena
                if: left = 0 || right = 0 || length(left) != length(right)
                    return: 0
                a :@@ (cast: (@@) left\\storage)
                b :@@ (cast: (@@) right\\storage)
                k :size_t 0U
                while: k < length(left)
                    if: Names\\arena_slot\\lookup(arena a + k) != Names\\arena_slot\\lookup(arena b + k)
                        return: 0
                    k := k + 1U
                return: 1
        ---
        state_step_out_to_int:
"""
assert walk.count("        state_step_out_to_int:\n") == 1
walk = walk.replace("        state_step_out_to_int:\n", helpers)
q.write_bytes(walk.replace('\n', '\r\n' if b'\r\n' in raw else '\n').encode('utf-8'))
# a text that defines the first name of a path it uses as an operator would call its own method under a registration of another: refused
q = tree / 'lmx-dev/kernel-3/kernel/reader.lm2'
raw = q.read_bytes()
rd = raw.decode('utf-8').replace('\r\n', '\n')
def once(old, new):
    global rd
    assert rd.count(old) == 1, (rd.count(old), old[:80])
    rd = rd.replace(old, new)
once("""                        state\\users := (cast: (@@KernelLmx) Arena\\arena_count_alignment\\allocate(state\\scratch 256U * sizeof(@) sys.alignof(@)))
                        if: state\\users = 0
""", """                        state\\users := (cast: (@@KernelLmx) Arena\\arena_count_alignment\\allocate(state\\scratch 256U * sizeof(@) sys.alignof(@)))
                        state\\user_used := (cast: (@@KernelLmx) Arena\\arena_count_alignment\\allocate(state\\scratch 256U * sizeof(@) sys.alignof(@)))
                        if: state\\users = 0 || state\\user_used = 0
""")
once("""                    path :@KernelLmx Reader\\state_method_to_ref_lmx\\path(state operation)
""", """                    path :@KernelLmx operation
""")
once("""                while: found < state\\user_count && state\\users[found] != name
                    found += 1U
""", """                method :@KernelLmx Reader\\state_path_to_ref_lmx\\resolved(state name)
                if: method = 0
                    return: -1
                while: found < state\\user_count && state\\users[found] != method
                    found += 1U
""")
once("""                state\\open\\mark := 1
                state\\at := past
                return: 0
        ---
        state_list_index_to_int:
""", """                if: state\\used_count < 256U
                    state\\user_used[state\\used_count] := name
                    state\\used_count := state\\used_count + 1U
                state\\open\\mark := 1
                state\\at := past
                return: 0
        ---
        state_path_to_ref_lmx:
            state :@ReadState
            name :@KernelLmx
            return: @KernelLmx
            # THE METHOD that the written path `name` reaches from the running actor's graph, also through a field that holds a method's address (an alias): the
            # operator is the method, not its spelling (LMX_semantics 6.2). 0 where it reaches none
            resolved:
                thread :@KernelLmx Thread\\ref_lmx\\current()
                if: thread = 0
                    return: 0
                level :@KernelLmx Thread\\item_to_ref_lmx\\graph(thread)
                bytes :@char (cast: (@char) name\\storage)
                at :size_t 0U
                node :@KernelLmx 0
                while: at < length(name)
                    end :size_t at
                    while: end < length(name) && bytes[end] != '\\\\'
                        end += 1U
                    part :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena bytes + at end - at)
                    if: part = 0
                        return: 0
                    if: at = 0U
                        while: level != 0 && node = 0
                            node := Reader\\state_member_to_ref_lmx\\named(state level part)
                            level := level\\parent
                    else:
                        node := Reader\\state_member_to_ref_lmx\\named(state node part)
                    if: node = 0
                        return: 0
                    at := end + 1U
                return: node
        ---
        state_member_to_ref_lmx:
            state :@ReadState
            holder :@KernelLmx
            part :@KernelLmx
            return: @KernelLmx
            # the Structure that the member `part` of `holder` is, or holds the address of; 0 where there is none
            named:
                if: holder = 0 || Records\\value\\type_of((cast: (@byte) holder)) != Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0
                cells :@@ (cast: (@@) holder\\storage)
                i :size_t 0U
                while: i < length(holder)
                    slot :@@ cells + i
                    i += 1U
                    value :@byte (cast: (@byte) slot@)
                    if: value = 0
                        continue
                    if: Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\structure(state\\arena)
                        if: Names\\arena_address\\lookup(state\\arena (cast: (@) value)) = part || Names\\arena_slot\\lookup(state\\arena slot) = part
                            return: (cast: (@KernelLmx) value)
                        continue
                    if: Names\\arena_slot\\lookup(state\\arena slot) != part || Walk\\arena_type_to_int\\pointer(state\\arena Records\\value\\type_of(value)) = 0
                        continue
                    address :@ (cast: (@@) value)@
                    if: address = 0
                        return: 0
                    if: Arena\\arena_address\\held_value(state\\arena address) = 0
                        return: NativeRows\\arena_address_to_ref_lmx\\coded(state\\arena address)
                    return: (cast: (@KernelLmx) address)
                return: 0
        ---
        state_list_index_to_int:
""")
once("""                        document\\root := Reader\\state_to_ref_lmx\\root(state)
                else:
""", """                        document\\root := Reader\\state_to_ref_lmx\\root(state)
                        if: document\\root != 0 && state\\used_count != 0U && Reader\\state_to_int_shadow\\defined(state document\\root) != 0
                            document\\root := 0
                            Reader\\state_code_at_message\\refuse(state 1 0U "a method defined in this text cannot serve as an operator in it: operators are built before the text that uses them (LMX_semantics 6.2); put it into a package built earlier, or register it at run and read the text by sys.fromLmx")
                else:
""")
once("""        state_list_index_to_int:
""", """        state_to_int_shadow:
            state :@ReadState
            root :@KernelLmx
            return: int
            # 1 where a path that was taken as an operator begins with a name that the text's own root defines: the call would reach the text's method
            defined:
                cells :@@ (cast: (@@) root\\storage)
                i :size_t 0U
                while: i < state\\used_count
                    path :@KernelLmx state\\user_used[i]
                    bytes :@char (cast: (@char) path\\storage)
                    size :size_t 0U
                    while: size < length(path) && bytes[size] != '\\\\'
                        size += 1U
                    first :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena bytes size)
                    k :size_t 0U
                    while: k < length(root)
                        child :@KernelLmx (cast: (@KernelLmx) cells[k])
                        if: child != 0 && Records\\value\\type_of((cast: (@byte) child)) = Types\\arena_to_ref_lmx\\structure(state\\arena) && Names\\arena_address\\lookup(state\\arena (cast: (@) child)) = first
                            return: 1
                        k += 1U
                    i += 1U
                return: 0
        ---
        state_list_index_to_int:
""")
q.write_bytes(rd.replace('\n', '\r\n' if b'\r\n' in raw else '\n').encode('utf-8'))
# an alias: a step of a written path goes through a field that holds a method's address, for the Reader, the translator and the interpreter alike
def file_once(name, pairs):
    q = tree / 'lmx-dev/kernel-3/kernel' / name
    raw = q.read_bytes()
    body = raw.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert body.count(old) == 1, (name, body.count(old), old[:80])
        body = body.replace(old, new)
    q.write_bytes(body.replace('\n', '\r\n' if b'\r\n' in raw else '\n').encode('utf-8'))


file_once('native_rows.lm2', [
    ("""        arena_address_to_ref_lmx:
""", """        arena_holder_part_to_ref_lmx:
            arena :@KernelArena
            holder :@KernelLmx
            part :@KernelLmx
            return: @KernelLmx
            # the Structure that the member `part` of `holder` is, or whose method's address a field of that name holds (an alias, `plus :@ @(P\\m)`); 0 where there is
            # none
            member:
                if: holder = 0 || Records\\value\\type_of((cast: (@byte) holder)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) holder\\storage)
                i :size_t 0U
                while: i < length(holder)
                    slot :@@ cells + i
                    i += 1U
                    value :@byte (cast: (@byte) slot@)
                    if: value = 0
                        continue
                    if: Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\structure(arena)
                        if: Names\\arena_address\\lookup(arena (cast: (@) value)) = part || Names\\arena_slot\\lookup(arena slot) = part
                            return: (cast: (@KernelLmx) value)
                        continue
                    if: Names\\arena_slot\\lookup(arena slot) != part || Walk\\arena_type_to_int\\pointer(arena Records\\value\\type_of(value)) = 0
                        continue
                    address :@ (cast: (@@) value)@
                    if: address = 0
                        return: 0
                    if: Arena\\arena_address\\held_value(arena address) = 0
                        return: NativeRows\\arena_address_to_ref_lmx\\coded(arena address)
                    return: (cast: (@KernelLmx) address)
                return: 0
        ---
        arena_address_to_ref_lmx:
"""),
])
reader_text = (tree / 'lmx-dev/kernel-3/kernel/reader.lm2').read_bytes().decode('utf-8').replace('\r\n', '\n')
start = reader_text.index('            named:\n                if: holder = 0 || Records')
end = reader_text.index('        ---\n        state_to_int_shadow:', start)
file_once('reader.lm2', [(reader_text[start:end], """            named:
                return: NativeRows\\arena_holder_part_to_ref_lmx\\member(state\\arena holder part)
""")])
walk_text = (tree / 'lmx-dev/kernel-3/kernel/walk.lm2').read_bytes().decode('utf-8').replace('\r\n', '\n')
start = walk_text.index('            container:\n                arena :@KernelArena state\\arena\n                bytes :@char (cast: (@char) name\\storage)')
end = walk_text.index('        ---\n        state_list_to_int_own_operator:', start)
file_once('walk.lm2', [(walk_text[start:end], """            method:
                arena :@KernelArena state\\arena
                bytes :@char (cast: (@char) name\\storage)
                size :size_t length(name)
                at :size_t 0U
                found :@KernelLmx 0
                first :int 1
                while: at <= size
                    end :size_t at
                    while: end < size && bytes[end] != '\\\\'
                        end += 1U
                    part :@KernelLmx Names\\arena_bytes_count\\intern(arena bytes + at end - at)
                    if: part = 0
                        return: 0
                    if: first != 0
                        holder :@KernelLmx state\\group
                        while: holder != 0 && found = 0
                            state\\named := 0
                            found := Walk\\state_holder_name_to_ref_lmx\\level(state holder part)
                            if: state\\named != 1
                                found := NativeRows\\arena_holder_part_to_ref_lmx\\member(arena holder part)
                            holder := holder\\parent
                        first := 0
                    else:
                        base :@KernelLmx found
                        state\\named := 0
                        found := Walk\\state_holder_name_to_ref_lmx\\level(state base part)
                        if: state\\named != 1
                            found := NativeRows\\arena_holder_part_to_ref_lmx\\member(arena base part)
                    if: found = 0 || end >= size
                        return: found
                    at := end + 1U
                return: 0
            # the Structure that holds the method that the path reaches, and the method's name in it
            container:
                reached :@KernelLmx method(state name)
                if: reached = 0
                    return: 0
                return: reached\\parent
            last:
                reached :@KernelLmx method(state name)
                if: reached = 0
                    return: 0
                return: Names\\arena_address\\lookup(state\\arena (cast: (@) reached))
""")])
file_once('interpreter.lm2', [("""                        base := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base part)
                    if: base = 0 || end >= size
""", """                        holder :@KernelLmx base
                        base := Interpreter\\state_base_name_to_ref_lmx\\stepped(state holder part)
                        if: base = 0
                            base := NativeRows\\arena_holder_part_to_ref_lmx\\member(arena holder part)
                    if: base = 0 || end >= size
""")])
print('applied operator read, the walk and the interpreter')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'operatorread-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
    print('operator read rows written')
