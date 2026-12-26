#!/usr/bin/env python3
# apply_c_keys.py: usage: python3 -I apply_c_keys.py TREE
# A product that carries SLJIT has a wrapper for every call of C of its text outside the kernel: of the methods that nothing reaches too, and of a call under a cast.
# The base: 222 (80b4601155) with ecdcc28c2f, 812b69c59e, apply_spelled.py, apply_bodies.py and apply_loops.py beside this script. The emitter is taken whole from kernel-3/tests.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1])
KERNEL = TREE / 'lmx-dev/kernel-3/kernel'
texts, breaks = {}, {}
def change(name, old, new):
    if name not in texts:
        b = (KERNEL / name).read_bytes()
        breaks[name] = '\r\n' if b'\r\n' in b else '\n'
        texts[name] = b.decode('utf-8').replace('\r\n', '\n')
    assert texts[name].count(old) == 1, (name, texts[name].count(old), old[:160])
    texts[name] = texts[name].replace(old, new)
change('layout.lm2', r"""            c_keys :@LowerText
""", r"""            c_keys :@LowerText
            # 1 where the product carries SLJIT: a text translated while it runs may call C as any method of the program does, reached or not, and under a cast too; 2 while
            # the methods that are not reached are looked at
            keys_wide :int
""")
change('native_rows.lm2', r"""                        cut := cut + 1U
                    if: (cut = 4U && Memory\left_right_count\compare(one\key "void" 4U) = 0) || measured - cut != key\used - 2U || Memory\left_right_count\compare(one\key + cut key\bytes + 1U key\used - 2U) != 0
""", r"""                        cut := cut + 1U
                    # a row of a call under a cast is taken only where no place of the text takes the value (below)
                    if: one\key[0] = '('
                        continue
                    if: (cut = 4U && Memory\left_right_count\compare(one\key "void" 4U) = 0) || measured - cut != key\used - 2U || Memory\left_right_count\compare(one\key + cut key\bytes + 1U key\used - 2U) != 0
""")
change('native_rows.lm2', r"""                    found := taken_by
""", r"""                    found := taken_by
                if: flow = Interpreter\flows\next && result[0] = '*' && found = 0
                    # under a cast alone: where the text casts it to one TYPE, that is what the value is here too
                    number := 0U
                    several :int 0
                    while: rows[number]\name != 0
                        under_cast :@KernelCRow rows + number
                        number := number + 1U
                        if: under_cast\key[0] != '(' || Memory\text\measure(under_cast\name) != length(name) - 2U || Memory\left_right_count\compare(under_cast\name (cast: (@char) name\storage) + 2U length(name) - 2U) != 0
                            continue
                        whole_size :size_t Memory\text\measure(under_cast\key)
                        closed :size_t 0U
                        while: closed < whole_size && under_cast\key[closed] != ' '
                            closed := closed + 1U
                        if: whole_size - closed != key\used - 2U || Memory\left_right_count\compare(under_cast\key + closed key\bytes + 1U key\used - 2U) != 0
                            continue
                        if: found != 0
                            several := 1
                        found := under_cast
                    if: several != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "a call of C whose value the program's text takes in two TYPEs: which of them here the interpreter cannot tell")
""")
change('native_rows.lm2', r"""                arena :@KernelArena state\arena
                stars :size_t 0U
""", r"""                arena :@KernelArena state\arena
                if: result[0] = '('
                    result := result + 1U
                stars :size_t 0U
""")
change('native_rows.lm2', r"""                while: result[stars + length_of] != ' ' && result[stars + length_of] != 0
""", r"""                while: result[stars + length_of] != ' ' && result[stars + length_of] != ')' && result[stars + length_of] != 0
""")
change('native_thunks.lm2', r"""                        result := word
                        result_size := word_size
                        continue
                    if: tail = 0U && (word[0] = '=' || word[0] = '!' || word[0] = '<' || word[0] = '>')
""", r"""                        result := word
                        result_size := word_size
                        # `(int)`: a call under a cast to that TYPE (walk.lm2 c_cast); its wrapper is that of a place of the TYPE
                        if: word_size > 2U && word[0] = '('
                            result := word + 1U
                            result_size := word_size - 2U
                        continue
                    if: tail = 0U && (word[0] = '=' || word[0] = '!' || word[0] = '<' || word[0] = '>')
""")
change('unit.lm2', r"""                if: (state\code_root = 0 || state\code_root\parent = 0) && Unit\arena_root_to_int\machine(arena root) != 0
""", r"""                if: (state\code_root = 0 || state\code_root\parent = 0) && Unit\arena_root_to_int\machine(arena root) != 0
                    state\keys_wide := 1
""")
change('unit.lm2', r"""                # the keys of the calls of C follow the names, each line begins with `!`
                if: state\c_keys != 0 && state\c_keys\used != 0U && LowerOut\text_bytes_count_to_int\add(names state\c_keys\bytes state\c_keys\used) != 0
                    return: 2
""", r"""                if: state\keys_wide != 0 && Unit\state_to_int_keys\keyed(state) != 0
                    return: 2
                # the keys of the calls of C follow the names, each line begins with `!`
                if: state\c_keys != 0 && state\c_keys\used != 0U && LowerOut\text_bytes_count_to_int\add(names state\c_keys\bytes state\c_keys\used) != 0
                    return: 2
                return: 0
        ---
        # THE CALLS OF C OF THE METHODS THAT THE PRODUCT DOES NOT REACH. A Structure that is called by its machine code alone, made while the product runs, is reached by no call of
        # the product, and its calls of C need their wrappers all the same (tests/sljit_emit.lm2, SljitForeign). Every such method outside the kernel is written as the others are,
        # into a text that is thrown away: only the keys stay. This is the last step of the walk; a method that cannot be written says nothing here, it will say it to who translates it
        state_to_int_keys:
            state :@WalkState
            return: int
            # 0, or 1 where memory is short
            keyed:
                arena :@KernelArena state\arena
                refused :@KernelLmx state\refused
                unwritten :@KernelLmx state\unwritten
                taken :@char state\taken
                taken_size :size_t state\taken_size
                compared :@KernelLmx state\compared_text
                root :@KernelLmx 0
                if: state\reach_count != 0U
                    root := (cast: (@KernelLmx) state\reach[0])
                while: root != 0 && root\parent != 0
                    root := root\parent
                # the text of the kernel is left out: its calls of C are its own. What stands behind it, the packages and the program, may be translated while running
                at :size_t arena\kernel_end
                if: at = 0U
                    at := arena\system_end
                if: root = 0 || at = 0U
                    return: 0
                state\refused := RuntimeRecords\arena_parent_count\create_array(arena 0 0U)
                state\unwritten := RuntimeRecords\arena_parent_count\create_array(arena 0 0U)
                if: state\refused = 0 || state\unwritten = 0
                    return: 1
                done :size_t state\reach_count
                state\keys_wide := 2
                cells :@@ (cast: (@@) root\storage)
                while: at < length(root)
                    if: Unit\state_slot_to_int\member(state cells + at) != 0 && Unit\state_holder_to_int_methods\gathered(state (cast: (@KernelLmx) cells[at])) != 0
                        return: 1
                    at := at + 1U
                while: done < state\reach_count
                    node :@KernelLmx (cast: (@KernelLmx) state\reach[done])
                    bound :@KernelLmx state\reach_bound[done]
                    done := done + 1U
                    group :@KernelLmx node\parent
                    state\method := node
                    # what those methods reach may be the kernel's; a group with an automatic TYPE is written for a call and has none here
                    if: group = 0 || bound != 0 || Walk\state_node_root_to_int\kernel_cell(state node) != 0 || Walk\state_auto_to_ref_lmx\of_group(state group) != 0
                        continue
                    # an include: inside a module goes into the product with a method of that module alone, and without its header a wrapper is no C
                    if: Unit\state_node_to_int_header\given(state node) = 0
                        continue
                    state\target := 0
                    if: Unit\arena_lmx_to_ref_lmx\os_branch(arena node) != 0
                        state\target := Unit\arena_lmx_to_ref_lmx\target(arena node)
                    members :@@ (cast: (@@) group\storage)
                    member :size_t 0U
                    while: member < length(group) && members[member] != (cast: (@) node)
                        member := member + 1U
                    if: member = length(group)
                        continue
                    state\group := group
                    state\unit := LowerOut\to_ref_text\new()
                    if: state\unit = 0
                        return: 1
                    Unit\state_slot_key_to_int\block(state members + member "")
                    LowerOut\text_to_int\release(state\unit)
                    state\unit := 0
                state\target := 0
                state\method := 0
                state\group := 0
                state\callee := 0
                state\refused := refused
                state\unwritten := unwritten
                state\taken := taken
                state\taken_size := taken_size
                state\compared_text := compared
                return: 0
        ---
        state_node_to_int_header:
            state :@WalkState
            node :@KernelLmx
            return: int
            # 1 where every include: line above node, below the root, is in the product: its holder stands above a group that the unit has written
            given:
                arena :@KernelArena state\arena
                holder :@KernelLmx node\parent
                while: holder != 0 && holder\parent != 0
                    lines :@LowerText LowerOut\to_ref_text\new()
                    if: lines = 0
                        return: 0
                    failed :int UnitDeclarations\arena_holder_out_to_int\lines(arena holder lines)
                    has :size_t lines\used
                    LowerOut\text_to_int\release(lines)
                    if: failed != 0
                        return: 0
                    if: has != 0U
                        met :int 0
                        at :size_t 0U
                        while: met = 0 && at < state\written_group_count
                            above :@KernelLmx (cast: (@KernelLmx) state\written_groups[at])
                            at := at + 1U
                            while: above != 0 && above != holder
                                above := above\parent
                            if: above != 0
                                met := 1
                        if: met = 0
                            return: 0
                    holder := holder\parent
                return: 1
        ---
        state_holder_to_int_methods:
            state :@WalkState
            holder :@KernelLmx
            return: int
            # every method below holder, in groups at any depth, is put on the work list; 0, or 1 where memory is short
            gathered:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                at :size_t 0U
                while: at < length(holder)
                    slot :@@ cells + at
                    at := at + 1U
                    # the rule of the walk of the whole tree (state_holder_key_to_int methods): a member that holds methods is a group, any other is a method
                    if: Unit\state_slot_to_int\member(state slot) = 0
                        continue
                    if: Unit\state_slot_to_int\nested(state slot) != 0
                        if: Unit\state_holder_to_int_methods\gathered(state (cast: (@KernelLmx) slot@)) != 0
                            return: 1
                        continue
                    state\callee := (cast: (@KernelLmx) slot@)
                    outcome :int Walk\state_to_int\reached(state)
                    state\callee := 0
                    if: outcome != 0
                        return: 1
""")
change('walk.lm2', r"""            return: int
            # a call of C whose value a place of the TYPE into takes: its key names that TYPE as it is spelled, for the thunk writes its result there. 0, or -1 where
""", r"""            return: int
            # A CALL OF C UNDER A CAST to the TYPE into: C converts the value to that TYPE by the same rule as a place of it, so its wrapper is that of the place. Its key names the TYPE in
            # brackets, `(int) @`: the interpreter, which knows no TYPE that takes the value, chooses among the keys of the places first (kernel/native_rows.lm2 c_made). 0, or -1
            # where memory is short
            c_cast:
                arena :@KernelArena state\arena
                called :@KernelLmx Names\arena_slot\lookup(arena value)
                if: Printer\arena_place\field(arena value) != Printer\field\frame || called = 0 || length(called) < 3U || Memory\left_right_count\compare((cast: (@char) called\storage) "c." 2U) != 0
                    return: 0
                if: Types\arena_type_to_int\decimal_cell(arena into) != 0 || Types\arena_type_to_int\bigint_cell(arena into) != 0 || (Walk\arena_type_to_int\array(arena into) != 0 && Walk\arena_type_to_int\pointer(arena into) = 0)
                    return: 0
                spelled_as :@LowerText LowerOut\to_ref_text\new()
                if: spelled_as = 0 || LowerOut\text_char_to_int\put(spelled_as '(') != 0
                    return: -1
                made :int 0
                if: Walk\state_type_text_to_int_structure\pointed(state into) != 0
                    made := LowerOut\text_char_to_int\put(spelled_as '@')
                else:
                    if: Walk\state_model_text_to_int\spelled(state into spelled_as) != 0 || spelled_as\used = 1U
                        LowerOut\text_to_int\release(spelled_as)
                        return: 0
                i :size_t 0U
                while: i < spelled_as\used
                    if: spelled_as\bytes[i] = ' '
                        LowerOut\text_to_int\release(spelled_as)
                        return: 0
                    i := i + 1U
                if: made != 0 || LowerOut\text_char_to_int\put(spelled_as ')') != 0 || LowerOut\text_char_to_int\put(spelled_as '\0') != 0 || Walk\state_slot_char_char_to_int\c_call(state value spelled_as\bytes 0) != 0
                    made := -1
                LowerOut\text_to_int\release(spelled_as)
                return: made
            # a call of C whose value a place of the TYPE into takes: its key names that TYPE as it is spelled, for the thunk writes its result there. 0, or -1 where
""")
change('walk.lm2', r"""                # the second byte of the line is the platforms the call is written on ('0' and the mask): its thunk stands under the same `os:`
                mask :int Walk\state_to_int\platforms(state)
                if: LowerOut\text_char_to_int\put(line '!') != 0 || LowerOut\text_char_to_int\put(line (cast: (char) ('0' + mask))) != 0 || LowerOut\text_bytes_count_to_int\add(line (cast: (@char) name\storage) + 2U length(name) - 2U) != 0 || LowerOut\text_char_to_int\put(line ' ') != 0 || LowerOut\text_word_to_int\add(line result) != 0
""", r"""                # a value taken in a method that the product does not reach (unit.lm2 keyed) is marked as that of a cast: the interpreter chooses among the reached ones first
                late :int (cast: (int) (state\keys_wide = 2 && tail = 0 && result[0] != '(' && Memory\left_right\compare(result "void") != 0))
                # the second byte of the line is the platforms the call is written on ('0' and the mask): its thunk stands under the same `os:`
                mask :int Walk\state_to_int\platforms(state)
                if: LowerOut\text_char_to_int\put(line '!') != 0 || LowerOut\text_char_to_int\put(line (cast: (char) ('0' + mask))) != 0 || LowerOut\text_bytes_count_to_int\add(line (cast: (@char) name\storage) + 2U length(name) - 2U) != 0 || LowerOut\text_char_to_int\put(line ' ') != 0 || (late != 0 && LowerOut\text_char_to_int\put(line '(') != 0) || LowerOut\text_word_to_int\add(line result) != 0 || (late != 0 && LowerOut\text_char_to_int\put(line ')') != 0)
""")
change('walk.lm2', r"""                        return: 2
                    outer_open :@KernelLmx state\open_type
""", r"""                        return: 2
                    if: state\keys_wide != 0 && at = 1U && Walk\lmx_text_to_int\among(name "cast") != 0
                        cast_into :@KernelLmx Walk\state_slot_origin_to_ref_lmx\head(state (Walk\state_grouped_to_ref_ref\left(state operands)) 0)
                        if: cast_into != 0 && Walk\state_into_value_text_to_int\c_cast(state cast_into (Walk\state_grouped_to_ref_ref\left(state operands + at)) text) != 0
                            return: 2
                    outer_open :@KernelLmx state\open_type
""")
# nothing is written unless every text was found
for name, text in texts.items():
    (KERNEL / name).write_bytes(text.replace('\n', breaks[name]).encode('utf-8'))
print('applied', ', '.join(sorted(texts)))
HERE = pathlib.Path(__file__).resolve().parent
TESTS = TREE / 'lmx-dev/kernel-3/tests'
for f in sorted((HERE / 'kernel-3/tests').glob('*.lm2')):
    (TESTS / f.name).write_bytes(f.read_bytes().replace(b'\r\n', b'\n'))
rows = [r for r in (HERE / 'ACCEPTANCE-ROWS.tsv').read_text(encoding='utf-8').splitlines() if r]
p = TREE / 'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {l.split('\t')[0] for l in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('tests and rows written')
