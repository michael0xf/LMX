# apply.py KERNELFOLDER, over 222 (80b4601155). NOT PROVEN yet. arrays.lm2, admission.lm2, interpreter.lm2, printer.lm2, reader.lm2, walk.lm2.
# A written empty value (`""`, `[]`) is present, an Array never filled is none (LMX_semantics :2631; opus, 26 December). Both have length 0; the record
# tells them apart by its storage: the written one has the smallest reserve of its own (one zeroed element, for char the closing zero of the text), the
# one never filled has 0. No flag and no second TYPE. The writer prints `""` / `[]` where storage stands and nothing where it does not.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('arrays.lm2', '''        arena_destination_source:
            arena :@KernelArena
''', '''        # an Array written empty (`""`, `[]`, an empty one assigned) is a value, one never filled is none. Both have length 0; the written one has storage
        # of its own, so whoever asks whether an Array is empty asks its length, never its storage
        arena_array_to_int:
            arena :@KernelArena
            item :@KernelLmx
            return: int
            written_empty:
                if: item = 0
                    return: 1
                if: item\\storage != 0
                    return: 0
                held :@byte (cast: (@byte) item)
                kind :@KernelLmx Records\\value\\type_of(held)
                target :@KernelLmx arena_description\\stored(arena kind)
                if: target = 0
                    return: 1
                width :size_t Types\\item\\bytes(target)
                backing :@byte Arena\\arena_count_alignment_owner_behind\\allocate(arena width Types\\item\\alignment(target) item 0U)
                if: backing = 0
                    return: 1
                Memory\\destination_value_count\\fill(backing 0 width)
                item\\storage := backing
                return: 0
        ---
        arena_destination_source:
            arena :@KernelArena
''')
# a copy gives an Array of length 0 its storage where the source has one
lay('arrays.lm2', '''                item\\length := count
                if: count != 0U && source != 0
''', '''                item\\length := count
                if: count = 0U && source != 0 && Arrays\\arena_array_to_int\\written_empty(arena item) != 0
                    return: 0
                if: count != 0U && source != 0
''')
# the empty value assigned is written: the place that takes it has it too
lay('arrays.lm2', '''                    Memory\\destination_source_count\\move(destination\\storage, source\\storage, length(destination) * item_size)
                return: 0
''', '''                    Memory\\destination_source_count\\move(destination\\storage, source\\storage, length(destination) * item_size)
                if: length(destination) = 0U && source\\storage != 0 && Arrays\\arena_array_to_int\\written_empty(arena destination) != 0
                    return: 1
                return: 0
''')
# the builder: a written `""` and a written `[]`
lay('admission.lm2', '''                if: written = type
                    return: literal
                return: (cast: (@byte) Arrays\\arena_description_parent_count_source\\create(arena type 0 length(string) string\\storage))
''', '''                made :@KernelLmx string
                if: written != type
                    made := Arrays\\arena_description_parent_count_source\\create(arena type 0 length(string) string\\storage)
                if: made != 0 && length(string) = 0U && Arrays\\arena_array_to_int\\written_empty(arena made) != 0
                    return: 0
                return: (cast: (@byte) made)
''')
lay('admission.lm2', '''                if: made = 0 || Admission\\arena_type_square_made\\walked(arena type square made) != count
                    return: 0
                return: (cast: (@byte) made)
''', '''                if: made = 0 || Admission\\arena_type_square_made\\walked(arena type square made) != count
                    return: 0
                if: count = 0U && Arrays\\arena_array_to_int\\written_empty(arena made) != 0
                    return: 0
                return: (cast: (@byte) made)
''')
# the interpreter: an Array filled from a written source, and a written list
lay('interpreter.lm2', '''                made :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena type 0 total 0)
                if: made = 0
                    return: 0
''', '''                made :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena type 0 total 0)
                if: made = 0
                    return: 0
                if: total = 0U && source != 0 && Arrays\\arena_array_to_int\\written_empty(arena made) != 0
                    return: 0
''')
lay('interpreter.lm2', '''                made :@byte Interpreter\\state_type_source_count_to_ref_byte\\filled(state type 0 count)
                if: made = 0
                    return: Interpreter\\flows\\memory
                items :@KernelLmx (cast: (@KernelLmx) made)
