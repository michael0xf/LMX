# assigned.py KERNELFOLDER: an empty Array ASSIGNED is a value too (LMX_semantics :2631). After ./apply.py and after the Array shares of texts
# (../../texts/array-places, array-pointers), which give a field that is an Array the same road as a local. arrays.lm2, walk.lm2, interpreter.lm2.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


# the copy of the elements: a source that is written and empty leaves its mark on the destination
lay('arrays.lm2', '''                if: count != 0U && destination\\storage != source\\storage
                    Memory\\destination_source_count\\copy((cast: (@byte) destination\\storage) (cast: (@byte) source\\storage) count * Types\\item\\bytes(element))
                return: 0
''', '''                if: count != 0U && destination\\storage != source\\storage
                    Memory\\destination_source_count\\copy((cast: (@byte) destination\\storage) (cast: (@byte) source\\storage) count * Types\\item\\bytes(element))
                if: count = 0U && source\\storage != 0 && Arrays\\arena_array_to_int\\written_empty(arena destination) != 0
                    return: 1
                return: 0
''')

# compiled code: a local declared written empty has storage from its declaration on, so what takes it sees it written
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
# the interpreter's assignment of an Array, the same mark
lay('interpreter.lm2', '''                if: count != length(into) && Arrays\\arena_item_count\\resize(arena into count) != 0
                    return: Interpreter\\flows\\memory
''', '''                if: count != length(into) && Arrays\\arena_item_count\\resize(arena into count) != 0
                    return: Interpreter\\flows\\memory
                if: count = 0U && from\\storage != 0 && Arrays\\arena_array_to_int\\written_empty(arena into) != 0
                    return: Interpreter\\flows\\memory
''')
print('empty-value assigned laid')
