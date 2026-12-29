"""`sys.operators`, the running actor's Array of registered operators (plan 48 (a); opus: held by the arena, one per actor, as the
conversion table; LMX_Fn_Receivers/OPERATOR_REGISTRATION_MIGRATION.md). A value of TYPE `[]lmx`, so `length`, `sys.resize` and
`[at] :=` go by the common road. Over 231 with the dense tables (apply_typetables.py): the conversions have one cell.
Usage: python3 -I apply_operatorstore.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
kernel = tree / 'lmx-dev/kernel-3/kernel'


def edit(name, pairs):
    p = kernel / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:80])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


edit('layout.lm2', [
    ('''            type_words :@KernelLmx
''', '''            type_words :@KernelLmx
            # the cell of this actor's Array of registered operators, `sys.operators` (a dynamic Array of references), empty until it is first named
            operators :@@
'''),
])

edit('types.lm2', [
    # the canonical context
    ('''                    roots\\conversions := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))
                    if: roots\\conversions = 0
                        return: 0
''', '''                    roots\\conversions := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))
                    if: roots\\conversions = 0
                        return: 0
                    roots\\operators := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))
                    if: roots\\operators = 0
                        return: 0
'''),
    # an arena of an actor has a cell of its own: the copy of the canonical roots must not leave it shared
    ('''                into\\type_rows := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena from\\pointer sizeof(@) sys.alignof(@) @empty))
                if: into\\type_rows = 0
                    return: 1
''', '''                into\\type_rows := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena from\\pointer sizeof(@) sys.alignof(@) @empty))
                if: into\\type_rows = 0
                    return: 1
                into\\operators := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena from\\pointer sizeof(@) sys.alignof(@) @empty))
                if: into\\operators = 0
                    return: 1
'''),
])

edit('collection.lm2', [
    ('''                    if: state_value_ref_to_int\\push(state, (roots\\owner)@) != 0''',
     '''                    if: (roots\\operators)@ != 0 && state_value_ref_to_int\\push(state, (roots\\operators)@) != 0
                        return: 1
                    if: state_value_ref_to_int\\push(state, (roots\\owner)@) != 0'''),
])

edit('sys.lm2', [
    ('''        # `sys.capacity(S)` (the page's table; LMX_semantics :2142 and the section on Arrays)''', '''        # `sys.operators` (LMX_semantics 6.2; OPERATOR_REGISTRATION_MIGRATION): this actor's Array of registered operators, references to records of `operation` and
        # `template`. One per actor, held by its arena, made empty at the first naming, so a read of its length alone gives 0. A program names it with no call
        # (walk.lm2 writes the call)
        operator_table:
            arena :@KernelArena
            return: @KernelLmx
            operator_table:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\operators)@)
                if: table = 0
                    shape :@KernelLmx Builder\\arena_element_count_to_ref_lmx\\array(arena Literal\\arena_spelled\\system(arena "lmx") 1U 0)
                    if: shape != 0
                        table := Arrays\\arena_description_parent_count_source\\create(arena shape 0 0U 0)
                    (roots\\operators)@ := table
                if: table = 0
                    Platform\\text\\warn("sys.operators: memory is short")
                    c.abort()
                return: table
        # `sys.capacity(S)` (the page's table; LMX_semantics :2142 and the section on Arrays)'''),
])

# the translator: the name has the TYPE `[]lmx` where it is looked up, and is written as the call of the method
NAMED = '''Printer\\arena_name_word\\equals(arena {0}, "sys.operators") != 0'''
edit('walk.lm2', [
    # the search of a name (index, indexed text, measured and gathered ask by it)
    ('''            find:
                arena :@KernelArena state\\arena
                state\\finds := state\\finds + 1U
                state\\ambiguous := 0
''', '''            find:
                arena :@KernelArena state\\arena
                if: state\\wanted != 0 && length(state\\wanted) = 13U && Printer\\arena_name_word\\equals(arena state\\wanted "sys.operators") != 0
                    state\\found := Builder\\arena_element_count_to_ref_lmx\\array(arena Literal\\arena_spelled\\system(arena "lmx") 1U 0)
                    into\\type := state\\found
                    into\\place := 1
                    return: 1
                state\\finds := state\\finds + 1U
                state\\ambiguous := 0
'''),
    # the text of the name
    ('''                if: seen = 0 && Printer\\arena_name_word\\equals(arena state\\wanted "success") != 0
''', '''                if: state\\wanted != 0 && length(state\\wanted) = 13U && Printer\\arena_name_word\\equals(arena state\\wanted "sys.operators") != 0
                    if: Walk\\state_array_name_text_to_int\\written(state state\\wanted text) != 0
                        return: 2
                    return: 0
                if: seen = 0 && Printer\\arena_name_word\\equals(arena state\\wanted "success") != 0
'''),
    # an element of an Array is written through the address of its storage
    ('''LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\storage))") != 0))''',
     '''Walk\\state_array_name_text_to_int\\written(state name text) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\storage))") != 0))'''),
    # the name of an Array as the text writes it: `sys.operators` is the call of the module's method with the arena of the current Thread
    ('''        state_loop_head_to_int:
            name :@KernelLmx
''', '''        state_array_name_text_to_int:
            state :@WalkState
            name :@KernelLmx
            text :@LowerText
            return: int
            # the name of the Array `name` into text: `sys.operators` as the call of the module's method (sys.lm2) with the arena of the current Thread, any other as it
            # stands. 0, else not written
            written:
                arena :@KernelArena state\\arena
                if: name = 0 || length(name) != 13U || Printer\\arena_name_word\\equals(arena name "sys.operators") = 0
                    return: LowerOut\\text_name_to_int\\add(text name)
                kept_sys_name :@KernelLmx state\\sys_name
                table_of :@KernelLmx Walk\\state_sys_to_ref_lmx\\method(state Names\\arena_bytes_count\\intern(arena "sys.operator_table" 18U))
                state\\sys_name := kept_sys_name
                arena_get :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "ref_lmx" "current")
                if: table_of = 0 || arena_get = 0 || current_get = 0
                    return: 1
                kept_callee :@KernelLmx state\\callee
                state\\callee := table_of
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 1
                state\\callee := arena_get
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 1
                state\\callee := current_get
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "()))") != 0
                    return: 1
                state\\callee := kept_callee
                return: 0
        ---
        state_loop_head_to_int:
            name :@KernelLmx
'''),
])

# an Array that the program may resize at any call keeps no local copy of its storage
edit('walk.lm2', [
    ('''                    base :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) name\\storage) length(name) - 1U)
                    if: base = 0
                        return: 2
                    if: Walk\\state_name_to_size_t_still\\number(state base) = 0U
''', '''                    base :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) name\\storage) length(name) - 1U)
                    if: base = 0
                        return: 2
                    if: Walk\\state_name_to_size_t_still\\number(state base) = 0U && Printer\\arena_name_word\\equals(arena base "sys.operators") = 0
'''),
])
# the interpreter looks a name up: the table is the root cell itself, a slot that holds the Array
edit('interpreter.lm2', [
    ('''            visible:
                at :@InterpreterFrame state\\frame
''', '''            visible:
                # `sys.operators` is the actor's Array of registered operators, held in a root cell of its arena (sys.lm2), made at the first naming
                if: name != 0 && length(name) = 13U && Printer\\arena_name_word\\equals(state\\arena name "sys.operators") != 0
                    made :@KernelLmx sys.operator_table(state\\arena)
                    if: made = 0
                        return: 0
                    roots :@KernelRootFields (cast: (@KernelRootFields) state\\arena\\root\\storage)
                    return: roots\\operators
                at :@InterpreterFrame state\\frame
'''),
])
print('applied operator store')
HERE = pathlib.Path(__file__).resolve().parent
rows_file = HERE / 'operatorstore-rows.tsv'
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if rows_file.exists() and q.exists():
    rows = [r for r in rows_file.read_text(encoding='utf-8').splitlines() if r]
    for r in rows:
        f = r.split('\t')[1]
        sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
        name = f.split('/')[-1]
        (tree / 'lmx-dev/kernel-3' / sub_dir).mkdir(parents=True, exist_ok=True)
        (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
    print('operator store rows written')
