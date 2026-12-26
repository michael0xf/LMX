#!/usr/bin/env python3
# A method held in a place of a signature has its count of inputs, the order of their TYPEs and its result (LMX_semantics 7.5: «Swapping the types in `First` would break the match»,
# «type order, input count and result R are checked»); names are no part of it. Over sonnet's apply_sigarray.py (state_signature_to_int\kept): the header lines of the signature and of
# the method's group are compared here, the Arrays by sonnet's loop.
#   python3 -B apply.py TREE   (stops if a block is not there)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "state_signature_to_int:" in t, "sonnet's apply_sigarray.py first"
assert "lines_of:" not in t, "applied already"


def once(old, new):
    global t
    assert t.count(old) == 1, (old[:100], t.count(old))
    t = t.replace(old, new)


once('''                list :@PlaceList Walk\\state_places_ensure\\ensure(state shape)
                if: list = 0
                    return: 0
                at :size_t 0U
''', '''                wrong :int Walk\\state_shape_method_group_to_int\\header(state shape method group)
                if: wrong != 0
                    return: wrong
                list :@PlaceList Walk\\state_places_ensure\\ensure(state shape)
                if: list = 0
                    return: 0
                at :size_t 0U
''')
once('''        ---
        state_record_to_int:
            state :@WalkState
''', '''        ---
        state_holder_lines_to_int:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # the header lines of a group without the names, `:TYPE` for each input and `return: TYPE`; the places the method needs of its owners (`lm_name`) are no part of its signature.
            # 0, or 1 where the group has no header
            lines_of:
                made :@LowerText LowerOut\\to_ref_text\\new()
                if: made = 0
                    return: 1
                kept_form :@char state\\form
                kept_form_sentence :@char state\\form_sentence
                kept_wanted :@KernelLmx state\\wanted
                answer :int Walk\\state_holder_text_to_int\\own(state holder made 0U)
                state\\form := kept_form
                state\\form_sentence := kept_form_sentence
                state\\wanted := kept_wanted
                list :@PlaceList Walk\\state_places_ensure\\ensure(state holder)
                if: list = 0
                    answer := 1
                inputs :size_t 0U
                at :size_t 0U
                while: answer = 0 && at < made\\used
                    stop :size_t at
                    while: stop < made\\used && made\\bytes[stop] != '\\n'
                        stop := stop + 1U
                    from :size_t at
                    hidden :int 0
                    if: stop - at < 7U || Memory\\left_right_count\\compare(made\\bytes + at "return:" 7U) != 0
                        # the inputs come first, one line each; a line after them is a place the method needs of its owners, no part of the signature
                        if: inputs >= list\\count
                            hidden := 1
                        inputs := inputs + 1U
                        while: from < stop && made\\bytes[from] != ':'
                            from := from + 1U
                    if: hidden = 0 && (LowerOut\\text_bytes_count_to_int\\add(text made\\bytes + from stop - from) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0)
                        answer := 1
                    at := stop + 1U
                LowerOut\\text_to_int\\release(made)
                return: answer
        ---
        state_record_to_int:
            state :@WalkState
''')
once('''        ---
        state_holder_lines_to_int:
''', '''        ---
        state_shape_method_group_to_int:
            state :@WalkState
            shape :@KernelLmx
            method :@KernelLmx
            group :@KernelLmx
            return: int
            # 0 the method's header matches the signature's in count, order and result; 1 refused in words; 2 where memory is short
            header:
                wanted_lines :@LowerText LowerOut\\to_ref_text\\new()
                given_lines :@LowerText LowerOut\\to_ref_text\\new()
                if: wanted_lines = 0 || given_lines = 0
                    return: 2
                outcome :int 0
                unread :int Walk\\state_holder_lines_to_int\\lines_of(state shape wanted_lines)
                if: unread = 0
                    unread := Walk\\state_holder_lines_to_int\\lines_of(state group given_lines)
                if: unread = 0
                    outcome := Walk\\state_method_lines_to_int\\compared(state method shape group wanted_lines given_lines)
                LowerOut\\text_to_int\\release(wanted_lines)
                LowerOut\\text_to_int\\release(given_lines)
                return: outcome
        ---
        state_method_lines_to_int:
            state :@WalkState
            method :@KernelLmx
            shape :@KernelLmx
            group :@KernelLmx
            wanted :@LowerText
            given :@LowerText
            return: int
            # the two blocks of header lines, line by line: inputs first, the result last
            compared:
                arena :@KernelArena state\\arena
                wanted_inputs :size_t 0U
                given_inputs :size_t 0U
                which :int 0
                while: which < 2
                    of :@LowerText wanted
                    if: which = 1
                        of := given
                    at :size_t 0U
                    counted :size_t 0U
                    while: at < of\\used
                        stop :size_t at
                        while: stop < of\\used && of\\bytes[stop] != '\\n'
                            stop := stop + 1U
                        if: stop - at < 7U || Memory\\left_right_count\\compare(of\\bytes + at "return:" 7U) != 0
                            counted := counted + 1U
                        at := stop + 1U
                    if: which = 0
                        wanted_inputs := counted
                    else:
                        given_inputs := counted
                    which := which + 1
                why :@LowerText LowerOut\\to_ref_text\\new()
                if: why = 0
                    return: 2
                if: wanted_inputs != given_inputs
                    LowerOut\\text_word_to_int\\add(why "the method does not satisfy the signature of the place: the signature takes ")
                    LowerOut\\text_number_to_int\\write(why wanted_inputs)
                    LowerOut\\text_word_to_int\\add(why " inputs and the method ")
                    LowerOut\\text_number_to_int\\write(why given_inputs)
                a :size_t 0U
                b :size_t 0U
                number :size_t 0U
                while: why\\used = 0U && (a < wanted\\used || b < given\\used)
                    a_stop :size_t a
                    b_stop :size_t b
                    while: a_stop < wanted\\used && wanted\\bytes[a_stop] != '\\n'
                        a_stop := a_stop + 1U
                    while: b_stop < given\\used && given\\bytes[b_stop] != '\\n'
                        b_stop := b_stop + 1U
                    number := number + 1U
                    if: a_stop - a != b_stop - b || Memory\\left_right_count\\compare(wanted\\bytes + a given\\bytes + b a_stop - a) != 0
                        result :int (cast: (int) (a_stop - a >= 7U && Memory\\left_right_count\\compare(wanted\\bytes + a "return:" 7U) = 0))
                        LowerOut\\text_word_to_int\\add(why "the method does not satisfy the signature of the place: ")
                        if: result != 0
                            LowerOut\\text_word_to_int\\add(why "the result, ")
                        else:
                            LowerOut\\text_word_to_int\\add(why "at the input number ")
                            LowerOut\\text_number_to_int\\write(why number)
                            LowerOut\\text_word_to_int\\add(why " ")
                        LowerOut\\text_word_to_int\\add(why "the signature has ")
                        theirs :@KernelLmx 0
                        ours :@KernelLmx 0
                        if: result = 0
                            theirs := Walk\\state_group_size_to_ref_lmx\\shaped(state shape number - 1U)
                            ours := Walk\\state_group_size_to_ref_lmx\\shaped(state group number - 1U)
                        if: theirs != 0
                            Walk\\state_type_text_to_int_words\\said(state theirs why)
                        else:
                            LowerOut\\text_bytes_count_to_int\\add(why wanted\\bytes + a + 1U - (cast: (size_t) result) a_stop - a - 1U + (cast: (size_t) result))
                        LowerOut\\text_word_to_int\\add(why " and the method ")
                        if: ours != 0
                            Walk\\state_type_text_to_int_words\\said(state ours why)
                        else:
                            LowerOut\\text_bytes_count_to_int\\add(why given\\bytes + b + 1U - (cast: (size_t) result) b_stop - b - 1U + (cast: (size_t) result))
                    a := a_stop + 1U
                    b := b_stop + 1U
                if: why\\used = 0U
                    LowerOut\\text_to_int\\release(why)
                    return: 0
                LowerOut\\text_word_to_int\\add(why " (LMX_semantics 7.5)")
                LowerOut\\text_char_to_int\\put(why '\\0')
                said :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) why\\bytes) why\\used)
                LowerOut\\text_to_int\\release(why)
                if: said = 0
                    return: 2
                state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) method))
                state\\form := 0
                return: Walk\\state_rule_to_int\\refuse(state (cast: (@char) said\\storage))
        ---
        state_holder_lines_to_int:
''')
# a copy of a pointer to a signature (`q :@Sig p`, `q := p`) stopped the translator with 14 (:922): one TYPE is one C type, the signature's typedef among them, and needs no cast
once('''                    if: Walk\\state_model_text_to_int\\alike(state into 0 from) != 0
                        return: 0
''', '''                    if: (cast: (@byte) into) = (cast: (@byte) from)
                        return: 0
                    if: Walk\\state_model_text_to_int\\alike(state into 0 from) != 0
                        return: 0
''')
# a place of a bare `@` that holds a method has that method for its shape: its signature is that of the method's group (a signature written after `::` stands for itself)
once('''                if: shape = 0 || Walk\\state_group_to_int\\declares_result(state shape) = 0
                    return: 0
''', '''                if: shape = 0 || Walk\\state_group_to_int\\declares_result(state shape) = 0
                    return: 0
                if: shape\\parent != 0 && Walk\\state_group_to_int\\declares_result(state shape\\parent) != 0
                    above_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) shape\\parent))
                    if: above_name = 0 || Printer\\arena_name_word\\equals(arena above_name "::") = 0
                        shape := shape\\parent
''')
p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    rows = table.read_bytes()
    for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
        if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
            rows += row
    table.write_bytes(rows)
print("applied: count, order and result of a method against its signature")
