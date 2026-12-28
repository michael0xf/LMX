# apply.py KERNELFOLDER, for 229, over ../store-name and ../bare-local: `o\n += v` and the other compound signs, `++o\n`, `o\n--` as statements, where n is found by name. The old value is read, the operation
# is made in the TYPE that C gives to the two, and the field takes the result by the rules of `:=` (LMX_semantics 14.2)
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('names.lm2',('''            # `inside` holds the Structure the field was found in, `kept_free` the one that was asked last whether it stands under `immutable`
            stored:
''','''            # A COMPOUND ASSIGNMENT to a field found by name: `spelled` is the sign, then `#` where the right side is a literal and a space where it is not, then the TYPE of the right side. The
            # operation is made in the TYPE of the usual conversions, a shift in that of the promoted left side; a literal beside a floating field takes the field's TYPE
            compounded:
                sign :int (cast: (int) spelled[0])
                named :@char spelled + 2
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                into :@KernelLmx 0
                if: slot_of@ != 0
                    into := Records\\value\\type_of((cast: (@byte) slot_of@))
                from :@KernelLmx Types\\arena_spelled_description\\get(arena named)
                made :@KernelLmx 0
                floats :int 0
                if: into != 0 && from != 0 && ConversionTable\\arithmetic_class\\of(arena into) >= 0 && ConversionTable\\arithmetic_class\\of(arena from) >= 0
                    if: ConversionTable\\arithmetic_class\\of(arena into) = 2 && spelled[1] = '#'
                        made := into
                    else:
                        if: sign = '<' || sign = '>'
                            made := Static\\arena_type_to_ref_lmx\\promoted(arena into)
                        else:
                            made := Static\\arena_left_right_to_ref_lmx\\arithmetic(arena into from)
                    if: made != 0
                        floats := (cast: (int) (ConversionTable\\arithmetic_class\\of(arena made) = 2 || ConversionTable\\arithmetic_class\\of(arena from) = 2))
                    if: floats != 0 && sign != '+' && sign != '-' && sign != '*' && sign != '/'
                        made := 0
                if: made = 0
                    c.fputs("no arithmetic operation of this sign on the field found by name: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    Platform\\text\\abort("\\n")
                # the widest of each class carries the operands: every value of `made` is one of it
                carrier :@KernelLmx Literal\\arena_spelled\\system(arena "ulonglong")
                result :ldouble (cast: (ldouble) 0)
                if: floats != 0
                    carrier := Literal\\arena_spelled\\system(arena "ldouble")
                    ldouble: held := (cast: (ldouble) 0), x := (cast: (ldouble) 0), y := (cast: (ldouble) 0)
                    Names\\arena_from_value_into_place\\converted(arena into slot_of@ made (cast: (@) @held))
                    Names\\arena_from_value_into_place\\converted(arena made (cast: (@) @held) carrier (cast: (@) @x))
                    Names\\arena_from_value_into_place\\converted(arena from value made (cast: (@) @held))
                    Names\\arena_from_value_into_place\\converted(arena made (cast: (@) @held) carrier (cast: (@) @y))
                    answer :ldouble x + y
                    if: Types\\item\\bytes(made) <= sizeof(double)
                        double: p := (cast: (double) x), q := (cast: (double) y)
                        r :double p + q
                        if: sign = '-'
                            r := p - q
                        if: sign = '*'
                            r := p * q
                        if: sign = '/'
                            r := p / q
                        answer := (cast: (ldouble) r)
                    else:
                        if: sign = '-'
                            answer := x - y
                        if: sign = '*'
                            answer := x * y
                        if: sign = '/'
                            answer := x / y
                    Names\\arena_from_value_into_place\\converted(arena carrier (cast: (@) @answer) made (cast: (@) @result))
                else:
                    ulonglong: kept := 0ULL, left := 0ULL, right := 0ULL, whole := 0ULL
                    signed_one :int (cast: (int) (ConversionTable\\arithmetic_sign\\of(arena made) = 1))
                    Names\\arena_from_value_into_place\\converted(arena into slot_of@ made (cast: (@) @kept))
                    Names\\arena_from_value_into_place\\converted(arena made (cast: (@) @kept) carrier (cast: (@) @left))
                    if: sign = '<' || sign = '>'
                        Names\\arena_from_value_into_place\\converted(arena from value carrier (cast: (@) @right))
                        if: right >= (cast: (ulonglong) (8U * Types\\item\\bytes(made)))
                            Platform\\text\\abort("a shift by no number of bits that the TYPE has\\n")
                    else:
                        Names\\arena_from_value_into_place\\converted(arena from value made (cast: (@) @kept))
                        Names\\arena_from_value_into_place\\converted(arena made (cast: (@) @kept) carrier (cast: (@) @right))
                    if: sign = '+'
                        whole := left + right
                    if: sign = '-'
                        whole := left - right
                    if: sign = '*'
                        whole := left * right
                    if: sign = '&'
                        whole := left & right
                    if: sign = '|'
                        whole := left | right
                    if: sign = '^'
                        whole := left ^ right
                    if: sign = '<'
                        whole := left << right
                    if: sign = '>'
                        whole := left >> right
                        if: signed_one != 0
                            whole := (cast: (ulonglong) ((cast: (longlong) left) >> right))
                    if: sign = '/' || sign = '%'
                        if: right = 0ULL
                            Platform\\text\\abort("an integer division by zero\\n")
                        if: signed_one = 0
                            whole := left / right
                            if: sign = '%'
                                whole := left % right
                        else:
                            if: (cast: (longlong) right) = (cast: (longlong) -1)
                                whole := 0ULL - left
                                if: sign = '%'
                                    whole := 0ULL
                            else:
                                whole := (cast: (ulonglong) ((cast: (longlong) left) / (cast: (longlong) right)))
                                if: sign = '%'
                                    whole := (cast: (ulonglong) ((cast: (longlong) left) % (cast: (longlong) right)))
                    Names\\arena_from_value_into_place\\converted(arena carrier (cast: (@) @whole) made (cast: (@) @result))
                if: made = into && inside@ != 0 && kept_free@ = inside@
                    Memory\\destination_source_count\\copy((cast: (@byte) slot_of@) (cast: (@byte) (cast: (@) @result)) Types\\item\\bytes(into))
                    return: 0
                word :@KernelLmx Types\\arena_type_to_ref_lmx\\system_name(arena made)
                if: word = 0
                    Platform\\text\\abort("a TYPE of an operation without a name\\n")
                spelling :@char (cast: (@char) Memory\\count_size\\allocate(length(word) + 1U 1U))
                if: spelling = 0
                    Platform\\text\\abort("memory is short\\n")
                Memory\\destination_source_count\\copy((cast: (@byte) spelling) (cast: (@byte) word\\storage) length(word))
                spelling[length(word)] := '\\0'
                none :@ 0
                Names\\slot_bytes_count_spelled_value_kept_to_int\\stored(slot_of bytes count spelling (cast: (@) @result) @none inside kept_free)
                Memory\\address\\free(spelling)
                return: 0
            # `inside` holds the Structure the field was found in, `kept_free` the one that was asked last whether it stands under `immutable`
            stored:
'''),('''                    else:
                        if: spelled[0] != '@'
                            named :@char spelled
                            if: spelled[0] = '0'
''','''                    else:
                        # `#double`: a floating literal, which goes into a field of any floating TYPE. A long double has more digits than the double it is written with
                        if: spelled[0] = '#'
                            single :int (cast: (int) (Types\\item\\bytes(into) <= sizeof(double)))
                            if: ConversionTable\\arithmetic_class\\of(arena into) = 2 && (single != 0 || sizeof(ldouble) = sizeof(double))
                                Names\\arena_from_value_into_place\\converted(arena Literal\\arena_spelled\\system(arena "double") value into slot_of@)
                                return: 0
                        if: spelled[0] != '@' && spelled[0] != '#'
                            named :@char spelled
                            if: spelled[0] = '0'
'''),('''                c.fputs(", from " c.stderr)
                c.fputs(spelled c.stderr)
''','''                c.fputs(", from " c.stderr)
                if: spelled[0] = '#'
                    c.fputs("a written number with a fraction" c.stderr)
                else:
                    c.fputs(spelled c.stderr)
'''))
ed('walk.lm2',('''                        if: Walk\\lmx_text_to_int\\among(word ":=") = 0 || length(body) != 2U
                            return: Walk\\state_form_to_int\\note(state "a store by this sign into a field found by name: `:=` is written alone" 0)
                        return: Walk\\state_slot_indent_text_to_int_named\\stored(state inner indent text)
''','''                        alone :int Walk\\lmx_text_to_int\\among(word "var++ var-- ++var --var")
                        if: length(body) != 2U && (alone = 0 || length(body) != 1U)
                            return: Walk\\state_form_to_int\\note(state "a store of this form into a field found by name" 0)
                        return: Walk\\state_slot_indent_text_to_int_named\\stored(state inner indent text word)
'''),('''        state_slot_indent_text_to_int_named:
            state :@WalkState
            pair :@@
            indent :size_t
            text :@LowerText
            return: int
''','''        state_slot_indent_text_to_int_named:
            state :@WalkState
            pair :@@
            indent :size_t
            text :@LowerText
            # the sign of the statement: `:=`, a compound one, or a step by one, which has no second cell
            word :@KernelLmx
            return: int
'''),('''                search :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "slot_bytes_count_spelled_value_kept_to_int" "stored")
''','''                compound :int (cast: (int) (Walk\\lmx_text_to_int\\among(word ":=") = 0))
                alone :int Walk\\lmx_text_to_int\\among(word "var++ var-- ++var --var")
                signs :@char (cast: (@char) word\\storage)
                sign :char signs[0]
                if: alone != 0 && sign = 'v'
                    sign := signs[length(word) - 1U]
                method_word :@char "stored"
                if: compound != 0
                    method_word := "compounded"
                search :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "slot_bytes_count_spelled_value_kept_to_int" method_word)
'''),('''                typed :int Walk\\state_slot_out_to_int\\type(state value shown)
                given :@KernelLmx shown\\type
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                if: typed != 0
                    return: typed
                zero :int Walk\\state_slot_to_int\\written_zero(state value)
''','''                typed :int 0
                if: alone = 0
                    typed := Walk\\state_slot_out_to_int\\type(state value shown)
                else:
                    shown\\type := Types\\arena_to_ref_lmx\\integer(arena)
                given :@KernelLmx shown\\type
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                if: typed != 0
                    return: typed
                literal :int 0
                # a written fraction is of no TYPE before a place takes it: what it is told as has no name of its own
                untold :int (cast: (int) (given = 0))
                if: given != 0
                    untold := (cast: (int) (Walk\\arena_type_to_int\\link(arena given) != 0 || Types\\arena_type_to_ref_lmx\\system_name(arena given) = 0))
                if: alone = 0 && untold != 0 && Walk\\state_slot_to_int\\spelled(state value) != 0
                    digits :@KernelLmx Names\\arena_slot\\lookup(arena value)
                    written_as :@char (cast: (@char) digits\\storage)
                    each :size_t 0U
                    while: each < length(digits)
                        if: written_as[each] = '.'
                            literal := 1
                        if: written_as[each] = '"' || written_as[each] = '\\'' || written_as[each] = 'x' || written_as[each] = 'X'
                            literal := 0
                            each := length(digits) - 1U
                        each := each + 1U
                    if: literal != 0
                        given := Literal\\arena_spelled\\system(arena "double")
                zero :int 0
                if: compound = 0
                    zero := Walk\\state_slot_to_int\\written_zero(state value)
                if: compound != 0 && given != 0 && Walk\\arena_type_to_int\\pointer(arena given) != 0
                    return: Walk\\state_form_to_int\\note(state "an address on the right of a compound assignment to a field found by name" 0)
'''),('''                written :int Walk\\state_slot_indent_text_to_int\\expression(state value indent text)
                if: written != 0
                    return: written
                if: pointer != 0 && LowerOut\\text_char_to_int\\put(text ')') != 0
''','''                written :int 0
                if: alone = 0
                    written := Walk\\state_slot_indent_text_to_int\\expression(state value indent text)
                else:
                    written := LowerOut\\text_char_to_int\\put(text '1')
                if: written != 0
                    return: written
                if: pointer != 0 && LowerOut\\text_char_to_int\\put(text ')') != 0
'''),('''                else:
                    if: pointer != 0 && LowerOut\\text_char_to_int\\put(text '@') != 0
                        return: 2
                    if: spelling != 0 && LowerOut\\text_lmx_to_int\\add(text spelling) != 0
''','''                else:
                    if: compound != 0
                        if: LowerOut\\text_char_to_int\\put(text sign) != 0
                            return: 2
                        mark :char ' '
                        if: alone != 0
                            mark := '#'
                        else:
                            if: Walk\\state_slot_to_int\\spelled(state value) != 0
                                mark := '#'
                        if: LowerOut\\text_char_to_int\\put(text mark) != 0
                            return: 2
                    if: compound = 0 && literal != 0 && LowerOut\\text_char_to_int\\put(text '#') != 0
                        return: 2
                    if: pointer != 0 && LowerOut\\text_char_to_int\\put(text '@') != 0
                        return: 2
                    if: spelling != 0 && LowerOut\\text_lmx_to_int\\add(text spelling) != 0
'''))
print('compound-by-name lies')
