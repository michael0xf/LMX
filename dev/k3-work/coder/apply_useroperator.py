"""The user operator of `sys.operators` (LMX_semantics :621-623; s0618/01a): the reading half.
The Reader registers, at the close of the root `sys.operators:`, the path of each record's `operation` with the sides its `template` writes; a registered
path written with the operands its sides need is a sign of the highest expression priority, left to right, and the node it makes is headed by the path
(`var PATH` for the suffix form). Over 229. Usage: python3 -I apply_useroperator.py TREE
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
            # the user operators that the root `sys.operators:` of the text registers: the paths, the uses of each and how many stand
            users :@@KernelLmx, user_uses :@int, user_count :size_t
        # one open list of the reader'''),
    ('''            linear :int
        # what the walk gives a node''', '''            linear :int
            # the row of every head that a registered user operator wrote (a path `P\\m`, or `var P\\m` of the suffix form): the highest expression priority, left to right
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
                own\\uses := Operand\\uses\\infix | Operand\\uses\\prefix | Operand\\uses\\suffix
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
    ('''            sign:
                if: name = list\\pre_increment || name = list\\post_increment
''', '''            sign:
                if: Operations\\arena_name_to_int_user\\written(list\\arena name) = 2
                    return: Names\\arena_bytes_count\\intern(list\\arena (cast: (@char) name\\storage) + 4U length(name) - 4U)
                if: name = list\\pre_increment || name = list\\post_increment
'''),
    ('''                if: name = list\\address
                    head := list\\post_address
                if: head = 0
                    return: 0
''', '''                if: name = list\\address
                    head := list\\post_address
                if: head = 0 && Operations\\arena_name_to_int_user\\written(list\\arena name) = 1
                    size :size_t length(name)
                    spelled :@char (cast: (@char) Memory\\count_size\\allocate(size + 4U 1U))
                    if: spelled = 0
                        return: 0
                    Memory\\destination_source_count\\copy(spelled "var " 4U)
                    Memory\\destination_source_count\\copy(spelled + 4U (cast: (@char) name\\storage) size)
                    head := Names\\arena_bytes_count\\intern(list\\arena spelled size + 4U)
                    Memory\\address\\free(spelled)
                if: head = 0
                    return: 0
'''),
    ('''                if: name = list\\post_increment || name = list\\post_decrement || name = list\\post_address
                    return: 3
''', '''                if: name = list\\post_increment || name = list\\post_decrement || name = list\\post_address || Operations\\arena_name_to_int_user\\written(list\\arena name) = 2
                    return: 3
'''),
    ('''        ---
        list_to_int:
            list :@OperationList
''', '''        ---
        arena_name_to_int_user:
            arena :@KernelArena
            name :@KernelLmx
            return: int
            # 1 for the head of a node that a registered user operator wrote, characters with a `\\` inside (the step alone is one byte), 2 for its suffix form `var PATH`, 0 otherwise
            written:
                if: name = 0 || length(name) < 3U
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                bytes :@char (cast: (@char) name\\storage)
                at :size_t 1U
                while: at + 1U < length(name)
                    if: bytes[at] = '\\\\'
                        if: length(name) > 4U && bytes[0] = 'v' && bytes[1] = 'a' && bytes[2] = 'r' && bytes[3] = ' '
                            return: 2
                        return: 1
                    at += 1U
                return: 0
        ---
        list_to_int:
            list :@OperationList
'''),
])

edit('reader.lm2', [
    ('''                return: piece()
            # A disabled Structure''', '''                if: state\\user_count != 0U && Scan\\character\\is_word_start_byte(c) != 0
                    taken :int Reader\\state_at_stop_to_int_user\\operator(state at stop)
                    if: taken >= 0
                        return: taken
                return: piece()
            # A disabled Structure'''),
    ('''                if: list\\head != 0 && Names\\arena_address_record\\bind(state\\arena made list\\head) != 0
                    return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                return: 0
            # the place of an anonymous list''', '''                if: list\\head != 0 && Names\\arena_address_record\\bind(state\\arena made list\\head) != 0
                    return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                if: list\\head != 0 && below\\kind = Reader\\kind\\root && Printer\\arena_name\\composite(state\\arena list\\head) = 0 && Printer\\arena_name_word\\equals(state\\arena list\\head "sys.operators") != 0
                    if: Reader\\state_made_to_int_users\\registered(state made below\\ops) != 0
                        return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph, or more than 256 user operators")
                return: 0
            # the place of an anonymous list'''),
    ('''        ---
        state_list_index_to_int:
''', '''        ---
        state_made_to_int_users:
            state :@ReadState
            made :@KernelLmx
            roots :@OperationList
            return: int
            # the root `sys.operators:` has closed: each record whose `operation` is a path under `@` and whose `template` names a Structure of the root that writes
            # `left` and `right` registers the path as a sign with the uses of those sides (LMX_semantics :621-623); a record of another shape registers nothing.
            # 0, or 1 where memory is short or more than 256 are registered
            registered:
                records :@@ (cast: (@@) made\\storage)
                i :size_t 0U
                while: i < length(made)
                    record :@KernelLmx (cast: (@KernelLmx) (records + i)@)
                    i += 1U
                    if: record = 0 || Records\\value\\type_of((cast: (@byte) record)) != state\\template\\structure
                        continue
                    operation :@KernelLmx Reader\\state_made_to_ref_lmx_user\\named(state record "operation")
                    template :@KernelLmx Reader\\state_made_to_ref_lmx_user\\named(state record "template")
                    if: operation = 0 || template = 0
                        continue
                    addressed :@KernelLmx Reader\\state_made_to_ref_lmx_user\\named(state operation "@")
                    aimed :@KernelLmx Reader\\state_made_to_ref_lmx_user\\named(state template "@")
                    if: addressed = 0 || aimed = 0 || length(addressed) != 1U || length(aimed) != 1U
                        continue
                    form :@KernelLmx Reader\\state_made_to_ref_lmx_user\\template(state roots aimed)
                    if: form = 0
                        continue
                    left_side :int Reader\\state_made_to_ref_lmx_user\\side(state form "left")
                    right_side :int Reader\\state_made_to_ref_lmx_user\\side(state form "right")
                    uses :int 0
                    if: left_side = 0 && right_side = 1
                        uses := Operand\\uses\\prefix
                    if: left_side = 1 && right_side = 0
                        uses := Operand\\uses\\suffix
                    if: left_side = 1 && right_side = 1
                        uses := Operand\\uses\\infix
                    if: uses = 0
                        continue
                    path :@KernelLmx Reader\\state_made_to_ref_lmx_user\\path(state addressed)
                    if: path = 0
                        continue
                    if: state\\users = 0
                        state\\users := (cast: (@@KernelLmx) Arena\\arena_count_alignment\\allocate(state\\scratch 256U * sizeof(@) sys.alignof(@)))
                        state\\user_uses := (cast: (@int) Arena\\arena_count_alignment\\allocate(state\\scratch 256U * sizeof(int) sys.alignof(int)))
                        if: state\\users = 0 || state\\user_uses = 0
                            return: 1
                    known :size_t 0U
                    while: known < state\\user_count && state\\users[known] != path
                        known += 1U
                    if: known < state\\user_count
                        state\\user_uses[known] := state\\user_uses[known] | uses
                        continue
                    if: state\\user_count >= 256U
                        return: 1
                    state\\users[state\\user_count] := path
                    state\\user_uses[state\\user_count] := uses
                    state\\user_count := state\\user_count + 1U
                return: 0
        ---
        state_made_to_ref_lmx_user:
            state :@ReadState
            node :@KernelLmx
            name :@char
            return: @KernelLmx
            # the first Structure among the cells of `node` that is named `name`, 0 where none is
            named:
                cells :@@ (cast: (@@) node\\storage)
                i :size_t 0U
                while: i < length(node)
                    child :@KernelLmx (cast: (@KernelLmx) (cells + i)@)
                    i += 1U
                    if: child = 0 || Records\\value\\type_of((cast: (@byte) child)) != state\\template\\structure
                        continue
                    bound :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) child))
                    if: bound != 0 && Printer\\arena_name\\composite(state\\arena bound) = 0 && Printer\\arena_name_word\\equals(state\\arena bound name) != 0
                        return: child
                return: 0
        ---
        state_made_to_ref_lmx_user_template:
            state :@ReadState
            roots :@OperationList
            aimed :@KernelLmx
            return: @KernelLmx
            # the Structure of the root that the one cell of `aimed` names, 0 where none does
            template:
                word :@KernelLmx (cast: (@KernelLmx) (cast: (@@) aimed\\storage)[0])
                if: word = 0 || Records\\value\\type_of((cast: (@byte) word)) != Types\\arena_to_ref_lmx\\characters(state\\arena)
                    return: 0
                i :size_t 0U
                while: i < roots\\root_count
                    root :@KernelLmx (cast: (@KernelLmx) (roots\\roots + i)@)
                    i += 1U
                    if: root = 0 || Records\\value\\type_of((cast: (@byte) root)) != state\\template\\structure
                        continue
                    bound :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) root))
                    if: bound != 0 && bound = word
                        return: root
                return: 0
        ---
        state_made_to_int_user_side:
            state :@ReadState
            form :@KernelLmx
            name :@char
            return: int
            # the int that the field `name` of the form writes, -1 where the form writes none
            side:
                cells :@@ (cast: (@@) form\\storage)
                i :size_t 0U
                while: i < length(form)
                    slot :@@ cells + i
                    i += 1U
                    value :@byte (cast: (@byte) slot@)
                    if: value = 0 || Records\\value\\type_of(value) = state\\template\\structure || Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\characters(state\\arena)
                        continue
                    bound :@KernelLmx Names\\arena_slot\\lookup(state\\arena slot)
                    if: bound != 0 && Printer\\arena_name\\composite(state\\arena bound) = 0 && Printer\\arena_name_word\\equals(state\\arena bound name) != 0
                        return: (cast: (@int) value)@
                return: -1
        ---
        state_made_to_ref_lmx_user_path:
            state :@ReadState
            addressed :@KernelLmx
            return: @KernelLmx
            # the path written under `@` as one interned name, `P\\m`; 0 where it is none
            path:
                node :@KernelLmx (cast: (@KernelLmx) (cast: (@@) addressed\\storage)[0])
                # the length first, then the path written from its end
                walking :@KernelLmx node
                total :size_t 0U
                steps :size_t 0U
                while: walking != 0 && Records\\value\\type_of((cast: (@byte) walking)) = state\\template\\structure && length(walking) = 2U && steps < 64U
                    if: Names\\arena_address\\lookup(state\\arena (cast: (@) walking)) != state\\template\\step
                        return: 0
                    cells :@@ (cast: (@@) walking\\storage)
                    part :@KernelLmx (cast: (@KernelLmx) (cells + 1U)@)
                    if: part = 0 || Records\\value\\type_of((cast: (@byte) part)) != Types\\arena_to_ref_lmx\\characters(state\\arena)
                        return: 0
                    total += length(part) + 1U
                    walking := (cast: (@KernelLmx) cells[0])
                    steps += 1U
                if: steps = 0U || walking = 0 || Records\\value\\type_of((cast: (@byte) walking)) != Types\\arena_to_ref_lmx\\characters(state\\arena)
                    return: 0
                total += length(walking)
                spelled :@char (cast: (@char) Arena\\arena_count_alignment\\allocate(state\\scratch total 1U))
                if: spelled = 0
                    return: 0
                at :size_t total
                walking := node
                i :size_t 0U
                while: i < steps
                    cells :@@ (cast: (@@) walking\\storage)
                    part :@KernelLmx (cast: (@KernelLmx) (cells + 1U)@)
                    at -= length(part)
                    Memory\\destination_source_count\\copy(spelled + at (cast: (@char) part\\storage) length(part))
                    at -= 1U
                    spelled[at] := '\\\\'
                    walking := (cast: (@KernelLmx) cells[0])
                    i += 1U
                Memory\\destination_source_count\\copy(spelled (cast: (@char) walking\\storage) length(walking))
                return: Names\\arena_bytes_count\\intern(state\\arena spelled total)
        ---
        state_at_stop_to_int_user:
            state :@ReadState
            size_t: at stop
            return: int
            # a registered user operator at `at`, its path written whole and not as a call, with the operands its sides need (LMX_semantics :621): -1 where there is
            # none, so the word is read as any other; 0, or 1 where the reading is refused
            operator:
                text :@char state\\text
                past :size_t at
                going :int 1
                while: going != 0
                    next :size_t Scan\\text_end_index_start_to_size_t\\scan_compact_atom_piece(text stop past)
                    going := 0
                    if: next > past
                        past := next
                        if: past + 1U < stop && text[past] = '\\\\' && Scan\\character\\is_word_start_byte(text[past + 1U]) != 0
                            past := past + 1U
                            going := 1
                name :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena text + at past - at)
                if: name = 0
                    return: -1
                found :size_t 0U
                while: found < state\\user_count && state\\users[found] != name
                    found += 1U
                if: found >= state\\user_count
                    return: -1
                if: past < stop && (text[past] = '(' || text[past] = '[' || text[past] = ':' || text[past] = '\\\\' || text[past] = '@')
                    return: -1
                k :size_t past
                while: k < stop && Text\\value\\is_horizontal_space(text[k]) != 0
                    k += 1U
                right :int 0
                if: k < stop && Text\\value\\is_line_break(text[k]) = 0
                    ahead_byte :char text[k]
                    if: Scan\\character\\is_word_start_byte(ahead_byte) != 0 || Text\\value\\is_decimal_digit(ahead_byte) != 0 || ahead_byte = '"' || ahead_byte = '\\'' || ahead_byte = '`' || ahead_byte = '(' || ahead_byte = '[' || ahead_byte = '@' || ahead_byte = '\\\\'
                        right := 1
                    if: (ahead_byte = '-' || ahead_byte = '!' || ahead_byte = '~' || ahead_byte = '+') && k + 1U < stop && Text\\value\\is_field_space(text[k + 1U]) = 0 && Text\\value\\is_line_break(text[k + 1U]) = 0 && text[k + 1U] != '='
                        right := 1
                ops :@OperationList state\\open\\ops
                left :int (cast: (int) (ops\\last != 0 && ops\\waiting = 0))
                uses :int state\\user_uses[found]
                applied :int 0
                outcome :int 0
                if: left != 0 && right != 0 && (uses & Operand\\uses\\infix) != 0
                    applied := 1
                    outcome := Operations\\list_name_to_int\\infix(ops name)
                if: left != 0 && right = 0 && (uses & Operand\\uses\\suffix) != 0
                    applied := 1
                    outcome := Operations\\list_name_to_int\\suffix(ops name)
                if: left = 0 && right != 0 && (uses & Operand\\uses\\prefix) != 0
                    applied := 1
                    outcome := Operations\\list_name_to_int\\prefix(ops name)
                if: applied = 0
                    return: -1
                if: outcome < 0
                    return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                if: outcome != 0
                    return: Reader\\state_ops_to_int\\refused(state ops outcome at)
                state\\open\\mark := 1
                state\\at := past
                return: 0
        ---
        state_list_index_to_int:
'''),
])
# the writer: a path sign stands apart from its operand, prefix and suffix too
edit('writer.lm2', [
    ('''                        sign :@KernelLmx Operations\\list_name_to_ref_lmx\\sign(state\\signs name)
                        Printer\\state_bytes_count\\write(state\\page (cast: (@char) sign\\storage) length(sign))
''', '''                        sign :@KernelLmx Operations\\list_name_to_ref_lmx\\sign(state\\signs name)
                        Printer\\state_bytes_count\\write(state\\page (cast: (@char) sign\\storage) length(sign))
                        if: Operations\\arena_name_to_int_user\\written(state\\page\\arena sign) != 0
                            Printer\\state\\space(state\\page)
'''),
    ('''                    else:
                        Printer\\state_bytes_count\\write(state\\page (cast: (@char) sign\\storage) length(sign))
                if: (form\\flags & (Writer\\flag\\bracket | Writer\\flag\\opened)) != 0''', '''                    else:
                        if: Operations\\arena_name_to_int_user\\written(state\\page\\arena sign) != 0
                            Printer\\state\\space(state\\page)
                        Printer\\state_bytes_count\\write(state\\page (cast: (@char) sign\\storage) length(sign))
                if: (form\\flags & (Writer\\flag\\bracket | Writer\\flag\\opened)) != 0'''),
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
            # the head of a node that a registered user operator wrote is the path of its method, `P\\m` (`var P\\m` of the suffix form): `container` gives the
            # Structure that holds the method, found from the level of the group outward, and `last` the name of the method in it
            container:
                arena :@KernelArena state\\arena
                bytes :@char (cast: (@char) name\\storage)
                size :size_t length(name)
                at :size_t 0U
                if: Operations\\arena_name_to_int_user\\written(arena name) = 2
                    at := 4U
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
            # the method that the head of a user operator's node names, the path `P\\m` (`var P\\m` of the suffix form), step by step; 0 where it names none
            held:
                arena :@KernelArena state\\arena
                bytes :@char (cast: (@char) name\\storage)
                size :size_t length(name)
                at :size_t 0U
                if: Operations\\arena_name_to_int_user\\written(arena name) = 2
                    at := 4U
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
print('applied useroperator reading, writing, the walk and the interpreter')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'operator-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3/programs').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/programs' / name).write_bytes((HERE / 'kernel-3/programs' / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('operator rows written')
