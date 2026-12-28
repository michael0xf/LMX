"""A value held as a reference to an Array (`bigint`) in a letter: the letter carried the reference alone, for the TYPE is no pointer for the language
(mac, 28 December: the asker read an all-zero Array on macOS). Where the TYPE is described it now answers `held_array`, and both roads of a letter move
the Array into the letter's arena by the graph copier: `travelled` (a result, a thrown value, an argument of the interpreter) and `ask_type_place` (an
argument of compiled code). `decimal` and `real` are their 16 bytes and go as before. Over 229. Usage: python3 -I apply_bigintletter.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])


def edit(name, pairs):
    p = tree / 'lmx-dev/kernel-3/kernel' / name
    raw = p.read_bytes()
    s = raw.decode('utf-8').replace('\r\n', '\n')
    for old, new, count in pairs:
        assert s.count(old) == count, (name, s.count(old), old[:100])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in raw else '\n').encode('utf-8'))


edit('types.lm2', [('''                return: (cast: (int) (type = roots\\bigint_type))
''', '''                return: (cast: (int) (type = roots\\bigint_type))
            # whether the value of the TYPE is a reference to an Array of the graph that the language does not see as a pointer: a number held so (the family
            # pointer with a numeric class), `bigint` the first of the kind; whoever moves a value out of its arena moves the Array with it
            held_array:
                if: type = 0
                    return: 0
                holding :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                return: (cast: (int) (holding\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\item_to_ref_lmx\\numeric(type) != 0))
''', 1)])

# the readers that ask «a pointer of the language, or a value held so» ask the description
edit('interpreter.lm2', [('''Types\\arena_type_to_int\\bigint_cell(state\\arena type) = 0))
''', '''Types\\arena_type_to_int\\held_array(state\\arena type) = 0))
''', 1)])
edit('conversion_table.lm2', [('''                return: (cast: (int) (fields\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\bigint_cell(arena type) = 0))
''', '''                return: (cast: (int) (fields\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\held_array(arena type) = 0))
''', 1)])
edit('calls.lm2', [('''                if: fields\\family != Types\\arena_to_ref_lmx\\pointer(arena) || Types\\arena_type_to_int\\bigint_cell(arena type) != 0
''', '''                if: fields\\family != Types\\arena_to_ref_lmx\\pointer(arena) || Types\\arena_type_to_int\\held_array(arena type) != 0
''', 1), ('''                if: holding\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\bigint_cell(arena type) = 0
''', '''                if: holding\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\held_array(arena type) = 0
''', 1)])
edit('l1_graph.lm2', [('''Types\\arena_type_to_int\\bigint_cell(arena current) != 0
''', '''Types\\arena_type_to_int\\held_array(arena current) != 0
''', 2)])
edit('names.lm2', [('''Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\bigint_cell(arena into) = 0''', '''Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\held_array(arena into) = 0''', 1)])
edit('walk.lm2', [('''Types\\arena_to_ref_lmx\\pointer(arena) || Types\\arena_type_to_int\\bigint_cell(arena result) != 0''', '''Types\\arena_to_ref_lmx\\pointer(arena) || Types\\arena_type_to_int\\held_array(arena result) != 0''', 1)])
edit('writer.lm2', [('''Types\\arena_type_to_int\\bigint_cell(arena Records\\value\\type_of(value)) = 0 && (cast: (@@) value)@ != 0
''', '''Types\\arena_type_to_int\\held_array(arena Records\\value\\type_of(value)) = 0 && (cast: (@@) value)@ != 0
''', 1)])

# a handler's local of such a TYPE is a pointer in C: declared as one, its 0 is a null pointer (`bigint 0` there was written as an empty text)
edit('walk.lm2', [('''                if: LowerOut\\text_word_to_int\\add(line "    ") != 0 || Walk\\state_word_first_second_text_to_int\\numbered(state word first second line) != 0 || LowerOut\\text_word_to_int\\add(line " :") != 0 || Walk\\state_model_text_to_int\\spelled(state type line) != 0 || LowerOut\\text_word_to_int\\add(line " 0\\n") != 0
''', '''                spelled_as :int 0
                if: LowerOut\\text_word_to_int\\add(line "    ") != 0 || Walk\\state_word_first_second_text_to_int\\numbered(state word first second line) != 0 || LowerOut\\text_word_to_int\\add(line " :") != 0
                    spelled_as := 2
                if: spelled_as = 0 && Types\\arena_type_to_int\\held_array(state\\arena type) != 0
                    spelled_as := LowerOut\\text_word_to_int\\add(line "@KernelLmx")
                else:
                    if: spelled_as = 0
                        spelled_as := Walk\\state_model_text_to_int\\spelled(state type line)
                if: spelled_as != 0 || LowerOut\\text_word_to_int\\add(line " 0\\n") != 0
''', 1)])

edit('exchange.lm2', [
    ('''                if: Interpreter\\state_type_to_int\\pointered(state value\\type) = 0
                    return: Interpreter\\state_type_value_to_ref_byte\\record(state value\\type value)
''', '''                if: Interpreter\\state_type_to_int\\pointered(state value\\type) = 0
                    carried_cell :@byte Interpreter\\state_type_value_to_ref_byte\\record(state value\\type value)
                    if: Exchange\\source_destination_record_type_to_int_held\\moved(arena state\\arena carried_cell value\\type) != 0
                        return: 0
                    return: carried_cell
''', 1),
    ('''                slots[ask\\given] := (cast: (@) Records\\arena_description_source\\write(ask\\donor, Literal\\arena_spelled\\system(ask\\donor type), place))
''', '''                said :@KernelLmx Literal\\arena_spelled\\system(ask\\donor type)
                made :@byte Records\\arena_description_source\\write(ask\\donor, said, place)
                if: Exchange\\source_destination_record_type_to_int_held\\moved(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) ask\\donor made said) != 0
                    made := 0
                slots[ask\\given] := (cast: (@) made)
''', 1),
    ('''        ---
        arena_state_value_to_ref_byte:
''', '''        ---
        source_destination_record_type_to_int_held:
            @KernelArena: source destination
            record :@byte
            type :@KernelLmx
            return: int
            # a value held as a reference to an Array goes with its Array: the cell at `record`, which stands in destination, takes a copy of the Array that
            # stands in source. 0, or 1 where memory is short
            moved:
                if: record = 0 || type = 0 || Types\\arena_type_to_int\\held_array(destination type) = 0 || (cast: (@@) record)@ = 0
                    return: 0
                array :@KernelLmx GraphTransfer\\source_destination_graph_eternal_roots\\copy(source destination (cast: (@KernelLmx) (cast: (@@) record)@) 0)
                if: array = 0
                    return: 1
                (cast: (@@) record)@ := (cast: (@) array)
                return: 0
        ---
        arena_state_value_to_ref_byte:
''', 1),
])
print('applied bigint letter')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'bigintletter-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('bigint letter rows written')
