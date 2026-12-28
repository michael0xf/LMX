"""`return: call(code)` and `return: code()` where `code` is a bare `@` (LMX_semantics :922, :957; opus, plan A1): the
compiled method finds the row of the machine code at run time and calls it, never the interpreter. First slice: an `int`
result; inputs of the target that are ready values of its DATA are passed, anything else is refused in words.
Over apply_callstatic.py and apply_rowcall.py.

Usage: python3 -I apply_bare.py TREE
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
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


RUN = '''        # WHAT A BARE PLACE HOLDS -> THE RECORD of the method: a record of the arena is itself, else the method of the row whose entry it is; 0 where neither.
        # Leaves when bare places hold the Structure's address (229, S2)
        arena_held_to_ref_lmx:
            arena :@KernelArena
            held :@
            return: @KernelLmx
            record:
                if: held != 0 && Arena\\arena_address\\held_record(arena (cast: (@byte) held)) != 0
                    return: (cast: (@KernelLmx) held)
                return: NativeRows\\arena_address_to_ref_lmx\\coded(arena held)
        ---
        # A CALL BY THE RECORD OF A METHOD, made by compiled code: the row is found at run time, the inputs that are ready values of the DATA of the target's parent are passed, the
        # result is taken in the TYPE the caller wants. What this slice does not do is refused in words, exit 11; the interpreter is never asked
        code_word_result_to_int:
            code :@
            const: wanted :@char
            result :@
            return: int
            called:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                method :@KernelLmx Calls\\arena_held_to_ref_lmx\\record(arena code)
                if: method = 0 || method\\parent = 0
                    return: Calls\\code_word_result_to_int\\refused("a call by a record: no record of a method stands in the place")
                held :@KernelLmx Tables\\arena_key\\native(arena method)
                if: held = 0 || length(held) != 1U
                    return: Calls\\code_word_result_to_int\\refused("a call by a record: the record has no machine code")
                number :size_t ((cast: (@size_t) (cast: (@@) held\\storage)[0]))@
                kernel_count :size_t ((cast: (@size_t) c.lm_native_row_count))@
                rows :@KernelNativeRow (cast: (@KernelNativeRow) c.lm_native_rows)
                thunks :@@ (cast: (@@) c.lm_native_thunks)
                thunk_count :size_t ((cast: (@size_t) c.lm_native_thunk_count))@
                if: number >= kernel_count
                    number := number - kernel_count
                    rows := (cast: (@KernelNativeRow) c.lm_program_rows)
                    thunks := (cast: (@@) c.lm_program_thunks)
                    thunk_count := ((cast: (@size_t) c.lm_program_thunk_count))@
                row :@KernelNativeRow rows + number
                if: (row\\takes & 6U) != 0U
                    return: Calls\\code_word_result_to_int\\refused("a call by a record: the method takes places of an owner above or declares failures: not written yet")
                group :@KernelLmx method\\parent
                cells :@@ (cast: (@@) group\\storage)
                formals :@@ (cast: (@@) Memory\\count_size\\allocate(length(group) + 1U sizeof(@)))
                actuals :@@ (cast: (@@) Memory\\count_size\\allocate(length(group) + 1U sizeof(@)))
                codes :@@ (cast: (@@) Memory\\count_size\\allocate(length(group) + 1U sizeof(@)))
                failed :@ Memory\\count_size\\allocate(64U 1U)
                if: formals = 0 || actuals = 0 || codes = 0 || failed = 0
                    return: Calls\\code_word_result_to_int\\refused("a call by a record: memory is short")
                count :size_t 0U
                described :int 0
                at :size_t 0U
                while: at < length(group)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: kind = Printer\\field\\record
                        if: word != 0
                            formals[count] := cells[at]
                            count := count + 1U
                    else:
                        if: kind = Printer\\field\\declaration
                            return: Calls\\code_word_result_to_int\\refused("a call by a record: an input whose value is computed is not filled here yet")
                        if: kind = Printer\\field\\frame && word != 0
                            if: Printer\\arena_name_word\\equals(arena word "return") != 0
                                said :@KernelLmx (cast: (@KernelLmx) cells[at])
                                if: length(said) != 1U || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena (cast: (@@) said\\storage)) wanted) = 0
                                    return: Calls\\code_word_result_to_int\\refused("the conversion table has no route from the TYPE of the result to the TYPE of the place at a call by a record")
                                described := 1
                            if: Printer\\arena_name_word\\equals(arena word "context") != 0 || Printer\\arena_name_word\\equals(arena word "required") != 0 || Printer\\arena_name_word\\equals(arena word "const") != 0
                                return: Calls\\code_word_result_to_int\\refused("a call by a record: a modifier block of the DATA is not filled here yet")
                    at := at + 1U
                if: described = 0
                    return: Calls\\code_word_result_to_int\\refused("a call that gives no value is used as a value")
                if: Calls\\arena_formals_count_actuals_codes_to_int\\placed(arena formals count actuals codes) != 0
                    return: Calls\\code_word_result_to_int\\refused("a call by a record: an input of a signature holds what has no machine code")
                if: Calls\\row_thunks_count_actuals_result_failure_graph\\call(row thunks thunk_count actuals result failed (cast: (@) group)) != 0
                    return: Calls\\code_word_result_to_int\\refused("a call by a record did not run")
                Memory\\address\\free(formals)
                Memory\\address\\free(actuals)
                Memory\\address\\free(codes)
                Memory\\address\\free(failed)
                return: 0
            refused:
                c.fprintf(c.stderr "%s\\n" code)
                c.exit(11)
                return: 1
        ---
'''

edit('calls.lm2', [
    ('''        arena_graph_body:
            arena :@KernelArena
''', RUN + '''        arena_graph_body:
            arena :@KernelArena
'''),
])

WALK_GROUP = '''        # the name of a bare `@` that the call in the cell at slot calls with nothing written, `call(x)` or `x()`; 0 for any other value
        state_slot_to_ref_lmx_bare_call:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            target:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                head :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: head = 0 || holder = 0
                    return: 0
                word :@KernelLmx 0
                if: Printer\\arena_name_word\\equals(arena head "call") != 0 && length(holder) = 1U && Walk\\state_holder_to_int_call\\own_word(state head holder) != 0
                    cells :@@ (cast: (@@) holder\\storage)
                    if: Printer\\arena_place\\field(arena cells) = Printer\\field\\atom
                        word := Names\\arena_slot\\lookup(arena cells)
                else:
                    if: length(holder) = 0U
                        word := head
                if: word = 0
                    return: 0
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := word
                state\\found := 0
                bare :@KernelLmx 0
                if: Walk\\state_to_int\\find(state) = 1 && state\\found = Types\\arena_to_ref_lmx\\pointer(arena)
                    bare := word
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: bare
        ---
'''

edit('walk.lm2', [
    ('''        state_holder_to_ref_lmx_checks:
            state :@WalkState
''', WALK_GROUP + '''        state_holder_to_ref_lmx_checks:
            state :@WalkState
'''),
    ('''                        described :@KernelLmx Walk\\state_group_to_ref_lmx\\result(state state\\group)
                        state\\stepped := stepped_kept
''', '''                        described :@KernelLmx Walk\\state_group_to_ref_lmx\\result(state state\\group)
                        state\\stepped := stepped_kept
                        # a call through a bare `@`: the row is found at run time (calls.lm2), and only an `int` is taken so far
                        by_record :@KernelLmx Walk\\state_slot_to_ref_lmx_bare_call\\target(state inner)
                        if: by_record != 0 && described = Literal\\arena_spelled\\system(arena "int")
                            runner :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Calls" "code_word_result_to_int")
                            if: runner = 0
                                return: Walk\\state_form_to_int\\note(state "a call through a bare pointer (the kernel of the program has no Calls)" 0)
                            temp :size_t state\\array_serial
                            state\\array_serial := state\\array_serial + 1U
                            if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_r") != 0 || LowerOut\\text_number_to_int\\write(text temp) != 0 || LowerOut\\text_word_to_int\\add(text " :int 0\\n") != 0
                                return: 2
                            if: LowerOut\\text_count_to_int\\spaces(text indent) != 0
                                return: 2
                            state\\callee := runner
                            if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                                return: 2
                            state\\callee := 0
                            if: LowerOut\\text_word_to_int\\add(text "(cast: (@) ") != 0
                                return: 2
                            # the value the name holds, read as any read of it: a variable of the root is a place of the graph
                            state\\wanted := by_record
                            written_name :int Walk\\state_slot_text_to_int\\named(state inner text)
                            if: written_name != 0
                                return: written_name
                            if: LowerOut\\text_word_to_int\\add(text ") \\"int\\" @lm_r") != 0 || LowerOut\\text_number_to_int\\write(text temp) != 0 || LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                                return: 2
                            if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "return: lm_r") != 0 || LowerOut\\text_number_to_int\\write(text temp) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                                return: 2
                            state\\ret_done := 1
                            return: 0
'''),
])
print('applied bare')
# the rows
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'bare-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('bare rows written')
