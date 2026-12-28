# apply.py KERNELFOLDER, for 229, over ../group-store-name: the value of a store by name is itself found by name, `d\a := e\b`, `d\a += e\b`, `(d\a d\b) := (d\b d\a)`. Its TYPE is that of the record found while the
# program runs; the field takes it by the same route of the table
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('names.lm2',('''                from :@KernelLmx Types\\arena_spelled_description\\get(arena named)
                made :@KernelLmx 0
                floats :int 0
''','''                from :@KernelLmx 0
                # `=`: the right side is a record found by name, which knows its TYPE
                if: named[0] = '='
                    from := Records\\value\\type_of((cast: (@byte) value))
                else:
                    from := Types\\arena_spelled_description\\get(arena named)
                made :@KernelLmx 0
                floats :int 0
'''),('''            # `inside` holds the Structure the field was found in, `kept_free` the one that was asked last whether it stands under `immutable`
            stored:
''','''            # a value found by name is held before the first store of a group: slot_of@ is its record, and takes a copy of it
            copied:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                type :@KernelLmx Records\\value\\type_of((cast: (@byte) slot_of@))
                if: type != 0 && Types\\arena_type_to_int\\scalar(arena type) != 0
                    twin :@byte Records\\arena_description_source\\write(arena type slot_of@)
                    if: twin = 0
                        Platform\\text\\abort("memory is short\\n")
                    slot_of@ := (cast: (@) twin)
                return: 0
            # `inside` holds the Structure the field was found in, `kept_free` the one that was asked last whether it stands under `immutable`
            stored:
'''),('''                if: into != 0 && kept_type@ = (cast: (@) into)
                    Memory\\destination_source_count\\copy((cast: (@byte) slot_of@) (cast: (@byte) value) Types\\item\\bytes(into))
                    return: 0
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: into != 0
''','''                if: into != 0 && kept_type@ = (cast: (@) into)
                    Memory\\destination_source_count\\copy((cast: (@byte) slot_of@) (cast: (@byte) value) Types\\item\\bytes(into))
                    return: 0
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                record_type :@KernelLmx 0
                # `=`: the value is a record found by name, which knows its TYPE
                if: spelled[0] = '='
                    record_type := Records\\value\\type_of((cast: (@byte) value))
                if: record_type != 0 && into != 0
                    same :int (cast: (int) (record_type = into && Types\\arena_type_to_int\\scalar(arena into) != 0))
                    if: same = 0 && into = Types\\arena_to_ref_lmx\\pointer(arena)
                        same := (cast: (int) ((cast: (@KernelTypeFields) record_type\\storage)\\family = Types\\arena_to_ref_lmx\\pointer(arena)))
                    if: same != 0
                        Memory\\destination_source_count\\copy((cast: (@byte) slot_of@) (cast: (@byte) value) Types\\item\\bytes(into))
                        return: 0
                    if: ConversionTable\\arithmetic_class\\of(arena record_type) >= 0 && ConversionTable\\arithmetic_class\\of(arena into) >= 0 && ConversionTable\\admits\\allowed(arena record_type into) != 0
                        Names\\arena_from_value_into_place\\converted(arena record_type value into slot_of@)
                        return: 0
                if: into != 0 && spelled[0] != '='
'''),('''                if: spelled[0] = '#'
                    c.fputs("a written number with a fraction" c.stderr)
                else:
                    c.fputs(spelled c.stderr)
''','''                if: spelled[0] = '#'
                    c.fputs("a written number with a fraction" c.stderr)
                if: spelled[0] = '='
                    told :@KernelLmx 0
                    if: record_type != 0
                        told := Types\\arena_type_to_ref_lmx\\system_name(arena record_type)
                    if: told != 0
                        c.fwrite((cast: (@char) told\\storage) 1U length(told) c.stderr)
                    else:
                        c.fputs("a TYPE of the program" c.stderr)
                if: spelled[0] != '#' && spelled[0] != '='
                    c.fputs(spelled c.stderr)
'''))
ed('walk.lm2',('''                typed :int 0
                if: alone = 0
                    typed := Walk\\state_slot_out_to_int\\type(state value shown)
                else:
                    shown\\type := Types\\arena_to_ref_lmx\\integer(arena)
''','''                # the value is found by name too: its record goes, which knows its TYPE
                byname :int 0
                if: alone = 0 && Printer\\arena_place\\field(arena value) = Printer\\field\\frame && value@ != 0
                    byname := Walk\\state_unknown_path_to_int\\named(state (cast: (@KernelLmx) value@))
                typed :int 0
                if: alone = 0 && byname = 0
                    typed := Walk\\state_slot_out_to_int\\type(state value shown)
                else:
                    shown\\type := Types\\arena_to_ref_lmx\\integer(arena)
'''),('''                serial :size_t known
                if: half != 2
''','''                if: byname != 0
                    pointer := 1
                    spelling := 0
                serial :size_t known
                if: half != 2
'''),('''                    written :int 0
                    if: alone = 0
                        written := Walk\\state_slot_indent_text_to_int\\expression(state value indent text)
''','''                    written :int 0
                    if: byname != 0
                        given_by :@KernelLmx (cast: (@KernelLmx) value@)
                        given_name :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) given_by\\storage) + (length(given_by) - 1U))
                        written := Walk\\state_name_word_text_to_int_kept\\begun(state given_name "step" text)
                        if: written = 0
                            state\\stated_steps := length(given_by) - 1U
                            written := Walk\\state_unknown_path_to_int\\written(state given_by text)
                            state\\stated_steps := 0U
                        if: written = 0
                            written := Walk\\state_name_word_text_to_int_kept\\ended(state given_name "step" text)
                        if: written = 0
                            written := LowerOut\\text_char_to_int\\put(text '@')
                        if: written != 0
                            return: written
                    if: alone = 0 && byname = 0
                        written := Walk\\state_slot_indent_text_to_int\\expression(state value indent text)
'''),('''                    else:
                        written := LowerOut\\text_char_to_int\\put(text '1')
                    if: written != 0
                        return: written
''','''                    if: alone != 0
                        written := LowerOut\\text_char_to_int\\put(text '1')
                    if: written != 0
                        return: written
'''),('''                    if: half = 1
                        state\\put_serial := serial
                        return: 7
''','''                    if: half = 1
                        state\\put_serial := serial
                        if: byname != 0
                            copying :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "slot_bytes_count_spelled_value_kept_to_int" "copied")
                            if: copying = 0 || LowerOut\\text_count_to_int\\spaces(text indent) != 0
                                return: 2
                            state\\callee := copying
                            if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "(@lm_put") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text ", \\"\\", 0U, \\"\\", lm_put") != 0
                                return: 2
                            state\\callee := kept_callee
                            if: LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text ", @lm_put") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "_as, @lm_put") != 0
                                return: 2
                            if: LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "_in, @lm_put") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "_in)\\n") != 0
                                return: 2
                        return: 7
'''),('''                    if: pointer != 0 && LowerOut\\text_char_to_int\\put(text '@') != 0
                        return: 2
                    if: spelling != 0 && LowerOut\\text_lmx_to_int\\add(text spelling) != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(text "\\", (cast: (@) @lm_put") != 0 ||''','''                    if: byname != 0 && LowerOut\\text_char_to_int\\put(text '=') != 0
                        return: 2
                    if: pointer != 0 && byname = 0 && LowerOut\\text_char_to_int\\put(text '@') != 0
                        return: 2
                    if: spelling != 0 && LowerOut\\text_lmx_to_int\\add(text spelling) != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(text "\\", (cast: (@) ") != 0 || (byname = 0 && LowerOut\\text_char_to_int\\put(text '@') != 0)
                    return: 2
                if: LowerOut\\text_word_to_int\\add(text "lm_put") != 0 ||'''))
print('value-by-name lies')
