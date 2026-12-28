"""`code()` by a bare place (LMX_semantics :922, "A pointer variable calls its stored target"; opus): what is supplied decides. Written
code stays a piece as before; the name of a place that holds an address is called by its target; an input whose `code()` value is
taken is a value, not a piece. Over apply_bare.py.

Usage: python3 -I apply_code.py TREE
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


# the call by a record with no value taken (wanted 0), and the piece a caller supplies for an address
edit('calls.lm2', [
    ('''                                if: length(said) != 1U || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena (cast: (@@) said\\storage)) wanted) = 0
''', '''                                if: wanted != 0 && (length(said) != 1U || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena (cast: (@@) said\\storage)) wanted) = 0)
'''),
    ('''                if: described = 0
                    return: Calls\\code_word_result_to_int\\refused("a call that gives no value is used as a value")
''', '''                if: described = 0 && wanted != 0
                    return: Calls\\code_word_result_to_int\\refused("a call that gives no value is used as a value")
'''),
    ('''        # A CALL BY THE RECORD OF A METHOD, made by compiled code:''', '''        # THE PIECE A CALLER SUPPLIES FOR A PLACE THAT HOLDS AN ADDRESS: its context is that address, and calling it calls the target by its record; what the target gives is dropped
        code_word_piece_to_int:
            context :@
            failure :@size_t
            return: int
            piece:
                dropped :@ Memory\\count_size\\allocate(64U 1U)
                if: dropped = 0
                    return: Calls\\code_word_result_to_int\\refused("a call by a record: memory is short")
                Calls\\code_word_result_to_int\\called(context 0 dropped)
                Memory\\address\\free(dropped)
                return: 0
        ---
        # A CALL BY THE RECORD OF A METHOD, made by compiled code:'''),
])

edit('walk.lm2', [
    # (a) a piece is an input the method calls as a statement: where the value is taken there is no piece, the input holds the address
    ('''                    kind :int Printer\\arena_place\\field(arena cells + at)
                    if: kind = Printer\\field\\frame || kind = Printer\\field\\group
                        inner :@KernelLmx (cast: (@KernelLmx) cells[at])
                        if: inner != 0
                            if: kind = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = name && length(inner) = 0U
                                return: 1
''', '''                    kind :int Printer\\arena_place\\field(arena cells + at)
                    if: kind = Printer\\field\\frame
                        consumer :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: consumer != 0 && consumer != name && (Printer\\arena_name_word\\equals(arena consumer "return") != 0 || Printer\\arena_name_word\\equals(arena consumer ":=") != 0 || Operations\\list_name_to_ref_sign\\row(state\\ops consumer) != 0)
                            at := at + 1U
                            continue
                    if: kind = Printer\\field\\frame || kind = Printer\\field\\group
                        inner :@KernelLmx (cast: (@KernelLmx) cells[at])
                        if: inner != 0
                            if: kind = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = name && length(inner) = 0U
                                return: 1
'''),
    # (b) a piece actual that is the name of a place holding an address: the record calls the target
    ('''                k := 0U
                while: k < handed
                    actual :@@ (cast: (@@) actuals[k])
                    number :size_t numbers_here[k]
                    receiver :@KernelLmx (cast: (@KernelLmx) receivers_here[k])
''', '''                k := 0U
                while: k < handed
                    actual :@@ (cast: (@@) actuals[k])
                    number :size_t numbers_here[k]
                    receiver :@KernelLmx (cast: (@KernelLmx) receivers_here[k])
                    if: Walk\\state_slot_to_ref_lmx_address_held\\named(state actual) != 0
                        runner :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Calls" "code_word_piece_to_int")
                        if: runner = 0
                            return: Walk\\state_form_to_int\\note(state "a call through a bare pointer (the kernel of the program has no Calls)" 0)
                        if: LowerOut\\text_count_to_int\\spaces(before indent) != 0 || LowerOut\\text_word_to_int\\add(before "lm_rec") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before " :lm_record\\n") != 0
                            return: 2
                        if: LowerOut\\text_count_to_int\\spaces(before indent) != 0 || LowerOut\\text_word_to_int\\add(before "lm_rp") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before " :@lm_record @lm_rec") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before "\\n") != 0
                            return: 2
                        if: LowerOut\\text_count_to_int\\spaces(before indent) != 0 || LowerOut\\text_word_to_int\\add(before "lm_rp") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before "\\\\entry := (cast: (@) @") != 0
                            return: 2
                        kept_callee :@KernelLmx state\\callee
                        state\\callee := runner
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 before) != 0
                            return: 2
                        state\\callee := kept_callee
                        if: LowerOut\\text_word_to_int\\add(before ")\\n") != 0 || LowerOut\\text_count_to_int\\spaces(before indent) != 0 || LowerOut\\text_word_to_int\\add(before "lm_rp") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before "\\\\context := (cast: (@) ") != 0
                            return: 2
                        if: Walk\\state_slot_text_to_int\\node(state actual before) != 0
                            return: 2
                        if: LowerOut\\text_word_to_int\\add(before ")\\n") != 0
                            return: 2
                        k := k + 1U
                        continue
'''),
    ('''        state_holder_to_ref_lmx_checks:
            state :@WalkState
''', '''        # the name in the atom at slot where it stands for a place that holds an address (TYPE `@`), else 0: a supplied address is no written code
        state_slot_to_ref_lmx_address_held:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            named:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && word != 0 && Printer\\arena_name_word\\equals(arena word "@") != 0
                    return: word
                # `@G\\m` without brackets is a path whose first step is `@G`
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && word != 0 && Printer\\arena_name_word\\equals(arena word "\\\\") != 0 && slot@ != 0
                    walked :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(walked) > 0U
                        first_step :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) walked\\storage))
                        if: first_step != 0 && Printer\\arena_name_word\\equals(arena first_step "@") != 0
                            return: word
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\atom || word = 0
                    return: 0
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := word
                state\\found := 0
                held :@KernelLmx 0
                if: Walk\\state_to_int\\find(state) = 1 && state\\found = Types\\arena_to_ref_lmx\\pointer(arena)
                    held := word
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: held
        ---
        state_holder_to_ref_lmx_checks:
            state :@WalkState
'''),
])
# the interpreter, by the same rule
edit('interpreter.lm2', [
    # a supplied "piece" that is the name of a place with an address: the target is called
    ('''                        if: entry != 0
                            caller_frame :@InterpreterFrame state\\frame
                            state\\frame := (cast: (@InterpreterFrame) entry[1])
''', '''                        if: entry != 0
                            at_slot :@@ (cast: (@@) entry[0])
                            of_at :@KernelLmx Names\\arena_slot\\lookup(arena at_slot)
                            written_address :int 0
                            if: Printer\\arena_place\\field(arena at_slot) = Printer\\field\\frame && of_at != 0 && Printer\\arena_name_word\\equals(arena of_at "@") != 0
                                written_address := 1
                            if: Printer\\arena_place\\field(arena at_slot) = Printer\\field\\frame && of_at != 0 && Printer\\arena_name_word\\equals(arena of_at "\\\\") != 0 && at_slot@ != 0
                                walked :@KernelLmx (cast: (@KernelLmx) at_slot@)
                                if: length(walked) > 0U
                                    first_step :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) walked\\storage))
                                    if: first_step != 0 && Printer\\arena_name_word\\equals(arena first_step "@") != 0
                                        written_address := 1
                            if: written_address != 0
                                before_at :@InterpreterFrame state\\frame
                                state\\frame := (cast: (@InterpreterFrame) entry[1])
                                taken_at :int Interpreter\\state_slot_to_int\\computed(state at_slot)
                                state\\frame := before_at
                                if: taken_at != Interpreter\\flows\\next
                                    return: taken_at
                                written_target :@KernelLmx Interpreter\\state_address_to_ref_lmx_target\\held(state (cast: (@) (cast: (uintptr_t) state\\answer\\magnitude)))
                                if: written_target != 0 && written_target\\parent != 0
                                    return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state written_target actuals 0)
                            if: Printer\\arena_place\\field(arena at_slot) = Printer\\field\\atom
                                kept_here :@InterpreterFrame state\\frame
                                state\\frame := (cast: (@InterpreterFrame) entry[1])
                                there :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena at_slot))
                                state\\frame := kept_here
                                if: there != 0 && there@ != 0
                                    supplied_target :@KernelLmx Interpreter\\state_record_to_ref_lmx_target\\targeted(state (cast: (@byte) there@))
                                    if: supplied_target != 0 && supplied_target\\parent != 0
                                        return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state supplied_target actuals 0)
                            caller_frame :@InterpreterFrame state\\frame
                            state\\frame := (cast: (@InterpreterFrame) entry[1])
'''),
    # `p()` where p is a bare `@`: the target it holds
    ('''                    if: held_at != 0 && held_at@ != 0
                        labels := Interpreter\\state_type_to_ref_lmx_record\\signature(state Records\\value\\type_of((cast: (@byte) held_at@)))
''', '''                    if: held_at != 0 && held_at@ != 0 && length(holder) = 0U && Records\\value\\type_of((cast: (@byte) held_at@)) = Types\\arena_to_ref_lmx\\pointer(arena)
                        if: ((cast: (@@) held_at@))[0] = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a call through a null pointer")
                        bare_target :@KernelLmx Interpreter\\state_record_to_ref_lmx_target\\targeted(state (cast: (@byte) held_at@))
                        if: bare_target != 0 && bare_target\\parent != 0
                            return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state bare_target actuals 0)
                    if: held_at != 0 && held_at@ != 0
                        labels := Interpreter\\state_type_to_ref_lmx_record\\signature(state Records\\value\\type_of((cast: (@byte) held_at@)))
'''),
    ('''        state_record_to_ref_ref:
            state :@InterpreterState
''', '''        state_address_to_ref_lmx_target:
            state :@InterpreterState
            address :@
            return: @KernelLmx
            # the method an address stands for: the Structure itself, else the method of the row whose entry it is; 0 where it stands for neither
            held:
                arena :@KernelArena state\\arena
                at :@byte (cast: (@byte) address)
                if: at = 0
                    return: 0
                if: Arena\\arena_address\\held_value(arena at) != 0 && Arena\\arena_address\\in_array(arena at) = 0 && Records\\value\\type_of(at) = Types\\arena_to_ref_lmx\\structure(arena)
                    return: (cast: (@KernelLmx) at)
                return: NativeRows\\arena_address_to_ref_lmx\\coded(arena address)
        ---
        state_record_to_ref_lmx_target:
            state :@InterpreterState
            record :@byte
            return: @KernelLmx
            # the method that a bare `@` place holds; 0 where the place is no bare `@` or holds neither a method's Structure nor its entry
            targeted:
                arena :@KernelArena state\\arena
                if: record = 0 || Records\\value\\type_of(record) != Types\\arena_to_ref_lmx\\pointer(arena)
                    return: 0
                return: Interpreter\\state_address_to_ref_lmx_target\\held(state ((cast: (@@) record))[0])
        ---
        state_record_to_ref_ref:
            state :@InterpreterState
'''),
])
print('applied code')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'code-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
    rowed = {r.split('\t')[0]: r for r in rows}
    lines = [rowed.get(line.split('\t')[0], line) for line in lines]
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('code rows written')
