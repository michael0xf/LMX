"""`Holder\\code()` where `code` is a field of the TYPE `@` (opus: one rule for a place and a field): the target the field holds is
called by its record, in a returned value and as a statement, on both roads. Over apply_code.py.

Usage: python3 -I apply_field.py TREE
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


READ = '''        # a path that ends in a call with nothing written, `H\\\\code()`, where the last step is a field of the TYPE `@` of the Structure the steps before lead to: the read of that field, `H\\\\code`, as a parsed text; 0 for any other
        state_slot_to_ref_lmx_field_call:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            read:
                arena :@KernelArena state\\arena
                sign :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || sign = 0 || Printer\\arena_name_word\\equals(arena sign "\\\\") = 0
                    return: 0
                walked :@KernelLmx (cast: (@KernelLmx) slot@)
                if: walked = 0 || length(walked) < 2U
                    return: 0
                steps :@@ (cast: (@@) walked\\storage)
                last :size_t length(walked) - 1U
                if: Printer\\arena_place\\field(arena steps + last) != Printer\\field\\frame || length((cast: (@KernelLmx) steps[last])) != 0U
                    return: 0
                text :@LowerText LowerOut\\to_ref_text\\new()
                if: text = 0
                    return: 0
                found :@KernelLmx 0
                each :size_t 0U
                failed :int 0
                while: failed = 0 && each < last
                    word :@KernelLmx Names\\arena_slot\\lookup(arena steps + each)
                    if: word = 0 || Printer\\arena_place\\field(arena steps + each) != Printer\\field\\atom
                        failed := 1
                    else:
                        if: each = 0U
                            upper :@KernelLmx state\\group
                            state\\named := 0
                            while: state\\named = 0 && upper != 0
                                found := Walk\\state_holder_name_to_ref_lmx\\level(state upper word)
                                upper := upper\\parent
                        else:
                            found := Walk\\state_holder_name_to_ref_lmx\\level(state found word)
                        if: state\\named != 1 || found = 0
                            failed := 1
                        if: failed = 0 && (LowerOut\\text_name_to_int\\add(text word) != 0 || LowerOut\\text_char_to_int\\put(text '\\\\') != 0)
                            failed := 1
                    each := each + 1U
                called :@KernelLmx Names\\arena_slot\\lookup(arena steps + last)
                bare :int 0
                if: failed = 0 && called != 0 && found != 0
                    members :@@ (cast: (@@) found\\storage)
                    member :size_t 0U
                    while: member < length(found)
                        if: Printer\\arena_place\\field(arena members + member) = Printer\\field\\record && Names\\arena_slot\\lookup(arena members + member) = called
                            typed :@KernelLmx Printer\\arena_record_part_to_ref_lmx\\text(arena Printer\\arena_slot_to_ref_byte\\recorded(arena members + member) Printer\\part\\type 0U)
                            if: typed != 0 && Printer\\arena_name_word\\equals(arena typed "@") != 0
                                bare := 1
                        member := member + 1U
                root :@KernelLmx 0
                if: bare != 0 && LowerOut\\text_name_to_int\\add(text called) = 0 && LowerOut\\text_char_to_int\\put(text '\\n') = 0
                    document :@P0Document Reader\\arena_source_count\\read(arena (cast: (@char) text\\bytes) text\\used)
                    if: document != 0
                        if: document\\code = 0
                            root := document\\root
                        Document\\document\\close(document)
                LowerOut\\text_to_int\\release(text)
                if: root = 0 || Builder\\arena_root\\graph(arena root) != 0 || length(root) != 1U
                    return: 0
                root\\parent := (cast: (@KernelLmx) slot@)
                return: root
        ---
'''

edit('walk.lm2', [
    ('''        state_holder_to_ref_lmx_checks:
            state :@WalkState
''', READ + '''        state_holder_to_ref_lmx_checks:
            state :@WalkState
'''),
    # a returned value: the field's read in place of the name's
    ('''                        by_record :@KernelLmx Walk\\state_slot_to_ref_lmx_bare_call\\target(state inner)
                        if: by_record != 0 && described = Literal\\arena_spelled\\system(arena "int")
''', '''                        by_record :@KernelLmx Walk\\state_slot_to_ref_lmx_bare_call\\target(state inner)
                        of_field :@KernelLmx 0
                        if: by_record = 0
                            of_field := Walk\\state_slot_to_ref_lmx_field_call\\read(state inner)
                        if: (by_record != 0 || of_field != 0) && described = Literal\\arena_spelled\\system(arena "int")
'''),
    ('''                            state\\wanted := by_record
                            written_name :int Walk\\state_slot_text_to_int\\named(state inner text)
                            if: written_name != 0
                                return: written_name
''', '''                            written_name :int 0
                            if: of_field != 0
                                written_name := Walk\\state_slot_text_to_int\\node(state (cast: (@@) of_field\\storage) text)
                            else:
                                state\\wanted := by_record
                                written_name := Walk\\state_slot_text_to_int\\named(state inner text)
                            if: written_name != 0
                                return: written_name
'''),
    # a statement: the piece's entry on the field's value
    ('''                if: name != 0 && length(body) = 0U && Walk\\state_word_to_int_supplied\\supplied(state name) != 0
''', '''                stated_field :@KernelLmx Walk\\state_slot_to_ref_lmx_field_call\\read(state slot)
                if: stated_field != 0
                    piece_of :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Calls" "code_word_piece_to_int")
                    if: piece_of = 0
                        return: Walk\\state_form_to_int\\note(state "a call through a bare pointer (the kernel of the program has no Calls)" 0)
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0
                        return: 2
                    state\\callee := piece_of
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@) ") != 0
                        return: 2
                    state\\callee := 0
                    if: Walk\\state_slot_text_to_int\\node(state (cast: (@@) stated_field\\storage) text) != 0 || LowerOut\\text_word_to_int\\add(text ") 0)\\n") != 0
                        return: 2
                    return: 0
                if: name != 0 && length(body) = 0U && Walk\\state_word_to_int_supplied\\supplied(state name) != 0
'''),
])

edit('interpreter.lm2', [
    ('''                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base named)
                if: (callee = 0 || callee\\parent = 0) && Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group Names\\arena_slot\\lookup(arena steps)) != 0
''', '''                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base named)
                        # `H\\code()` where code is a field of the TYPE `@`: what it holds is called
                        if: (callee = 0 || callee\\parent = 0) && length((cast: (@KernelLmx) steps[last])) = 0U
                            members :@@ (cast: (@@) base\\storage)
                            member :size_t 0U
                            while: member < length(base)
                                if: Printer\\arena_place\\field(arena members + member) = Printer\\field\\record && Names\\arena_slot\\lookup(arena members + member) = named
                                    record :@byte (cast: (@byte) members[member])
                                    if: Records\\value\\type_of(record) = Types\\arena_to_ref_lmx\\pointer(arena)
                                        if: ((cast: (@@) record))[0] = 0
                                            return: Interpreter\\state_rule_to_int\\refuse(state "a call through a null pointer")
                                        held_target :@KernelLmx Interpreter\\state_record_to_ref_lmx_target\\targeted(state record)
                                        if: held_target != 0 && held_target\\parent != 0
                                            return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state held_target (cast: (@KernelLmx) steps[last]) 0)
                                member := member + 1U
                if: (callee = 0 || callee\\parent = 0) && Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group Names\\arena_slot\\lookup(arena steps)) != 0
'''),
])
print('applied field')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'field-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('field rows written')
