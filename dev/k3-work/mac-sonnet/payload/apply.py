#!/usr/bin/env python3
# the values of a failure at a catch (mac-sonnet, 28 December 2026): `python3 -I apply.py KERNELFOLDER`.
import sys, pathlib
K = pathlib.Path(sys.argv[1])

def lay(name, old, new):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == 1, (name, old[:100], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# `return: T` among the handlers of a `catch:` describes what a handler answers when it is called by its path (books s0896): no handler and no place
lay('walk.lm2', r'''                    if: field = Printer\field\frame && name != 0 && Walk\state_places_view_gate\gate(state name 0U) != 0
                        i := i + 1U
                        continue
                    if: field != Printer\field\frame || name = 0 || Builder\arena_word_to_int\statement(arena name) != 0 || Types\arena_spelling\system(arena name) != 0
''', r'''                    if: field = Printer\field\frame && name != 0 && Walk\state_places_view_gate\gate(state name 0U) != 0
                        i := i + 1U
                        continue
                    if: field = Printer\field\frame && name != 0 && Printer\arena_name_word\equals(arena name "return") != 0 && length((cast: (@KernelLmx) (bodies + i)@)) = 1U
                        given :@@ (cast: (@@) ((cast: (@KernelLmx) (bodies + i)@))\storage)
                        word :@KernelLmx Names\arena_slot\lookup(arena given)
                        if: Printer\arena_place\field(arena given) = Printer\field\atom && word != 0 && Types\arena_spelling\system(arena word) != 0
                            i := i + 1U
                            continue
                    if: field != Printer\field\frame || name = 0 || Builder\arena_word_to_int\statement(arena name) != 0 || Types\arena_spelling\system(arena name) != 0
''')

# A TEXT WRITTEN AT THE THROW INTO A PLACE `:@char`: an Array of characters given to a pointer, as at a call. The value travels as the Array it is and the
# handler's pointer takes a copy of its characters with a zero behind them; a value that is no written text stays refused, as at a call
lay('layout.lm2', r'''            names :@@, types :@@, numbers :@size_t
            count :size_t, room :size_t
        # the places filled at the head of a method''', r'''            names :@@, types :@@, numbers :@size_t
            count :size_t, room :size_t
            # 1 where every `throw:` met for the value writes it as a text
            texts :@int
        # the places filled at the head of a method''')
lay('layout.lm2', r'''            fault_holder :@KernelLmx, fault_answer :int
''', r'''            fault_holder :@KernelLmx, fault_answer :int
            # whether the value whose TYPE was asked last of a `throw:` is a written text
            carried_text :int
''')
lay('walk.lm2', r'''                Memory\address\free(values\numbers)
                values\count := 0U
''', r'''                Memory\address\free(values\numbers)
                Memory\address\free(values\texts)
                values\count := 0U
''')
lay('walk.lm2', r'''                if: names = 0 || types = 0 || numbers = 0
                    Memory\address\free(names)
                    Memory\address\free(types)
                    Memory\address\free(numbers)
                    return: 2
''', r'''                texts :@int (cast: (@int) Memory\count_size\allocate(wider sizeof(int)))
                if: names = 0 || types = 0 || numbers = 0 || texts = 0
                    Memory\address\free(names)
                    Memory\address\free(types)
                    Memory\address\free(numbers)
                    Memory\address\free(texts)
                    return: 2
''')
lay('walk.lm2', r'''                    numbers[at] := values\numbers[at]
                    at := at + 1U
                Memory\address\free(values\names)
''', r'''                    numbers[at] := values\numbers[at]
                    texts[at] := values\texts[at]
                    at := at + 1U
                Memory\address\free(values\texts)
                values\texts := texts
                Memory\address\free(values\names)
''')
lay('walk.lm2', r'''                    values\numbers[values\count] := source\numbers[at]
''', r'''                    values\numbers[values\count] := source\numbers[at]
                    values\texts[values\count] := source\texts[at]
''')
lay('walk.lm2', r'''                                        if: values\types[known - 1U] != (cast: (@) type)
                                            state\wanted := name
                                            outcome := Walk\state_form_to_int\note(state "throws payload (one failure with values of different TYPEs in one group)" 0)
''', r'''                                        if: values\types[known - 1U] != (cast: (@) type)
                                            state\wanted := name
                                            outcome := Walk\state_form_to_int\note(state "throws payload (one failure with values of different TYPEs in one group)" 0)
                                        if: state\carried_text = 0
                                            values\texts[known - 1U] := 0
''')
lay('walk.lm2', r'''                                            values\numbers[values\count] := number
''', r'''                                            values\numbers[values\count] := number
                                            values\texts[values\count] := state\carried_text
''')
lay('walk.lm2', r'''                                    return: Walk\state_slot_method_to_ref_lmx\asked(state (cast: (@@) given\storage) + number @none)
''', r'''                                    said :@@ (cast: (@@) given\storage) + number
                                    while: Printer\arena_place\field(arena said) = Printer\field\group && length((cast: (@KernelLmx) said@)) = 1U
                                        said := (cast: (@@) ((cast: (@KernelLmx) said@))\storage)
                                    as_text :int (cast: (int) (Printer\arena_place\field(arena said) = Printer\field\literal))
                                    typed :@KernelLmx Walk\state_slot_method_to_ref_lmx\asked(state (cast: (@@) given\storage) + number @none)
                                    state\carried_text := as_text
                                    return: typed
''')
lay('walk.lm2', r'''                    if: place_type = 0 || (place_type != given && (Types\item_to_ref_lmx\numeric(place_type) = 0 || Types\item_to_ref_lmx\numeric(given) = 0))
                        state\wanted := name
                        outcome := Walk\state_form_to_int\note(state "throws payload (a value of another TYPE than its place)" 0)
                        break
''', r'''                    pointed :int 0
                    if: taker != 0 && place_type != 0 && place_type != given && values\texts[from - 1U] != 0
                        place_fields :@KernelTypeFields (cast: (@KernelTypeFields) place_type\storage)
                        given_fields :@KernelTypeFields (cast: (@KernelTypeFields) given\storage)
                        if: given_fields\family = Types\arena_to_ref_lmx\characters(state\arena) && place_fields\family = Types\arena_to_ref_lmx\pointer(state\arena)
                            if: Walk\arena_type_to_ref_lmx\target(state\arena place_type) = Types\arena_spelling\system(state\arena Names\arena_bytes_count\intern(state\arena "char" 4U))
                                pointed := 1
                    if: pointed = 0 && (place_type = 0 || (place_type != given && (Types\item_to_ref_lmx\numeric(place_type) = 0 || Types\item_to_ref_lmx\numeric(given) = 0)))
                        state\wanted := name
                        outcome := Walk\state_form_to_int\note(state "throws payload (a value of another TYPE than its place)" 0)
                        break
''')
lay('walk.lm2', r'''                    if: outcome = 0 && (LowerOut\text_word_to_int\add(text " := ") != 0 || Walk\state_word_first_second_text_to_int\numbered(state "lm_q" serial from text) != 0 || LowerOut\text_char_to_int\put(text '\n')''', r'''                    if: outcome = 0 && pointed != 0
                        copying :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "array_to_ref_char" "terminated")
                        kept_callee :@KernelLmx state\callee
                        state\callee := copying
                        if: copying = 0 || LowerOut\text_word_to_int\add(text " := ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0 || Walk\state_word_first_second_text_to_int\numbered(state "lm_q" serial from text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                            outcome := 2
                        state\callee := kept_callee
                    if: outcome = 0 && pointed = 0 && (LowerOut\text_word_to_int\add(text " := ") != 0 || Walk\state_word_first_second_text_to_int\numbered(state "lm_q" serial from text) != 0 || LowerOut\text_char_to_int\put(text '\n')''')
# the copy, in the Arrays of the kernel
lay('arrays.lm2', r'''        offset_levels_axes_count_to_ref_lmx:
''', r'''        array_to_ref_char:
            item :@KernelLmx
            return: @char
            # the characters of an Array of char with a zero behind them, in the Arena of the current Thread; 0 where memory is short
            terminated:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: arena = 0 || item = 0
                    return: 0
                length :size_t item\length
                made :@char (cast: (@char) Arena\arena_count_alignment_owner_behind\allocate(arena length + 1U 1U item 0U))
                if: made = 0
                    return: 0
                if: length != 0U
                    Memory\destination_source_count\copy((cast: (@byte) made) (cast: (@byte) item\storage) length)
                made[length] := '\0'
                return: made
        ---
        offset_levels_axes_count_to_ref_lmx:
''')
import re
p = K / 'walk.lm2'
s = p.read_text(encoding='utf-8')
a = s.index('size_t_to_ref_char_group:')
m = re.compile(r'                if: at = (\d+)U\n                    return: "[^\n]*"\n(?=                return: 0\n)').search(s, a)
assert m and '"Arrays\\\\array_to_ref_char"' not in s
s = s[:m.end()] + '                if: at = %dU\n                    return: "Arrays\\\\array_to_ref_char"\n' % (int(m.group(1)) + 1) + s[m.end():]
p.write_text(s, encoding='utf-8', newline='\n')
print('payload laid')
