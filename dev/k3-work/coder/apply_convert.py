"""A2 (opus, 27 December): the primitive conversions in one place without the interpreter's state, `ConversionTable` — a conversion is a
route of the actor's table (LMX_semantics :247), so the interpreter and compiled code at run time ask the same methods. The interpreter
keeps its names and delegates; the words of a refusal stay the interpreter's. `filled` converts through it where the TYPEs differ.
Big numbers stay where they are (their conversions are calls of the library). Over apply_filled.py.

Usage: python3 -I apply_convert.py TREE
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


GROUPS = '''        # THE PRIMITIVE CONVERSIONS, one place that everybody asks, the interpreter and compiled code at run time. What a conversion gives is C's; whether it may be made is the actor's table
        value_to_int:
            value :@StaticValue
            return: int
            # 1 where the value is not zero
            truth:
                if: value\\floating = 2
                    return: (cast: (int) (value\\floated != (cast: (ldouble) 0)))
                return: (cast: (int) (value\\magnitude != 0ULL))
            # the value made a `bool`
            logical:
                said :int ConversionTable\\value_to_int\\truth(value)
                value\\floating := 0
                value\\exponent := 0
                value\\negative := 0
                value\\magnitude := (cast: (ulonglong) said)
                value\\type := 0
                return: 0
            # an exact decimal that is a whole number made one, 1; 0 where it is not, and the value stays as it was
            whole:
                if: value\\floating != 1
                    return: 0
                while: value\\exponent < 0 && value\\magnitude != 0ULL && value\\magnitude % 10ULL = 0ULL
                    value\\magnitude := value\\magnitude / 10ULL
                    value\\exponent := value\\exponent + 1
                if: value\\exponent < 0 && value\\magnitude != 0ULL
                    return: 0
                left :int value\\exponent
                while: left > 0
                    if: value\\magnitude > (cast: (ulonglong) -1) / 10ULL
                        return: 0
                    value\\magnitude := value\\magnitude * 10ULL
                    left := left - 1
                value\\exponent := 0
                value\\floating := 0
                return: 1
        ---
        arena_value_type_to_int:
            arena :@KernelArena
            value :@StaticValue
            type :@KernelLmx
            return: int
            # the value as one of the floating TYPE type: from the exact decimal by the C library's correct rounding, from a floating value by C's conversion, from an integer; 0, or 1 where memory is short
            converted:
                single :int (cast: (int) (type = Literal\\arena_spelled\\system(arena "float")))
                double_of :int (cast: (int) (type = Literal\\arena_spelled\\system(arena "double")))
                if: value\\floating = 1
                    numeral :@char (cast: (@char) Memory\\count_size\\allocate(64U 1U))
                    if: numeral = 0
                        return: 1
                    sign :@char ""
                    if: value\\negative != 0
                        sign := "-"
                    c.sprintf(numeral "%s%llue%d" sign value\\magnitude value\\exponent)
                    if: single != 0
                        value\\floated := (cast: (ldouble) Memory\\text_end_to_float\\parse(numeral c.NULL))
                    else:
                        if: double_of != 0
                            value\\floated := (cast: (ldouble) Memory\\text_end_to_double\\parse(numeral c.NULL))
                        else:
                            value\\floated := Memory\\text_end_to_ldouble\\parse(numeral c.NULL)
                        ---
                    Memory\\address\\free(numeral)
                else:
                    if: value\\floating = 0
                        value\\floated := (cast: (ldouble) value\\magnitude)
                        if: value\\negative != 0
                            value\\floated := (cast: (ldouble) 0) - value\\floated
                        ---
                    if: single != 0
                        value\\floated := (cast: (ldouble) (cast: (float) value\\floated))
                    if: double_of != 0
                        value\\floated := (cast: (ldouble) (cast: (double) value\\floated))
                    ---
                value\\floating := 2
                value\\slot := 0
                value\\type := type
                value\\negative := 0
                value\\magnitude := 0ULL
                value\\exponent := 0
                return: 0
            # a floating value made an integer by truncation toward zero (C99 6.3.1.4)
            truncated:
                if: value\\floating = 1
                    ConversionTable\\arena_value_type_to_int\\converted(arena value Literal\\arena_spelled\\system(arena "ldouble"))
                whole_part :longlong (cast: (longlong) value\\floated)
                value\\floating := 0
                value\\type := 0
                value\\exponent := 0
                value\\negative := (cast: (int) (whole_part < 0))
                if: whole_part < 0
                    value\\magnitude := (cast: (ulonglong) (0 - whole_part))
                else:
                    value\\magnitude := (cast: (ulonglong) whole_part)
                return: 0
        ---
        arena_type_value_to_int:
            arena :@KernelArena
            type :@KernelLmx
            value :@StaticValue
            return: int
            # 1 where the actor's table has no route for a value that is no whole number into the integer TYPE type (a whole number is made one before this is asked)
            routeless:
                if: value\\floating = 3
                    return: 1
                class :@KernelLmx Types\\item_to_ref_lmx\\numeric(type)
                integer_place :int (cast: (int) (class != 0 && (class = Types\\arena_to_ref_lmx\\signed_class(arena) || class = Types\\arena_to_ref_lmx\\unsigned_class(arena))))
                from :@KernelLmx value\\type
                if: integer_place != 0 && value\\floating = 1
                    from := 0
                else:
                    if: from = 0 || ConversionTable\\admits\\allowed(arena from type) != 0
                        return: 0
                return: 1
            pointer:
                if: type = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                return: (cast: (int) (fields\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\bigint_cell(arena type) = 0))
        ---
        arena_type_value_to_ref_byte:
            arena :@KernelArena
            type :@KernelLmx
            value :@StaticValue
            refused :@int
            return: @byte
            # the record, in arena, of value converted into the scalar TYPE type of C; 0 where no conversion gives one, and *refused 1 where it is the table that has no route
            converted:
                refused@ := 0
                if: type = 0 || value\\floating = 3
                    return: 0
                of_pointer :int ConversionTable\\arena_type_value_to_int\\pointer(arena value\\type value)
                floating_place :int (cast: (int) (ConversionTable\\arena_type_value_to_int\\pointer(arena type value) = 0 && Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\floating_class(arena)))
                if: Static\\arena_type_to_int\\scalar(arena type) = 0 || (of_pointer != 0 && floating_place != 0)
                    return: 0
                if: floating_place != 0
                    if: ConversionTable\\arena_value_type_to_int\\converted(arena value type) != 0
                        return: 0
                    if: type = Literal\\arena_spelled\\system(arena "float")
                        single :float (cast: (float) value\\floated)
                        return: Records\\arena_description_source\\write(arena type (cast: (@byte) @single))
                    if: type = Literal\\arena_spelled\\system(arena "double")
                        twice :double (cast: (double) value\\floated)
                        return: Records\\arena_description_source\\write(arena type (cast: (@byte) @twice))
                    wide :ldouble value\\floated
                    return: Records\\arena_description_source\\write(arena type (cast: (@byte) @wide))
                if: value\\floating != 0 && ConversionTable\\value_to_int\\whole(value) = 0
                    if: ConversionTable\\arena_type_value_to_int\\routeless(arena type value) != 0
                        refused@ := 1
                        return: 0
                    if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena)
                        ConversionTable\\value_to_int\\logical(value)
                    else:
                        ConversionTable\\arena_value_type_to_int\\truncated(arena value type)
                    ---
                # any value made a `bool` is 1 where it is not 0 (C99 6.3.1.2), never the low byte of it
                if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena) && value\\magnitude != 0ULL
                    value\\magnitude := 1ULL
                    value\\negative := 0
                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)
        ---
'''

edit('conversion_table.lm2', [
    ('''        arena_number_to_int:
            arena :@KernelArena
''', GROUPS + '''        arena_number_to_int:
            arena :@KernelArena
'''),
])


def between(name, start, end, new):
    """replace the lines from the line that is start up to (not with) the line that is end"""
    p = kernel / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    assert s.count(start) == 1, (name, start[:80])
    a = s.index(start)
    z = s.index('\n' + end, a + len(start)) + 1
    s = s[:a] + new + s[z:]
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


# the interpreter keeps its names; the work is the shared one
between('interpreter.lm2', '''        state_value_type_to_int:
            state :@InterpreterState
''', '''        ---
''', '''        state_value_type_to_int:
            state :@InterpreterState
            value :@StaticValue
            type :@KernelLmx
            return: int
            # the value as one of the floating TYPE type (ConversionTable, the one place of the primitive conversions)
            converted:
                return: ConversionTable\\arena_value_type_to_int\\converted(state\\arena value type)
            placed:
                return: (cast: (int) (ConversionTable\\arena_value_type_to_int\\converted(state\\arena value type) = 0))
            whole:
                return: ConversionTable\\value_to_int\\whole(value)
            truncated:
                return: ConversionTable\\arena_value_type_to_int\\truncated(state\\arena value)
''')

edit('interpreter.lm2', [
    ('''            truth:
                if: value\\floating = 2
                    return: (cast: (int) (value\\floated != (cast: (ldouble) 0)))
                return: (cast: (int) (value\\magnitude != 0ULL))
''', '''            truth:
                return: ConversionTable\\value_to_int\\truth(value)
'''),
    ('''            logical:
                said :int Interpreter\\state_value_to_int\\truth(state value)
                value\\floating := 0
                value\\exponent := 0
                value\\negative := 0
                value\\magnitude := (cast: (ulonglong) said)
                value\\type := 0
                return: Interpreter\\flows\\next
''', '''            logical:
                ConversionTable\\value_to_int\\logical(value)
                return: Interpreter\\flows\\next
'''),
    # the scalar record: the shared writer; the words of a route that is not there stay here
    ('''                if: value\\floating = 3
                    return: 0
                if: Static\\arena_type_to_int\\scalar(arena type) = 0 || (Interpreter\\state_type_to_int\\pointered(state value\\type) != 0 && Interpreter\\state_type_to_int\\floating(state type) != 0)
                    return: 0
                if: Interpreter\\state_type_to_int\\floating(state type) != 0
                    if: Interpreter\\state_value_type_to_int\\placed(state value type) = 0
                        return: 0
                    if: type = Literal\\arena_spelled\\system(arena "float")
                        single :float (cast: (float) value\\floated)
                        return: Records\\arena_description_source\\write(arena type (cast: (@byte) @single))
                    if: type = Literal\\arena_spelled\\system(arena "double")
                        twice :double (cast: (double) value\\floated)
                        return: Records\\arena_description_source\\write(arena type (cast: (@byte) @twice))
                    wide :ldouble value\\floated
                    return: Records\\arena_description_source\\write(arena type (cast: (@byte) @wide))
                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: Interpreter\\state_type_value_to_int_route\\routeless(state type value) != 0
                        return: 0
                    if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena)
                        Interpreter\\state_value_to_int\\logical(state value)
                    else:
                        Interpreter\\state_value_type_to_int\\truncated(state value type)
                    ---
                # any value made a `bool` is 1 where it is not 0 (C99 6.3.1.2), never the low byte of it
                if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena) && value\\magnitude != 0ULL
                    value\\magnitude := 1ULL
                    value\\negative := 0
                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)
''', '''                refused :int 0
                made :@byte ConversionTable\\arena_type_value_to_ref_byte\\converted(arena type value @refused)
                if: refused != 0
                    Interpreter\\state_type_value_to_int_route\\routeless(state type value)
                return: made
'''),
    # the question of a route: the table's, the words here
    ('''                class :@KernelLmx Types\\item_to_ref_lmx\\numeric(type)
                if: value\\floating = 3
                    return: 1
                integer_place :int (cast: (int) (class != 0 && (class = Types\\arena_to_ref_lmx\\signed_class(arena) || class = Types\\arena_to_ref_lmx\\unsigned_class(arena))))
                from :@KernelLmx value\\type
                if: integer_place != 0 && value\\floating = 1
                    from := 0
                else:
                    if: from = 0 || ConversionTable\\admits\\allowed(arena from type) != 0
                        return: 0
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking != 0
                    state\\library_rule := Walk\\state_types_to_ref_char\\routeless(walking from type)
                return: 1
''', '''                if: ConversionTable\\arena_type_value_to_int\\routeless(arena type value) = 0
                    return: 0
                if: value\\floating = 3
                    return: 1
                from :@KernelLmx value\\type
                if: value\\floating = 1
                    from := 0
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking != 0
                    state\\library_rule := Walk\\state_types_to_ref_char\\routeless(walking from type)
                return: 1
'''),
])

# compiled code asks the same place: what a letter passes is converted where the TYPEs differ
edit('calls.lm2', [
    ('''                    if: Calls\\arena_wanted_given_to_int_taken\\as_it_stands(arena wanted Records\\value\\type_of(record)) = 0
                        refused := "the conversion table has no route from the TYPE of the actual to the TYPE of the input at a call by a record"
                        break
''', '''                    if: Calls\\arena_wanted_given_to_int_taken\\as_it_stands(arena wanted Records\\value\\type_of(record)) = 0
                        value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                        if: value = 0
                            Memory\\address\\free(names)
                            Memory\\address\\free(given)
                            return: 2
                        no_route :int 0
                        made :@byte 0
                        if: ConversionTable\\arena_type_value_to_int\\pointer(arena Records\\value\\type_of(record) value) = 0 && Calls\\arena_type_answered_value_to_int\\read(arena Records\\value\\type_of(record) record value) = 0
                            made := ConversionTable\\arena_type_value_to_ref_byte\\converted(arena wanted value @no_route)
                        Memory\\address\\free(value)
                        if: made = 0
                            refused := "the conversion table has no route from the TYPE of the actual to the TYPE of the input at a call by a record"
                            break
                        record := made
'''),
])
print('applied convert')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'convert-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    name = r.split('\t')[1]
    (tree / 'lmx-dev/kernel-3/tests').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/tests' / name).write_bytes((HERE / 'kernel-3/tests' / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    rowed = {r.split('\t')[0]: r for r in rows}
    lines = [rowed.get(line.split('\t')[0], line) for line in lines]
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('convert rows written')
