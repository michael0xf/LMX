"""An Array named without `@` is no address (author, 25 December: «адрес это адрес», docs/DECISIONS.md; LMX_semantics
12.1.3): into a bare pointer or a pointer to a Structure it is refused, on the translator and the interpreter alike; a
pointer to an element was refused already.

Usage: python3 -I apply_arrayaddress.py TREE   (over the join)
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
KERNEL = tree / 'lmx-dev/kernel-3/kernel'
WORDS = 'an Array is no address: the address of the Array is written, @a'


def edit(name, pairs):
    p = KERNEL / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


edit('walk.lm2', [
    ('''                # an Array is a Structure: its header's address is what `@KernelLmx` and every other pointer to a Structure hold
                if: given\\family = Types\\arena_to_ref_lmx\\characters(arena) && wanted\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                    headed :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena into)
                    if: headed != 0
                        headed_fields :@KernelTypeFields (cast: (@KernelTypeFields) headed\\storage)
                        if: headed_fields\\family = Types\\arena_to_ref_lmx\\structure(arena)
                            return: 1
''', '''                # an Array named without `@` is no address for a pointer, bare, to an Array or to a Structure alike: its address is written, `@a` (LMX_semantics 12.1.3; a pointer to an element is refused below)
                if: given\\family = Types\\arena_to_ref_lmx\\characters(arena) && wanted\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                    headed :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena into)
                    headed_word :@KernelLmx Names\\arena_slot\\lookup(arena value)
                    headed_named :int (cast: (int) (Printer\\arena_place\\field(arena value) = Printer\\field\\atom))
                    if: Printer\\arena_place\\field(arena value) = Printer\\field\\frame && headed_word != 0 && Walk\\lmx_text_to_int\\among(headed_word "\\\\") != 0
                        headed_named := 1
                    headed_structure :int 0
                    headed_whole :int (cast: (int) (headed = 0))
                    if: headed != 0
                        headed_fields :@KernelTypeFields (cast: (@KernelTypeFields) headed\\storage)
                        if: headed_fields\\family = Types\\arena_to_ref_lmx\\structure(arena)
                            headed_structure := 1
                            headed_whole := 1
                        if: headed_fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                            headed_whole := 1
                    if: headed_named != 0 && headed_whole != 0
                        state\\wanted := headed_word
                        Walk\\state_rule_to_int\\refuse(state "an Array is no address: the address of the Array is written, @a")
                        return: 0
                    if: headed_structure != 0
                        return: 1
'''),
])

# the address written: `@a` of an Array goes into a pointer to a Structure (an Array is a Structure, its header stands in the arena), and is returned
edit('walk.lm2', [
    ('''                # a number into a pointer is what the table says it is: its rows into an address are the only ones (`size_t` into `@`)
''', '''                # `@a` of an Array into a pointer to a Structure: the header's address
                if: wanted\\family = Types\\arena_to_ref_lmx\\pointer(arena) && given\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                    into_of :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena into)
                    from_of :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena from)
                    if: into_of != 0 && from_of != 0 && ((cast: (@KernelTypeFields) into_of\\storage))\\family = Types\\arena_to_ref_lmx\\structure(arena) && ((cast: (@KernelTypeFields) from_of\\storage))\\family = Types\\arena_to_ref_lmx\\characters(arena)
                        return: 1
                # a number into a pointer is what the table says it is: its rows into an address are the only ones (`size_t` into `@`)
'''),
    ('''                    if: Walk\\arena_list_to_size_t\\operands(arena body) = 1U && Walk\\state_slot_to_int\\frame_address(state inner) != 0 && Walk\\state_slot_to_int_cells\\celled(state inner) = 0
''', '''                    # the address of a local Array is its header, which stands in the arena and not in the frame: it goes out as written
                    if: Walk\\arena_list_to_size_t\\operands(arena body) = 1U && Walk\\state_slot_to_int\\frame_address(state inner) != 0 && Walk\\state_slot_to_int_cells\\celled(state inner) = 0 && Printer\\arena_place\\field(arena inner) = Printer\\field\\frame
                        addressed_of :@KernelLmx (cast: (@KernelLmx) inner@)
                        if: addressed_of != 0 && length(addressed_of) = 1U
                            addressed_cell :@@ (cast: (@@) addressed_of\\storage)
                            if: Printer\\arena_place\\field(arena addressed_cell) = Printer\\field\\atom
                                kept_wanted_of :@KernelLmx state\\wanted
                                kept_found_of :@KernelLmx state\\found
                                state\\wanted := Names\\arena_slot\\lookup(arena addressed_cell)
                                state\\found := 0
                                array_here :int 0
                                if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) != 0 && Walk\\arena_type_to_int\\pointer(arena state\\found) = 0
                                    array_here := 1
                                state\\wanted := kept_wanted_of
                                state\\found := kept_found_of
                                if: array_here != 0
                                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "return: ") != 0
                                        return: 2
                                    whole_part :int Walk\\state_slot_indent_text_to_int\\expression(state addressed_cell indent text)
                                    if: whole_part != 0
                                        return: whole_part
                                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                                        return: 2
                                    state\\ret_done := 1
                                    return: 0
                    if: Walk\\arena_list_to_size_t\\operands(arena body) = 1U && Walk\\state_slot_to_int\\frame_address(state inner) != 0 && Walk\\state_slot_to_int_cells\\celled(state inner) = 0
'''),
])

# the interpreter: a call's actual, a declaration and an assignment
edit('interpreter.lm2', [
    ('''                                passed := Interpreter\\state_slot_to_ref_byte\\arrayed(state valued)
''', '''                                passed := Interpreter\\state_slot_to_ref_byte\\arrayed(state valued)
                                if: passed != 0 && Interpreter\\state_group_position_to_ref_lmx\\input_array(state callee\\parent target) = 0 && of_sys = 0
                                    flow := Interpreter\\state_rule_to_int\\refuse(state "an Array is no address: the address of the Array is written, @a")
                                    passed := 0
'''),
    ('''                            flow := Interpreter\\state_slot_to_int\\computed(state value_at)
                    ---
''', '''                            if: Interpreter\\state_type_slot_to_int_unaddressed\\unaddressed(state type value_at) != 0
                                return: Interpreter\\state_rule_to_int\\refuse(state "an Array is no address: the address of the Array is written, @a")
                            flow := Interpreter\\state_slot_to_int\\computed(state value_at)
                    ---
'''),
    ('''                placed_to :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state of_record)
                if: placed_to != 0 && Printer\\arena_name_word\\equals(arena word ":=") != 0
''', '''                if: Printer\\arena_name_word\\equals(arena word ":=") != 0 && Interpreter\\state_type_slot_to_int_unaddressed\\unaddressed(state of_record cells + 1U) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an Array is no address: the address of the Array is written, @a")
                placed_to :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state of_record)
                if: placed_to != 0 && Printer\\arena_name_word\\equals(arena word ":=") != 0
'''),
    ('''        state_destination_source_to_int:
''', '''        # 1 where a pointer that is no element's receives the value named without `@` and it is an Array
        state_type_slot_to_int_unaddressed:
            state :@InterpreterState
            type :@KernelLmx
            slot :@@
            return: int
            unaddressed:
                arena :@KernelArena state\\arena
                if: type = 0 || Records\\value\\type_of((cast: (@byte) type)) = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                if: fields\\family != Types\\arena_to_ref_lmx\\pointer(arena)
                    return: 0
                behind_of :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state type)
                if: behind_of != 0
                    behind_fields :@KernelTypeFields (cast: (@KernelTypeFields) behind_of\\storage)
                    if: behind_fields\\family != Types\\arena_to_ref_lmx\\structure(arena) && behind_fields\\family != Types\\arena_to_ref_lmx\\characters(arena)
                        return: 0
                field :int Printer\\arena_place\\field(arena slot)
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field != Printer\\field\\atom && (field != Printer\\field\\frame || word = 0 || Printer\\arena_name_word\\equals(arena word "\\\\") = 0)
                    return: 0
                return: (cast: (int) (Interpreter\\state_slot_to_ref_byte\\arrayed(state slot) != 0))
        ---
        state_destination_source_to_int:
'''),
])
print('applied arrayaddress')
# the programs and the rows
HERE = pathlib.Path(__file__).resolve().parent
table = HERE / 'arrayaddress-rows.tsv'
rows = [r for r in table.read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    src = HERE / 'kernel-3' / f[3:] if f.startswith('../') else HERE / 'kernel-3/tests' / f
    (tree / 'lmx-dev/kernel-3/tests' / f).write_bytes(src.read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
b = q.read_bytes()
nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {line.split('\t')[0] for line in lines}
rowed = {r.split('\t')[0]: r for r in rows}
lines = [rowed.get(line.split('\t')[0], line) for line in lines]
lines += [r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('arrayaddress rows written')
