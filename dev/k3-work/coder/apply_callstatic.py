"""`call(@C)` and `call(args := @A, code := @C)` with both written (LMX_semantics 7.2.2), on the translator and
sys.translate: the ordinary call it is, `C(x := A\\x ...)` (a written number stands for itself), read as written and
written as any other call, so that it costs no more. Over apply_call.py (the interpreter's road).

Usage: python3 -I apply_callstatic.py TREE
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


GROUPS = '''        # THE CALL OF A WRITTEN TARGET: `call(@C)`, `call(args := @A, code := @C)` are `C()`, `C(x := A\\x ...)`
        state_holder_to_ref_lmx_call:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            unfolded:
                arena :@KernelArena state\\arena
                if: holder = 0 || length(holder) = 0U || length(holder) > 2U
                    return: 0
                cells :@@ (cast: (@@) holder\\storage)
                code_cell :@@ 0
                args_cell :@@ 0
                first_cell :@@ 0
                second_cell :@@ 0
                plain :size_t 0U
                at :size_t 0U
                while: at < length(holder)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) cells[at])
                        sides :@@ (cast: (@@) pair\\storage)
                        named :@KernelLmx Names\\arena_slot\\lookup(arena sides)
                        if: length(pair) != 2U || named = 0
                            return: 0
                        if: Printer\\arena_name_word\\equals(arena named "code") != 0
                            code_cell := sides + 1U
                        else:
                            if: Printer\\arena_name_word\\equals(arena named "args") = 0
                                return: 0
                            args_cell := sides + 1U
                    else:
                        if: plain = 0U
                            first_cell := cells + at
                        else:
                            second_cell := cells + at
                        plain := plain + 1U
                    at := at + 1U
                if: plain = 1U && code_cell = 0
                    code_cell := first_cell
                if: plain = 2U && code_cell = 0 && args_cell = 0
                    args_cell := first_cell
                    code_cell := second_cell
                if: code_cell = 0
                    return: 0
                text :@LowerText LowerOut\\to_ref_text\\new()
                material :@LowerText LowerOut\\to_ref_text\\new()
                if: text = 0 || material = 0
                    return: 0
                if: Walk\\state_slot_text_to_int_path\\written(state code_cell text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 0
                if: args_cell != 0
                    if: Walk\\state_slot_text_to_int_path\\written(state args_cell material) != 0 || Walk\\state_slot_to_ref_lmx_addressed\\structure(state args_cell) = 0
                        return: 0
                    held :@KernelLmx Walk\\state_slot_to_ref_lmx_addressed\\structure(state args_cell)
                    members :@@ (cast: (@@) held\\storage)
                    member :size_t 0U
                    given :size_t 0U
                    while: member < length(held)
                        kind :int Printer\\arena_place\\field(arena members + member)
                        if: kind = Printer\\field\\comment || kind = Printer\\field\\skip || kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                            member := member + 1U
                            continue
                        name :@KernelLmx Names\\arena_slot\\lookup(arena members + member)
                        written_value :@@ 0
                        if: kind = Printer\\field\\frame && name != 0 && Printer\\arena_name_word\\equals(arena name ":=") != 0
                            both :@KernelLmx (cast: (@KernelLmx) members[member])
                            if: length(both) != 2U
                                return: 0
                            halves :@@ (cast: (@@) both\\storage)
                            name := Names\\arena_slot\\lookup(arena halves)
                            if: Printer\\arena_place\\field(arena halves + 1U) != Printer\\field\\literal
                                return: 0
                            written_value := halves + 1U
                        else:
                            if: kind != Printer\\field\\declaration && kind != Printer\\field\\record
                                return: 0
                        if: name = 0
                            return: 0
                        if: given != 0U && LowerOut\\text_char_to_int\\put(text ' ') != 0
                            return: 0
                        if: LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text " := ") != 0
                            return: 0
                        if: written_value != 0
                            if: LowerOut\\text_name_to_int\\add(text Names\\arena_slot\\lookup(arena written_value)) != 0
                                return: 0
                        else:
                            if: LowerOut\\text_bytes_count_to_int\\add(text material\\bytes material\\used) != 0 || LowerOut\\text_char_to_int\\put(text '\\\\') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0
                                return: 0
                        given := given + 1U
                        member := member + 1U
                if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                    return: 0
                root :@KernelLmx 0
                document :@P0Document Reader\\arena_source_count\\read(arena (cast: (@char) text\\bytes) text\\used)
                if: document != 0
                    if: document\\code = 0
                        root := document\\root
                    Document\\document\\close(document)
                LowerOut\\text_to_int\\release(text)
                LowerOut\\text_to_int\\release(material)
                if: root != 0 && (Builder\\arena_root\\graph(arena root) != 0 || length(root) != 1U)
                    return: 0
                if: root != 0
                    root\\parent := holder
                return: root
        ---
        # 1 where `call` is the word of the language: no Structure of the program is named so, but for the frame that is the call itself, which a statement of its own declares
        state_holder_to_int_call:
            state :@WalkState
            name :@KernelLmx
            holder :@KernelLmx
            return: int
            own_word:
                found :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state name)
                if: found = 0 || found = holder
                    return: 1
                # another statement `call(...)` of the program is found by this name too: its cells are `@`, `code :=`, `args :=` or a name, which no method named call holds
                arena :@KernelArena state\\arena
                if: length(found) = 0U || length(found) > 2U
                    return: 0
                cells :@@ (cast: (@@) found\\storage)
                at :size_t 0U
                while: at < length(found)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    head :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: field != Printer\\field\\atom && (field != Printer\\field\\frame || head = 0 || (Printer\\arena_name_word\\equals(arena head "@") = 0 && Printer\\arena_name_word\\equals(arena head ":=") = 0))
                        return: 0
                    at := at + 1U
                return: 1
        ---
        # the written path of an address: `@A`, `@(A\\B)`, `@A\\B`
        state_slot_text_to_int_path:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            written:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field = Printer\\field\\atom
                    if: name = 0
                        return: 1
                    return: LowerOut\\text_name_to_int\\add(text name)
                if: field != Printer\\field\\frame && field != Printer\\field\\group
                    return: 1
                held :@KernelLmx (cast: (@KernelLmx) slot@)
                if: held = 0 || length(held) = 0U
                    return: 1
                cells :@@ (cast: (@@) held\\storage)
                if: field = Printer\\field\\group || (name != 0 && Printer\\arena_name_word\\equals(arena name "@") != 0)
                    if: length(held) != 1U
                        return: 1
                    return: written(state cells text)
                if: name = 0 || Printer\\arena_name_word\\equals(arena name "\\\\") = 0
                    return: 1
                at :size_t 0U
                while: at < length(held)
                    if: at != 0U && LowerOut\\text_char_to_int\\put(text '\\\\') != 0
                        return: 1
                    if: written(state cells + at text) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
'''

sub('''        state_holder_to_ref_lmx_checks:
            state :@WalkState
''', GROUPS + '''        state_holder_to_ref_lmx_checks:
            state :@WalkState
''')

# the typing of a call
sub('''                if: label != 0 && Printer\\arena_name_word\\equals(arena label "satisfies") != 0 && Walk\\state_name_to_ref_lmx\\structure(state label) = 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := Literal\\arena_spelled\\system(arena "int")
                    return: 0
''', '''                if: label != 0 && Printer\\arena_name_word\\equals(arena label "satisfies") != 0 && Walk\\state_name_to_ref_lmx\\structure(state label) = 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := Literal\\arena_spelled\\system(arena "int")
                    return: 0
                if: label != 0 && Printer\\arena_name_word\\equals(arena label "call") != 0 && Walk\\state_holder_to_int_call\\own_word(state label (cast: (@KernelLmx) slot@)) != 0
                    unfolded_of :@KernelLmx Walk\\state_holder_to_ref_lmx_call\\unfolded(state (cast: (@KernelLmx) slot@))
                    if: unfolded_of != 0
                        return: Walk\\state_slot_out_to_int\\type(state (cast: (@@) unfolded_of\\storage) out)
''')

# the writing of a call: before the frame is taken as the call of a method, so that it writes the target's own call
sub('''                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name != 0 && Walk\\state_head_to_int\\through(state name) != 0 && length(holder) = 1U
                    return: plain()
''', '''                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name != 0 && Printer\\arena_name_word\\equals(arena name "call") != 0 && Walk\\state_holder_to_int_call\\own_word(state name holder) != 0
                    written_call :@KernelLmx Walk\\state_holder_to_ref_lmx_call\\unfolded(state holder)
                    if: written_call != 0
                        if: state\\fault_value = slot
                            state\\fault_value := (cast: (@@) written_call\\storage)
                        return: node(state (cast: (@@) written_call\\storage) text)
                if: name != 0 && Walk\\state_head_to_int\\through(state name) != 0 && length(holder) = 1U
                    return: plain()
''')

p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied callstatic')
# the rows
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'callstatic-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    (tree / 'lmx-dev/kernel-3/tests').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/tests' / f).write_bytes((HERE / 'kernel-3/tests' / f).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('callstatic rows written')