''', '''                made :@byte Interpreter\\state_type_source_count_to_ref_byte\\filled(state type 0 count)
                if: made = 0
                    return: Interpreter\\flows\\memory
                items :@KernelLmx (cast: (@KernelLmx) made)
                if: count = 0U && Arrays\\arena_array_to_int\\written_empty(state\\arena items) != 0
                    return: Interpreter\\flows\\memory
''')
# the writer: an Array of length 0 is written where it has storage
lay('printer.lm2', '''                    array :@KernelLmx (cast: (@KernelLmx) value)
                    return: Admission\\arena_type_count_storage\\defaulted(arena type length(array) array\\storage) = 0
''', '''                    array :@KernelLmx (cast: (@KernelLmx) value)
                    if: length(array) = 0U
                        return: (cast: (int) (array\\storage != 0))
                    return: Admission\\arena_type_count_storage\\defaulted(arena type length(array) array\\storage) = 0
''')
# the head `[]@[]char` (LMX_grammar :913, `[n]@[m]T`; books s2113/01a): a `[` behind `@` behind a square ended the chain at once, so the head was
# «missing separator». It is one head where a base follows; with no base the run is none, as before
lay('reader.lm2', '''                previous :int 0
                while: i < stop
                    if: text[i] = '['
                        square_shut :size_t Reader\\state_at_stop_to_size_t\\closer(state i stop)
''', '''                previous :int 0
                between :int 0
                while: i < stop
                    if: text[i] = '['
                        square_shut :size_t Reader\\state_at_stop_to_size_t\\closer(state i stop)
''')
lay('reader.lm2', '''                        if: previous != 0 && i + n < stop && text[i + n] = '['
                            squares@ := 0U
                            marks@ := 0U
                            groups@ := 0U
                            return: at
                        marks@ := marks@ + 1U
''', '''                        if: previous != 0 && i + n < stop && text[i + n] = '['
                            between := 1
                        marks@ := marks@ + 1U
''')
lay('reader.lm2', '''                    if: named < stop && (text[named] = '(' || text[named] = '@')
                        named := Reader\\state_at_stop_to_size_t\\computed_end(state i stop)
                    i := named
                return: i
''', '''                    if: named < stop && (text[named] = '(' || text[named] = '@')
                        named := Reader\\state_at_stop_to_size_t\\computed_end(state i stop)
                    i := named
                if: between != 0 && base@ = 0U
                    squares@ := 0U
                    marks@ := 0U
                    groups@ := 0U
                    return: at
                return: i
''')
# compiled code gives a local its pointer: a local declared written empty has storage from its declaration on, so what takes it sees it present
lay('arrays.lm2', '''        arena_destination_source:
            arena :@KernelArena
''', '''        present_ref_lmx:
            item :@KernelLmx
            return: @KernelLmx
            written:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: Arrays\\arena_array_to_int\\written_empty(arena item) != 0
                    return: 0
                return: item
        ---
        arena_destination_source:
            arena :@KernelArena
''')
lay('walk.lm2', '''                checked_array :int Walk\\state_indent_size_name_to_int\\no_memory(state indent text 0U name)
                if: checked_array != 0
                    LowerOut\\text_to_int\\release(element_text)
                    return: checked_array
''', '''                checked_array :int Walk\\state_indent_size_name_to_int\\no_memory(state indent text 0U name)
                if: checked_array != 0
                    LowerOut\\text_to_int\\release(element_text)
                    return: checked_array
                if: count = 0U && (square != 0 || chars_text != 0 || (by_record != 0 && Printer\\arena_value_to_int\\written(arena record_value) != 0))
                    present_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "present_ref_lmx")
                    if: present_call = 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: Walk\\state_form_to_int\\note(state "array_library_fill" "This Array routine (axes, fill, known extent or opening) is not written yet for this declaration.")
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text " := ") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    state\\callee := present_call
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    state\\callee := 0
                    checked_present :int Walk\\state_indent_size_name_to_int\\no_memory(state indent text 0U name)
                    if: checked_present != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: checked_present
''')
print('empty-value laid')
