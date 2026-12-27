#!/usr/bin/env python3
# The printf family called with any shape from interpreted text (fable_pc, dev/k3-actors/fable/C-VARIADIC-ADAPTER-20261227.md; opus and fable_pc, 27 December:
# a door written `c.f(… fmt va)` with `va :[]lmx` last declares that fmt is a printf format; the whole text goes to the function by one call with "%s"; a zero
# byte by %c, a wrong count of arguments, %n and %1$ are refused by words). usage: python3 -I apply_printf.py TREE (over the tree of 227)
import sys, pathlib

root = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel"


def patch(name, pairs, tail=None):
    p = root / name
    b = p.read_bytes()
    nl = "\r\n" if b"\r\n" in b else "\n"
    s = b.decode("utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old)
        s = s.replace(old, new)
    p.write_bytes(s.replace("\n", nl).encode("utf-8"))


# THE KEY of an actual that is an Array of `lmx`: `...`
patch("walk.lm2", [('''                arena :@KernelArena state\\arena
                if: Walk\\arena_type_to_int\\array(arena type) != 0 || Walk\\arena_type_to_int\\pointer(arena type) != 0
                    # a pointer to a TYPE of C goes by that TYPE''', '''                arena :@KernelArena state\\arena
                # an Array of `lmx` given to C is the one argument of its `...` (L2 specification 20.1): its class is `...`
                if: Walk\\arena_type_to_int\\array(arena type) != 0
                    lmx_parts :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                    if: (cast: (@KernelLmx) (lmx_parts\\target)@) = Literal\\arena_spelled\\system(arena "lmx")
                        return: (cast: (int) (LowerOut\\text_word_to_int\\add(text "...") != 0)) * 2
                if: Walk\\arena_type_to_int\\array(arena type) != 0 || Walk\\arena_type_to_int\\pointer(arena type) != 0
                    # a pointer to a TYPE of C goes by that TYPE''')])

# an Array of `lmx` is the one argument of C's `...` (20.1), so it may stand bare in the actuals of C
patch("walk.lm2", [('''                        if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) != 0 && Walk\\arena_type_to_int\\pointer(arena state\\found) = 0
                            return: Walk\\state_rule_to_int\\refuse(state "an Array is no pointer to its element: the address of the element is written, @x[0]")''', '''                        if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) != 0 && Walk\\arena_type_to_int\\pointer(arena state\\found) = 0
                            # an Array of `lmx` is the one argument of C's `...` (L2 specification 20.1)
                            found_parts :@KernelTypeFields (cast: (@KernelTypeFields) state\\found\\storage)
                            if: (cast: (@KernelLmx) (found_parts\\target)@) != Literal\\arena_spelled\\system(arena "lmx")
                                return: Walk\\state_rule_to_int\\refuse(state "an Array is no pointer to its element: the address of the element is written, @x[0]")''')])

# THE THUNK of a declaration: the format before `...` is written as "%s" and the whole text stands at `...`
patch("native_thunks.lm2", [('''                    # «c.NAME(» opens a call of C that is an actual, «)» closes it''', '''                    # a declaration of the printf family `c.f(… fmt va)`: the key ends `@ ...`. The function is given "%s" and the whole written text
                    if: at <= size && at + 3U = size && Memory\\left_right_count\\compare(line + at "..." 3U) = 0
                        if: index != 0U && LowerOut\\text_word_to_int\\add(call ", ") != 0
                            return: 1
                        index := index + 1U
                        if: LowerOut\\text_word_to_int\\add(call "\\"%s\\"") != 0
                            return: 1
                        continue
                    if: word_size = 3U && Memory\\left_right_count\\compare(word "..." 3U) = 0 && at > size
                        if: index != 0U && LowerOut\\text_word_to_int\\add(call ", ") != 0
                            return: 1
                        index := index + 1U
                        if: LowerOut\\text_word_to_int\\add(call "(cast: (@@char) actuals[") != 0 || LowerOut\\text_number_to_int\\write(call place) != 0 || LowerOut\\text_word_to_int\\add(call "U])[0U]") != 0
                            return: 1
                        place := place + 1U
                        continue
                    # «c.NAME(» opens a call of C that is an actual, «)» closes it''')])

FORMATS = r'''        ---
        # THE PRINTF FAMILY CALLED WITH ANY SHAPE (fable_pc, dev/k3-actors/fable/C-VARIADIC-ADAPTER-20261227.md; L2 specification 20.1). A door written with
        # `varargs :[]lmx` last declares that the actual before the Array is a printf format: its row's key ends `@ ...`, and its thunk gives the function "%s"
        # and the whole written text, so the function keeps its own meaning of a stream, a buffer, a size and a count.
        # THE CONVERSION of the format at `at`, where format[at] = '%': end after its letter, the class of its argument (0 none, `%%`; 1 int 2 uint 3 long
        # 4 ulong 5 longlong 6 ulonglong 7 size_t 8 ptrdiff_t 9 double 10 ldouble 11 a string 12 an address 13 a character), stars 1 a width `*`, 2 a
        # precision `*`. 0, or 15 with words
        format_size_at_to_int:
            format :@char
            size :size_t
            at :size_t
            end :@size_t
            class :@int
            stars :@int
            words :@@char
            return: int
            conversion:
                i :size_t at + 1U
                class@ := 0
                stars@ := 0
                if: i < size && format[i] = '%'
                    end@ := i + 1U
                    return: 0
                while: i < size && (format[i] = '-' || format[i] = '+' || format[i] = ' ' || format[i] = '#' || format[i] = '0')
                    i := i + 1U
                if: i < size && format[i] = '*'
                    stars@ := 1
                    i := i + 1U
                else:
                    while: i < size && format[i] >= '0' && format[i] <= '9'
                        i := i + 1U
                    if: i < size && format[i] = '$'
                        words@ := "a numbered conversion of a format (`%1$d`) is not written"
                        return: 15
                if: i < size && format[i] = '.'
                    i := i + 1U
                    if: i < size && format[i] = '*'
                        stars@ := stars@ | 2
                        i := i + 1U
                    else:
                        while: i < size && format[i] >= '0' && format[i] <= '9'
                            i := i + 1U
                # the length: 1 hh, 2 h, 3 l, 4 ll, 5 j, 6 z, 7 t, 8 L
                length :int 0
                if: i < size && format[i] = 'h'
                    length := 2
                    i := i + 1U
                    if: i < size && format[i] = 'h'
                        length := 1
                        i := i + 1U
                if: length = 0 && i < size && format[i] = 'l'
                    length := 3
                    i := i + 1U
                    if: i < size && format[i] = 'l'
                        length := 4
                        i := i + 1U
                if: length = 0 && i < size && (format[i] = 'j' || format[i] = 'z' || format[i] = 't' || format[i] = 'L')
                    if: format[i] = 'j'
                        length := 5
                    if: format[i] = 'z'
                        length := 6
                    if: format[i] = 't'
                        length := 7
                    if: format[i] = 'L'
                        length := 8
                    i := i + 1U
                if: i >= size
                    words@ := "a format ends in the middle of a conversion"
                    return: 15
                letter :char format[i]
                end@ := i + 1U
                signed_one :int (cast: (int) (letter = 'd' || letter = 'i'))
                unsigned_one :int (cast: (int) (letter = 'o' || letter = 'u' || letter = 'x' || letter = 'X'))
                if: (signed_one != 0 || unsigned_one != 0) && length != 8
                    if: length <= 2
                        class@ := 2 - signed_one
                    if: length = 3
                        class@ := 4 - signed_one
                    if: length = 4 || length = 5
                        class@ := 6 - signed_one
                    if: length = 6
                        class@ := 7
                    if: length = 7
                        class@ := 8
                    return: 0
                if: (letter = 'f' || letter = 'F' || letter = 'e' || letter = 'E' || letter = 'g' || letter = 'G' || letter = 'a' || letter = 'A') && (length = 0 || length = 3 || length = 8)
                    class@ := 9
                    if: length = 8
                        class@ := 10
                    return: 0
                if: letter = 'c' && length = 0
                    class@ := 13
                    return: 0
                if: letter = 's' && length = 0
                    class@ := 11
                    return: 0
                if: letter = 'p' && length = 0
                    class@ := 12
                    return: 0
                if: letter = 'n'
                    words@ := "`%n` of a format is not written: the count of a formatted call is its value"
                    return: 15
                words@ := "a format holds a conversion that C's printf does not have, or a wide character, which is not written yet"
                return: 15
        ---
        # THE CLASSES of the arguments of the format in their order (a width or a precision `*` before its conversion's own). 0, or 15 with words
        format_size_classes_to_int:
            format :@char
            size :size_t
            classes :@int
            most :size_t
            count :@size_t
            words :@@char
            return: int
            wanted:
                at :size_t 0U
                taken :size_t 0U
                while: at < size
                    if: format[at] != '%'
                        at := at + 1U
                        continue
                    end :size_t 0U
                    class :int 0
                    stars :int 0
                    told :int NativeRows\format_size_at_to_int\conversion(format size at @end @class @stars words)
                    if: told != 0
                        return: told
                    at := end
                    if: taken + 3U > most
                        words@ := "a format with this many conversions is not written yet"
                        return: 15
                    if: (stars & 1) != 0
                        classes[taken] := 1
                        taken := taken + 1U
                    if: (stars & 2) != 0
                        classes[taken] := 1
                        taken := taken + 1U
                    if: class != 0
                        classes[taken] := class
                        taken := taken + 1U
                count@ := taken
                return: 0
        ---
        # ONE PIECE: the conversion spec (its `*` already written as numbers) given to C with one value of its class, appended to text. 0, 15 with words, 16
        spec_record_class_to_int:
            spec :@char
            record :@
            class :int
            text :@LowerText
            words :@@char
            return: int
            piece:
                need :int 0
                buffer :@char 0
                room :size_t 0U
                round :int 0
                while: round < 2
                    if: round = 1
                        if: need < 0
                            words@ := "the C library refused the format"
                            return: 15
                        room := (cast: (size_t) need) + 1U
                        buffer := (cast: (@char) Memory\count_size\allocate(room 1U))
                        if: buffer = 0
                            words@ := "no memory for the text of a formatted call"
                            return: 15
                    if: class = 1 || class = 13
                        need := c.snprintf(buffer room spec (cast: (@int) record)@)
                    if: class = 2
                        need := c.snprintf(buffer room spec (cast: (@uint) record)@)
                    if: class = 3
                        need := c.snprintf(buffer room spec (cast: (@long) record)@)
                    if: class = 4
                        need := c.snprintf(buffer room spec (cast: (@ulong) record)@)
                    if: class = 5
                        need := c.snprintf(buffer room spec (cast: (@longlong) record)@)
                    if: class = 6
                        need := c.snprintf(buffer room spec (cast: (@ulonglong) record)@)
                    if: class = 7
                        need := c.snprintf(buffer room spec (cast: (@size_t) record)@)
                    if: class = 8
                        need := c.snprintf(buffer room spec (cast: (@ptrdiff_t) record)@)
                    if: class = 9
                        need := c.snprintf(buffer room spec (cast: (@double) record)@)
                    if: class = 10
                        need := c.snprintf(buffer room spec (cast: (@ldouble) record)@)
                    if: class = 11
                        need := c.snprintf(buffer room spec (cast: (@@char) record)@)
                    if: class = 12
                        need := c.snprintf(buffer room spec (cast: (@@) record)@)
                    round := round + 1
                if: need > 0 && LowerOut\text_bytes_count_to_int\add(text buffer (cast: (size_t) need)) != 0
                    words@ := "no memory for the text of a formatted call"
                    Memory\address\free(buffer)
                    return: 15
                Memory\address\free(buffer)
                return: 0
        ---
        # THE WHOLE TEXT of the format with its arguments, records of the TYPEs of their classes in the order of `wanted`. 0, or 15 with words
        format_size_records_count_to_int:
            format :@char
            size :size_t
            records :@@
            count :size_t
            text :@LowerText
            words :@@char
            return: int
            composed:
                at :size_t 0U
                taken :size_t 0U
                spec :@LowerText LowerOut\to_ref_text\new()
                if: spec = 0
                    words@ := "no memory for the text of a formatted call"
                    return: 15
                while: at < size
                    if: format[at] != '%'
                        if: LowerOut\text_char_to_int\put(text format[at]) != 0
                            words@ := "no memory for the text of a formatted call"
                            return: 15
                        at := at + 1U
                        continue
                    end :size_t 0U
                    class :int 0
                    stars :int 0
                    told :int NativeRows\format_size_at_to_int\conversion(format size at @end @class @stars words)
                    if: told != 0
                        return: told
                    if: class = 0
                        if: LowerOut\text_char_to_int\put(text '%') != 0
                            words@ := "no memory for the text of a formatted call"
                            return: 15
                        at := end
                        continue
                    spec\used := 0U
                    i :size_t at
                    while: i < end
                        if: format[i] = '*'
                            number :int (cast: (@int) records[taken])@
                            taken := taken + 1U
                            magnitude :size_t (cast: (size_t) number)
                            if: number < 0
                                magnitude := (cast: (size_t) (0 - (cast: (long) number)))
                                # a negative precision is as if none were written; a negative width is the flag `-`
                                if: spec\used > 0U && spec\bytes[spec\used - 1U] = '.'
                                    spec\used := spec\used - 1U
                                    i := i + 1U
                                    continue
                                if: LowerOut\text_char_to_int\put(spec '-') != 0
                                    words@ := "no memory for the text of a formatted call"
                                    return: 15
                            if: LowerOut\text_number_to_int\write(spec magnitude) != 0
                                words@ := "no memory for the text of a formatted call"
                                return: 15
                            i := i + 1U
                            continue
                        if: LowerOut\text_char_to_int\put(spec format[i]) != 0
                            words@ := "no memory for the text of a formatted call"
                            return: 15
                        i := i + 1U
                    if: LowerOut\text_char_to_int\put(spec '\0') != 0
                        words@ := "no memory for the text of a formatted call"
                        return: 15
                    if: class = 13 && (((cast: (@int) records[taken])@) & 255) = 0
                        words@ := "`%c` given a zero byte is not written: write it by c.putchar(0) or c.fwrite"
                        return: 15
                    outcome :int NativeRows\spec_record_class_to_int\piece(spec\bytes records[taken] class text words)
                    if: outcome != 0
                        return: outcome
                    taken := taken + 1U
                    at := end
                LowerOut\text_to_int\release(spec)
                return: 0
        ---
        # 1 where the key of a row ends ` ...`, the declaration of the printf family
        text_to_int:
            key :@char
            return: int
            declares:
                size :size_t Memory\text\measure(key)
                return: (cast: (int) (size > 4U && key[0] != '(' && Memory\left_right_count\compare(key + size - 4U " ..." 4U) = 0))
        ---
        # the declaration of the function name among the rows, 0 where it has none
        rows_name_to_ref_KernelCRow:
            rows :@KernelCRow
            name :@KernelLmx
            return: @KernelCRow
            declaration:
                number :size_t 0U
                while: rows[number]\name != 0
                    one :@KernelCRow rows + number
                    number := number + 1U
                    if: Memory\text\measure(one\name) = length(name) - 2U && Memory\left_right_count\compare(one\name (cast: (@char) name\storage) + 2U length(name) - 2U) = 0 && NativeRows\text_to_int\declares(one\key) != 0
                        return: one
                return: 0
        ---
        # the words of a declaration's key before the format that are not names of C: the places its wrapper reads before the text
        text_to_size_t:
            key :@char
            return: size_t
            leading:
                words :size_t 0U
                passed :size_t 0U
                at :size_t 0U
                whole :size_t Memory\text\measure(key)
                opened :size_t 0U
                while: at < whole
                    while: at < whole && key[at] != ' '
                        at := at + 1U
                    words := words + 1U
                    at := at + 1U
                at := 0U
                index :size_t 0U
                while: at < whole && index + 2U < words
                    opened := at
                    while: at < whole && key[at] != ' '
                        at := at + 1U
                    if: index > 0U && (at - opened < 3U || key[opened] != 'c' || key[opened + 1U] != '.')
                        passed := passed + 1U
                    index := index + 1U
                    at := at + 1U
                return: passed
        ---
        # the TYPE of the class of a conversion
        class_to_ref_char:
            class :int
            return: @char
            target:
                if: class = 2
                    return: "uint"
                if: class = 3
                    return: "long"
                if: class = 4
                    return: "ulong"
                if: class = 5
                    return: "longlong"
                if: class = 6
                    return: "ulonglong"
                if: class = 7
                    return: "size_t"
                if: class = 8
                    return: "ptrdiff_t"
                if: class = 9
                    return: "double"
                if: class = 10
                    return: "ldouble"
                return: "int"
        ---
        # 1 where the TYPE is a pointer to characters of one byte or an Array of them
        arena_type_to_int:
            arena :@KernelArena
            type :@KernelLmx
            return: int
            characters:
                if: type = 0 || (Walk\arena_type_to_int\pointer(arena type) = 0 && Walk\arena_type_to_int\array(arena type) = 0)
                    return: 0
                parts :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                pointee :@KernelLmx (cast: (@KernelLmx) (parts\target)@)
                return: (cast: (int) (pointee != 0 && Walk\arena_type_to_int\integral(arena pointee) != 0 && Types\item\bytes(pointee) = 1U))
        ---
        # 1 where the value is a pointer or an Array of characters of one byte, or any address
        state_value_to_int:
            state :@InterpreterState
            value :@StaticValue
            return: int
            characters:
                return: NativeRows\arena_type_to_int\characters(state\arena value\type)
            address:
                arena :@KernelArena state\arena
                type :@KernelLmx value\type
                return: (cast: (int) (type != 0 && (Walk\arena_type_to_int\pointer(arena type) != 0 || Walk\arena_type_to_int\array(arena type) != 0)))
        ---
        # THE CALL OF A DECLARED FUNCTION OF THE PRINTF FAMILY from machine code made at run (sys.translate): actuals as the wrapper of the declaration reads
        # them before the format, then the format, then the arguments, each a place of the TYPE of its conversion. The count of the text in result, -1 and the
        # words on the standard error where it is refused
        row_actuals_result_failure_to_int:
            row :@
            actuals :@@
            result :@
            failure :@
            return: int
            c_run:
                chosen :@KernelCRow (cast: (@KernelCRow) row)
                leading :size_t NativeRows\text_to_size_t\leading(chosen\key)
                counted :@longlong (cast: (@longlong) result)
                counted[0U] := -1LL
                format :@char (cast: (@@char) actuals[leading])@
                classes :@int (cast: (@int) Memory\count_size\allocate(64U sizeof(int)))
                text :@LowerText LowerOut\to_ref_text\new()
                called :@@ (cast: (@@) Memory\count_size\allocate(leading + 1U sizeof(@)))
                holding :@@ (cast: (@@) Memory\count_size\allocate(1U sizeof(@)))
                thunks :@@ (cast: (@@) Memory\count_size\allocate(1U sizeof(@)))
                shaped :@KernelNativeRow (cast: (@KernelNativeRow) Memory\count_size\allocate(1U sizeof(KernelNativeRow)))
                answered :@byte (cast: (@byte) Memory\count_size\allocate(64U 1U))
                failed :@byte (cast: (@byte) Memory\count_size\allocate(64U 1U))
                refusal :@char 0
                wanted :size_t 0U
                if: format = 0 || classes = 0 || text = 0 || called = 0 || holding = 0 || thunks = 0 || shaped = 0 || answered = 0 || failed = 0
                    refusal := "no memory or no format for a formatted call"
                format_size :size_t 0U
                if: refusal = 0
                    format_size := Memory\text\measure(format)
                    outcome :int NativeRows\format_size_classes_to_int\wanted(format format_size classes 64U @wanted @refusal)
                if: refusal = 0
                    composed_as :int NativeRows\format_size_records_count_to_int\composed(format format_size actuals + leading + 1U wanted text @refusal)
                if: refusal = 0 && LowerOut\text_char_to_int\put(text '\0') != 0
                    refusal := "no memory for the text of a formatted call"
                if: refusal = 0
                    k :size_t 0U
                    while: k < leading
                        called[k] := actuals[k]
                        k := k + 1U
                    holding@ := (cast: (@) text\bytes)
                    called[leading] := (cast: (@) holding)
                    thunks[0] := chosen\thunk
                    if: Calls\row_thunks_count_actuals_result_failure_graph\call(shaped thunks 1U called (cast: (@) answered) (cast: (@) failed) 0) != 0
                        refusal := "a call of C did not run"
                    else:
                        counted[0U] := (cast: (longlong) (text\used - 1U))
                        if: Memory\left_right_count\compare(chosen\key "int " 4U) = 0
                            counted[0U] := (cast: (longlong) ((cast: (@int) answered))@)
                if: refusal != 0
                    c.fprintf(c.stderr "%s\n" refusal)
                Memory\address\free(classes)
                Memory\address\free(called)
                Memory\address\free(holding)
                Memory\address\free(thunks)
                Memory\address\free(shaped)
                Memory\address\free(answered)
                Memory\address\free(failed)
                if: text != 0
                    LowerOut\text_to_int\release(text)
                return: 0
        ---
        # THE CALL OF A DECLARED FUNCTION OF THE PRINTF FAMILY: the leading actuals by the classes of its declaration, the format, each argument a receiving
        # place of its conversion's TYPE, then the one call of the function with "%s" and the whole text
        state_rows_positions_to_int:
            state :@InterpreterState
            rows :@KernelCRow
            name :@KernelLmx
            given :@@
            marks :@int
            values :@StaticValue
            positions :size_t
            result :@char
            tail :@char
            return: int
            c_formatted:
                arena :@KernelArena state\arena
                if: tail != 0
                    return: Interpreter\state_rule_to_int\refuse(state "a comparison of the value of a formatted call with a number is not written yet: keep the count first")
                # the declaration whose leading classes these actuals are
                chosen :@KernelCRow 0
                leading :size_t 0U
                starts :@@ (cast: (@@) Memory\count_size\allocate(16U sizeof(@)))
                sizes :@size_t (cast: (@size_t) Memory\count_size\allocate(16U sizeof(size_t)))
                if: starts = 0 || sizes = 0
                    return: Interpreter\flows\memory
                number :size_t 0U
                round :int 0
                while: chosen = 0 && round < 2
                    if: rows[number]\name = 0
                        number := 0U
                        round := round + 1
                        continue
                    one :@KernelCRow rows + number
                    number := number + 1U
                    if: Memory\text\measure(one\name) != length(name) - 2U || Memory\left_right_count\compare(one\name (cast: (@char) name\storage) + 2U length(name) - 2U) != 0 || NativeRows\text_to_int\declares(one\key) = 0
                        continue
                    words_count :size_t 0U
                    at :size_t 0U
                    whole :size_t Memory\text\measure(one\key)
                    while: at < whole && words_count < 16U
                        from :size_t at
                        while: at < whole && one\key[at] != ' '
                            at := at + 1U
                        starts[words_count] := (cast: (@) (one\key + from))
                        sizes[words_count] := at - from
                        words_count := words_count + 1U
                        at := at + 1U
                    if: words_count < 3U || positions + 2U < words_count
                        continue
                    leading_here :size_t words_count - 3U
                    fits :int 1
                    j :size_t 0U
                    while: fits != 0 && j < leading_here
                        word :@char (cast: (@char) starts[j + 1U])
                        word_size :size_t sizes[j + 1U]
                        named :int (cast: (int) (word_size > 2U && word[0] = 'c' && word[1] = '.'))
                        if: named != 0
                            fits := 0
                            if: marks[j] = 1
                                written :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) given[j]))
                                if: written != 0 && length(written) = word_size && Memory\left_right_count\compare((cast: (@char) written\storage) word word_size) = 0
                                    fits := 1
                        else:
                            # a name of C where the declaration takes a value: its value, as the program's own text reads it, once no declaration names it
                            if: marks[j] = 1 && round = 0
                                fits := 0
                            if: marks[j] = 1 && round != 0
                                read :int Interpreter\state_slot_to_int\computed(state (cast: (@@) given[j]))
                                if: read != Interpreter\flows\next
                                    return: read
                                Memory\destination_source_count\copy((cast: (@) (values + j)) (cast: (@) state\answer) sizeof(StaticValue))
                                marks[j] := 0
                            if: marks[j] = 0
                                pointed :int NativeRows\state_value_to_int\address(state values + j)
                                if: (cast: (int) (word[0] = '@')) != pointed
                                    fits := 0
                        j := j + 1U
                    if: fits != 0
                        chosen := one
                        leading := leading_here
                if: chosen = 0
                    return: Interpreter\state_rule_to_int\refuse(state "no declared call of this function of the printf family takes these leading arguments")
                if: positions <= leading
                    return: Interpreter\state_rule_to_int\refuse(state "a formatted call gives no format")
                # the format
                told_value :@StaticValue values + leading
                if: marks[leading] != 0 || NativeRows\state_value_to_int\characters(state told_value) = 0 || told_value\magnitude = 0ULL
                    return: Interpreter\state_rule_to_int\refuse(state "the format of a formatted call is not a text of characters")
                if: Walk\arena_type_to_int\array(arena told_value\type) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "an Array of characters as the format of a formatted call is not written yet: give @x[0]")
                format :@char (cast: (@char) (cast: (uintptr_t) told_value\magnitude))
                format_size :size_t Memory\text\measure(format)
                classes :@int (cast: (@int) Memory\count_size\allocate(64U sizeof(int)))
                records :@@ (cast: (@@) Memory\count_size\allocate(64U sizeof(@)))
                called :@@ (cast: (@@) Memory\count_size\allocate(18U sizeof(@)))
                if: classes = 0 || records = 0 || called = 0
                    return: Interpreter\flows\memory
                wanted :size_t 0U
                refusal :@char 0
                if: NativeRows\format_size_classes_to_int\wanted(format format_size classes 64U @wanted @refusal) != 0
                    return: Interpreter\state_rule_to_int\refuse(state refusal)
                if: positions - leading - 1U != wanted
                    return: Interpreter\state_rule_to_int\refuse(state "the arguments of a formatted call are more or fewer than its format's conversions")
                # the leading actuals of the thunk: a name of C is written in the thunk itself
                passed :size_t 0U
                j :size_t 0U
                while: j < leading
                    if: marks[j] != 1
                        word :@char (cast: (@char) starts[j + 1U])
                        if: word[0] = '@'
                            place :@@ (cast: (@@) Memory\count_size\allocate(1U sizeof(@)))
                            if: place = 0
                                return: Interpreter\flows\memory
                            value_at :@StaticValue values + j
                            if: marks[j] = 0
                                place@ := (cast: (@) (cast: (uintptr_t) value_at\magnitude))
                            called[passed] := (cast: (@) place)
                        else:
                            spelled :@char (cast: (@char) Memory\count_size\allocate(sizes[j + 1U] + 1U 1U))
                            if: spelled = 0
                                return: Interpreter\flows\memory
                            Memory\destination_source_count\copy(spelled word sizes[j + 1U])
                            made :@byte Interpreter\state_type_value_to_ref_byte\record(state Literal\arena_spelled\system(arena spelled) values + j)
                            if: made = 0
                                return: Interpreter\state_rule_to_int\refuse(state "an argument of a formatted call has no route to the TYPE of its place")
                            called[passed] := (cast: (@) made)
                        passed := passed + 1U
                    j := j + 1U
                # each argument into the TYPE of its conversion
                k :size_t 0U
                while: k < wanted
                    index :size_t leading + 1U + k
                    value :@StaticValue values + index
                    class :int classes[k]
                    if: marks[index] = 1
                        flow :int Interpreter\state_slot_to_int\computed(state (cast: (@@) given[index]))
                        if: flow != Interpreter\flows\next
                            return: flow
                        Memory\destination_source_count\copy((cast: (@) value) (cast: (@) state\answer) sizeof(StaticValue))
                    if: marks[index] = 2
                        Memory\destination_value_count\fill((cast: (@) value) 0 sizeof(StaticValue))
                        value\state := Static\states\known
                        value\type := Literal\arena_spelled\system(arena "int")
                    if: class = 11 || class = 12
                        address :@@ (cast: (@@) Memory\count_size\allocate(1U sizeof(@)))
                        if: address = 0
                            return: Interpreter\flows\memory
                        if: class = 11 && (NativeRows\state_value_to_int\characters(state value) = 0 || value\magnitude = 0ULL)
                            return: Interpreter\state_rule_to_int\refuse(state "no route from the TYPE of the argument to the `%s` of the format, which takes a text of characters")
                        if: class = 11 && Walk\arena_type_to_int\array(arena value\type) != 0
                            return: Interpreter\state_rule_to_int\refuse(state "an Array of characters to `%s` is not written yet: give @x[0]")
                        if: class = 12 && marks[index] != 2 && NativeRows\state_value_to_int\address(state value) = 0
                            return: Interpreter\state_rule_to_int\refuse(state "no route from the TYPE of the argument to the `%p` of the format, which takes an address")
                        address@ := (cast: (@) (cast: (uintptr_t) value\magnitude))
                        records[k] := (cast: (@) address)
                    else:
                        if: NativeRows\state_value_to_int\address(state value) != 0
                            return: Interpreter\state_rule_to_int\refuse(state "no route from a pointer to a conversion of the format that takes a number")
                        target :@char NativeRows\class_to_ref_char\target(class)
                        record :@byte Interpreter\state_type_value_to_ref_byte\record(state Literal\arena_spelled\system(arena target) value)
                        if: record = 0
                            return: Interpreter\state_rule_to_int\refuse(state "no route from the TYPE of the argument to the TYPE of its conversion of the format")
                        records[k] := (cast: (@) record)
                    k := k + 1U
                text :@LowerText LowerOut\to_ref_text\new()
                if: text = 0
                    return: Interpreter\flows\memory
                if: NativeRows\format_size_records_count_to_int\composed(format format_size records wanted text @refusal) != 0
                    return: Interpreter\state_rule_to_int\refuse(state refusal)
                if: LowerOut\text_char_to_int\put(text '\0') != 0
                    return: Interpreter\flows\memory
                holding :@@ (cast: (@@) Memory\count_size\allocate(1U sizeof(@)))
                thunks :@@ (cast: (@@) Memory\count_size\allocate(1U sizeof(@)))
                shaped :@KernelNativeRow (cast: (@KernelNativeRow) Memory\count_size\allocate(1U sizeof(KernelNativeRow)))
                answered :@byte (cast: (@byte) Memory\count_size\allocate(64U 1U))
                failed :@byte (cast: (@byte) Memory\count_size\allocate(64U 1U))
                if: holding = 0 || thunks = 0 || shaped = 0 || answered = 0 || failed = 0
                    return: Interpreter\flows\memory
                holding@ := (cast: (@) text\bytes)
                called[passed] := (cast: (@) holding)
                thunks[0] := chosen\thunk
                if: Calls\row_thunks_count_actuals_result_failure_graph\call(shaped thunks 1U called (cast: (@) answered) (cast: (@) failed) 0) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "a call of C did not run")
                # what a function of C may have changed in the graph is read again
                Interpreter\state_heads_to_int\aged(state)
                out :@StaticValue state\answer
                Memory\destination_value_count\fill(out 0 sizeof(StaticValue))
                if: result[0] = 'v'
                    out\state := Static\states\none
                    return: Interpreter\flows\next
                count :long (cast: (long) (text\used - 1U))
                if: Memory\left_right_count\compare(chosen\key "int " 4U) = 0
                    count := (cast: (long) ((cast: (@int) answered))@)
                out\state := Static\states\known
                out\type := Literal\arena_spelled\system(arena "int")
                if: count < 0L
                    out\negative := 1
                    out\magnitude := (cast: (ulonglong) (0L - count))
                else:
                    out\magnitude := (cast: (ulonglong) count)
                return: Interpreter\flows\next
'''

patch("native_rows.lm2", [
    ('''                count :size_t 0U
                # a call of C that is an actual of this one is written into the key''', '''                count :size_t 0U
                # a function of the printf family declared in the doors: its actuals are also kept, each with its value, and no call among them is flattened
                family :int (cast: (int) (NativeRows\\rows_name_to_ref_KernelCRow\\declaration(rows name) != 0))
                positions :size_t 0U
                given :@@ (cast: (@@) Memory\\count_size\\allocate(length(holder) + 1U sizeof(@)))
                marks :@int (cast: (@int) Memory\\count_size\\allocate(length(holder) + 1U sizeof(int)))
                values :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(length(holder) + 1U sizeof(StaticValue)))
                if: given = 0 || marks = 0 || values = 0
                    return: Interpreter\\flows\\memory
                formatted :int 0
                adapted :int (cast: (int) (family != 0 && tail = 0))
                # a call of C that is an actual of this one is written into the key'''),
    ('''                while: flow = Interpreter\\flows\\next && found = 0
                    one :@KernelCRow rows + number''', '''                while: flow = Interpreter\\flows\\next && found = 0 && adapted = 0
                    one :@KernelCRow rows + number'''),
    ('''                if: flow = Interpreter\\flows\\next && result[0] = '*' && found = 0
                    # under a cast alone''', '''                if: flow = Interpreter\\flows\\next && result[0] = '*' && found = 0 && adapted = 0
                    # under a cast alone'''),
    ('''                if: flow = Interpreter\\flows\\next && found = 0 && result[0] != '*'
                    other :size_t 0U''', '''                if: flow = Interpreter\\flows\\next && found = 0 && result[0] != '*' && adapted = 0
                    other :size_t 0U'''),
    ('''                    word :@KernelLmx Names\\arena_slot\\lookup(arena cell)
                    if: field = Printer\\field\\atom && word != 0 && length(word) > 2U && Memory\\left_right_count\\compare((cast: (@char) word\\storage) "c." 2U) = 0
                        if: LowerOut\\text_lmx_to_int\\add(key word) != 0''', '''                    word :@KernelLmx Names\\arena_slot\\lookup(arena cell)
                    if: family != 0
                        given[positions] := (cast: (@) cell)
                        marks[positions] := 0
                        positions := positions + 1U
                    if: field = Printer\\field\\atom && word != 0 && length(word) > 2U && Memory\\left_right_count\\compare((cast: (@char) word\\storage) "c." 2U) = 0
                        if: family != 0
                            marks[positions - 1U] := 1
                        if: LowerOut\\text_lmx_to_int\\add(key word) != 0'''),
    ('''                    if: casted = 0 && depth < 8U && Printer\\arena_place\\field(arena zero) = Printer\\field\\frame''', '''                    if: family = 0 && casted = 0 && depth < 8U && Printer\\arena_place\\field(arena zero) = Printer\\field\\frame'''),
    ('''                    if: nought != 0 && casted = 0
                        if: LowerOut\\text_lmx_to_int\\add(key Names\\arena_slot\\lookup(arena zero)) != 0''', '''                    if: nought != 0 && casted = 0
                        if: family != 0
                            marks[positions - 1U] := 2
                        if: LowerOut\\text_lmx_to_int\\add(key Names\\arena_slot\\lookup(arena zero)) != 0'''),
    ('''                    answer :@StaticValue state\\answer
                    if: answer\\state != Static\\states\\known
                        flow := Interpreter\\state_rule_to_int\\refuse(state "an argument of a call of C that has no value")
                        continue
                    type :@KernelLmx answer\\type''', '''                    answer :@StaticValue state\\answer
                    if: answer\\state != Static\\states\\known
                        flow := Interpreter\\state_rule_to_int\\refuse(state "an argument of a call of C that has no value")
                        continue
                    if: family != 0
                        Memory\\destination_source_count\\copy((cast: (@) (values + positions - 1U)) (cast: (@) answer) sizeof(StaticValue))
                    type :@KernelLmx answer\\type'''),
    ('''                if: flow = Interpreter\\flows\\next && found = 0
                    # the sentence names the function''', '''                if: flow = Interpreter\\flows\\next && found = 0 && family != 0
                    formatted := 1
                    flow := NativeRows\\state_rows_positions_to_int\\c_formatted(state rows name given marks values positions result tail)
                if: flow = Interpreter\\flows\\next && found = 0 && formatted = 0
                    # the sentence names the function'''),
    ('''                        told := said\\bytes
                    flow := Interpreter\\state_rule_to_int\\refuse(state told)
                if: flow = Interpreter\\flows\\next''', '''                        told := said\\bytes
                    flow := Interpreter\\state_rule_to_int\\refuse(state told)
                if: flow = Interpreter\\flows\\next && formatted = 0'''),
    ("end: NativeRows\n", FORMATS + "end: NativeRows\n"),
])
# THE MACHINE CODE of sys.translate (tests/sljit_emit.lm2): a declared function of the printf family is called through NativeRows c_run, its format written as
# a string, each argument turned into the TYPE of its conversion
emitter = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = emitter.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, ("sljit_emit", s.count(old), old)
    s = s.replace(old, new)


once('''            unit[9] := (cast: (@) (base + need))
            given :size_t 0U
            at := 0U''', '''            unit[9] := (cast: (@) (base + need))
            # a declared function of the printf family
            family :@KernelCRow 0
            lead :size_t 0U
            classes :@int 0
            wanted :size_t 0U
            if: tail = 0
                family := NativeRows\\rows_name_to_ref_KernelCRow\\declaration((cast: (@KernelCRow) c.lm_program_c_rows) name)
            if: family != 0
                if: result_type != 0 && SljitEmit\\kind\\held(result_type) != 1 && SljitEmit\\kind\\held(result_type) != 2
                    return: SljitRefusal\\reason\\told(s n "the count of a formatted call into a place of this TYPE")
                classes := (cast: (@int) Memory\\count_size\\allocate(64U sizeof(int)))
                if: classes = 0
                    return: 16
                planned :int SljitForeign\\formatted\\planned(s n family slot @lead classes @wanted)
                if: planned != 0
                    return: planned
            index :size_t 0U
            given :size_t 0U
            at := 0U''')
once('''                if: SljitEmit\\cell_of\\floating(actual) = 0
                    continue
                if: LowerOut\\text_char_to_int\\put(key ' ') != 0
                    return: 16''', '''                if: SljitEmit\\cell_of\\floating(actual) = 0
                    continue
                if: family != 0
                    index := index + 1U
                    if: index != lead + 1U
                        # a leading actual by its declared class, an argument by its conversion; a name of C leading is written in the wrapper
                        class :int 0
                        if: index > lead + 1U
                            class := classes[index - lead - 2U]
                        put :int SljitForeign\\argued\\argument(s n family actual (cast: (size_t) (index - 1U)) class depth (base + given))
                        if: put = 0 - 1
                            continue
                        if: put != 0
                            return: put
                        given := given + 1U
                        continue
                if: LowerOut\\text_char_to_int\\put(key ' ') != 0
                    return: 16''')
once('''            row :@KernelCRow SljitForeign\\row\\found(name key)''', '''            row :@KernelCRow family
            if: row = 0
                row := SljitForeign\\row\\found(name key)''')
once('''            helper :@SljitForeign\\Out @(SljitForeign\\out\\called)''', '''            helper :@SljitForeign\\Out @(SljitForeign\\out\\called)
            if: family != 0
                helper := @(NativeRows\\row_actuals_result_failure_to_int\\c_run)
                Memory\\address\\free(classes)''')
once('''    call:
        s :@@
        n :@size_t
        slot :@@
        depth :int
        typed :@@KernelLmx
        tail :@LowerText
        return: int''', '''    formatted:
        s :@@
        n :@size_t
        row :@KernelCRow
        slot :@@
        lead :@size_t
        classes :@int
        wanted :@size_t
        return: int
        # the format of the call at slot by its declaration: written as a string, its conversions as many as the arguments after it
        planned:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            words :size_t 0U
            at :size_t 0U
            whole :size_t Memory\\text\\measure(row\\key)
            while: at < whole
                if: row\\key[at] = ' '
                    words := words + 1U
                at := at + 1U
            if: words < 2U
                return: 15
            lead@ := words - 2U
            node :@KernelLmx (cast: (@KernelLmx) slot@)
            actuals :@@ (cast: (@@) node\\storage)
            found :@@ 0
            count :size_t 0U
            at := 0U
            while: at < length(node)
                if: SljitEmit\\cell_of\\floating(actuals + at) != 0
                    if: count = lead@
                        found := actuals + at
                    count := count + 1U
                at := at + 1U
            if: found = 0
                return: SljitRefusal\\reason\\told(s n "a formatted call gives no format")
            bare :@@ SljitForeign\\cell\\bare(found)
            if: Printer\\arena_place\\field(arena bare) != Printer\\field\\literal || bare@ = 0
                return: SljitRefusal\\reason\\told(s n "a format that is not written as a string")
            quoted :@KernelLmx (cast: (@KernelLmx) bare@)
            form :@KernelLmx Records\\value\\type_of((cast: (@byte) quoted))
            if: form = 0 || ((cast: (@KernelTypeFields) form\\storage))\\family != Types\\arena_to_ref_lmx\\characters(arena)
                return: SljitRefusal\\reason\\told(s n "a format that is not written as a string")
            size :size_t length(quoted)
            kept :@char (cast: (@char) Memory\\count_size\\allocate(size + 1U 1U))
            if: kept = 0
                return: 16
            Memory\\destination_source_count\\copy(kept quoted\\storage size)
            refusal :@char 0
            if: NativeRows\\format_size_classes_to_int\\wanted(kept Memory\\text\\measure(kept) classes 64U wanted @refusal) != 0
                return: SljitRefusal\\reason\\told(s n refusal)
            Memory\\address\\free(kept)
            if: count != lead@ + 1U + wanted@
                return: SljitRefusal\\reason\\told(s n "the arguments of a formatted call are more or fewer than its format's conversions")
            return: 0
    ---
    argued:
        s :@@
        n :@size_t
        row :@KernelCRow
        actual :@@
        index :size_t
        class :int
        depth :int
        place :size_t
        return: int
        # the actual at index into the place: a leading one by the word of the declaration (class 0), an argument by its conversion. -1 where the wrapper
        # writes it itself and no place is taken
        argument:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            word :@KernelLmx Names\\arena_slot\\lookup(arena actual)
            bare :@@ SljitForeign\\cell\\bare(actual)
            target :@KernelLmx 0
            address :int (cast: (int) (class = 11 || class = 12))
            if: class = 0
                # the word of the declaration at this place: the key is result, then the leading classes
                at :size_t 0U
                passed :size_t 0U
                whole :size_t Memory\\text\\measure(row\\key)
                while: at < whole && passed < index + 1U
                    if: row\\key[at] = ' '
                        passed := passed + 1U
                    at := at + 1U
                size :size_t 0U
                while: at + size < whole && row\\key[at + size] != ' '
                    size := size + 1U
                if: size > 2U && row\\key[at] = 'c' && row\\key[at + 1U] = '.'
                    if: word = 0 || length(word) != size || Memory\\left_right_count\\compare((cast: (@char) word\\storage) row\\key + at size) != 0
                        return: SljitRefusal\\reason\\told(s n "a formatted call whose leading names are not those of its declaration")
                    return: 0 - 1
                if: size > 0U && row\\key[at] = '@'
                    address := 1
                else:
                    named :@KernelLmx Names\\arena_bytes_count\\intern(arena row\\key + at size)
                    if: named = 0
                        return: 16
                    target := Literal\\arena_spelled\\system(arena (cast: (@char) named\\storage))
            else:
                if: class = 10
                    return: SljitRefusal\\reason\\told(s n "a long double argument of a formatted call")
                if: address = 0
                    target := Literal\\arena_spelled\\system(arena NativeRows\\class_to_ref_char\\target(class))
            value_type :@KernelLmx 0
            if: address != 0 && SljitEmit\\zero_cell\\literal(bare) != 0
                c.sljit_emit_op1(s[0], c.SLJIT_MOV_P, c.SLJIT_R0, 0, c.SLJIT_IMM, 0)
                value_type := Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void"))
            else:
                status :int SljitEmit\\expression\\written(s n actual (depth + 1) @value_type)
                if: status != 0
                    return: status
            if: address != 0
                if: SljitEmit\\kind\\held(value_type) != 3 || (class = 11 && NativeRows\\arena_type_to_int\\characters(arena value_type) = 0)
                    return: SljitRefusal\\reason\\told(s n "an argument of a formatted call of this TYPE where an address is taken")
                target := value_type
            else:
                if: target = 0 || SljitEmit\\kind\\held(value_type) = 3 || SljitEmit\\kind\\held(value_type) = 0 || SljitEmit\\kind\\held(value_type) = 14
                    return: SljitRefusal\\reason\\told(s n "no route from the TYPE of an argument of a formatted call to the TYPE of its conversion")
                if: SljitEmit\\turn\\made(s value_type target actual c.SLJIT_R0) != 0
                    return: SljitRefusal\\reason\\told(s n "no route from the TYPE of an argument of a formatted call to the TYPE of its conversion")
            c.sljit_emit_op1(s[0], SljitEmit\\move\\of(SljitEmit\\kind\\held(target)), c.SLJIT_MEM1(c.SLJIT_SP), 768 + 8 * (cast: (long) place), c.SLJIT_R0, 0)
            return: 0
    ---
    call:
        s :@@
        n :@size_t
        slot :@@
        depth :int
        typed :@@KernelLmx
        tail :@LowerText
        return: int''')
emitter.write_bytes(s.replace("\n", nl).encode("utf-8"))

# THE DOORS of the runner of scripts, and the promise where they are described
tools = pathlib.Path(sys.argv[1]) / "tools/lm3"


def patch_tool(name, pairs):
    p = tools / name
    b = p.read_bytes()
    nl = "\r\n" if b"\r\n" in b else "\n"
    s = b.decode("utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old)
        s = s.replace(old, new)
    p.write_bytes(s.replace("\n", nl).encode("utf-8"))


patch_tool("lm3.lm2", [
    ("""        # memory: the allocation and release of a script's buffers, and the copy and comparison of bytes
        memory:
""", """        # formats: the printf family with any shape (kernel/native_rows.lm2, c_formatted). A line with an Array `[]lmx` last declares that the argument
        # before the Array is a printf format, and promises nothing else: a function with another meaning of its `...` is not written so (L2 specification 20.1)
        formats:
            vformat :@char (cast: (@char) "%s")
            vargs :[]lmx
            vstream :@ 0
            vbuffer :@char 0
            vsize :size_t 16U
            c.printf(vformat vargs)
            c.fprintf(c.stdout vformat vargs)
            c.fprintf(c.stderr vformat vargs)
            c.fprintf(vstream vformat vargs)
            c.sprintf(vbuffer vformat vargs)
            c.snprintf(vbuffer vsize vformat vargs)
            return: 0
        # memory: the allocation and release of a script's buffers, and the copy and comparison of bytes
        memory:
"""),
    ("if: @(lm3\\doors\\files) = 0 ||", "if: @(lm3\\doors\\formats) = 0 || @(lm3\\doors\\files) = 0 ||"),
])
patch_tool("README.md", [
    ("""## How a door is added
""", """A door whose last actual is an Array `[]lmx` (the group `formats`) declares that the actual before the Array is a `printf` format: a script may then call
that function with any format and arguments. Each conversion takes its argument as a place of its C TYPE; `%n`, a numbered conversion, a zero byte by `%c`,
and a count of arguments other than the format's are refused by words.

## How a door is added
"""),
])
print("applied printf")
