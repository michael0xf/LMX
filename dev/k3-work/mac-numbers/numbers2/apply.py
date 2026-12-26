#!/usr/bin/env python3
# Two silent wrong answers with numbers (opus, books s0056/01d and s0221/01b; for 225):
# 1. the table an actor starts with holds no route from a floating value into an integer place (LMX_semantics 2.6): `source :double 1.5`, `d :int32_t source` is refused on both
#    roads, naming both TYPEs; a written number with a fraction too (`x :int 1.5`, `x := 1.5`, `return: 1.5`); a whole one (`1.0`, `1e3`) keeps its value; `cast:` or a row of the
#    program's own has its value;
# 2. a number that is no number (`08`, `0x`, `12abc`) in a declaration of a system TYPE stops the reading with words that name it (LMX_grammar 1.3), and the translator says the
#    same for an operand; free numbers in data stay names (g0193/03a).
#   python3 -B apply.py TREE   (over the join of 224 or 224: conversion_table, walk, interpreter, reader)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("literal.lm2", [(
    '''        text_count_value:
            const: text :@char
''', '''        text_count_written:
            const: text :@char
            count :size_t
            return: int
            # 1 where the word is a number C99 writes: with a point or an exponent a floating number, else an integer in its base with a known suffix (`08`, `0x`, `12abc` are none)
            number:
                hex :int (cast: (int) (count > 1U && text[0] = '0' && (text[1] = 'x' || text[1] = 'X')))
                fraction :int 0
                i :size_t 0U
                while: i < count
                    if: text[i] = '.' || (hex = 0 && (text[i] = 'e' || text[i] = 'E')) || (hex != 0 && (text[i] = 'p' || text[i] = 'P'))
                        fraction := 1
                    i := i + 1U
                if: fraction != 0
                    real :ldouble 0
                    return: (cast: (int) (Literal\\text_count_value\\floating(text count @real) != 0))
                radix :uint 0U
                digits :ulonglong 0
                ending :int 0
                return: (cast: (int) (Literal\\text_count_radix_value_suffix\\integer(text count @radix @digits @ending) != 0))
        ---
        text_count_value:
            const: text :@char
''', 1)])

edit("conversion_table.lm2", [(
    '''                return: (cast: (int) (ConversionTable\\arithmetic_kind\\of(arena from to) >= 0))
        ---
        # THE RULE of the arithmetic TYPEs''',
    '''                # no route of the initial table takes a floating value into an integer place: a loss is written, by a row of the program's own or `cast:` (LMX_semantics 2.6)
                kind :int ConversionTable\\arithmetic_kind\\of(arena from to)
                return: (cast: (int) (kind >= 0 && kind != 5))
        ---
        # THE RULE of the arithmetic TYPEs''', 1)])

edit("walk.lm2", [(
    '''                from :@KernelLmx shown\\type
                if: outcome != 0 || from = 0
                    return: 1
''', '''                from :@KernelLmx shown\\type
                if: outcome != 0 || from = 0
                    return: 1
                # a floating value into an integer place has no route of the initial table (LMX_semantics 2.6); a written number that is whole keeps its value
                whole_class :@KernelLmx Types\\item_to_ref_lmx\\numeric(into)
                if: whole_class != 0 && (whole_class = Types\\arena_to_ref_lmx\\signed_class(arena) || whole_class = Types\\arena_to_ref_lmx\\unsigned_class(arena))
                    if: shown\\open != 0
                        whole_sign :int 0
                        whole_size :ulonglong 0ULL
                        whole_kind :int 0
                        if: Types\\arena_record_to_ref_lmx\\numeric(arena (cast: (@byte) value@)) != 0
                            whole_kind := Builder\\arena_exact_whole\\whole(arena (cast: (@byte) value@) @whole_sign @whole_size)
                        if: whole_kind = 1
                            return: 1
                        state\\wanted := Names\\arena_slot\\lookup(arena value)
                        if: whole_kind < 0
                            Walk\\state_rule_to_int\\refuse(state "the written number fits no numeric TYPE (LMX_grammar 1.3)")
                        else:
                            Walk\\state_rule_to_int\\refuse(state Walk\\state_types_to_ref_char\\routeless(state 0 into))
                        return: 0
                    if: Types\\item_to_ref_lmx\\numeric(from) = Types\\arena_to_ref_lmx\\floating_class(arena) && ConversionTable\\admits\\allowed(arena from into) = 0
                        state\\wanted := Names\\arena_slot\\lookup(arena value)
                        Walk\\state_rule_to_int\\refuse(state Walk\\state_types_to_ref_char\\routeless(state from into))
                        return: 0
''', 1), (
    '''        state_type_text_to_int_words:
''', '''        state_types_to_ref_char:
            state :@WalkState
            from :@KernelLmx
            into :@KernelLmx
            return: @char
            # the words of a route the table does not hold, naming both TYPEs; from 0 is a written number with a fraction
            routeless:
                arena :@KernelArena state\\arena
                why :@LowerText LowerOut\\to_ref_text\\new()
                if: why = 0
                    return: "the conversion table has no route from the TYPE of the value to the TYPE of the place"
                LowerOut\\text_word_to_int\\add(why "the conversion table has no route from ")
                if: from = 0
                    LowerOut\\text_word_to_int\\add(why "a written number with a fraction")
                else:
                    Walk\\state_type_text_to_int_words\\said(state from why)
                LowerOut\\text_word_to_int\\add(why " to ")
                Walk\\state_type_text_to_int_words\\said(state into why)
                LowerOut\\text_word_to_int\\add(why " (LMX_semantics 2.6: a loss is written, cast:)")
                LowerOut\\text_char_to_int\\put(why '\\0')
                kept :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) why\\bytes) why\\used)
                LowerOut\\text_to_int\\release(why)
                if: kept = 0
                    return: "the conversion table has no route from the TYPE of the value to the TYPE of the place"
                return: (cast: (@char) kept\\storage)
        ---
        state_type_text_to_int_words:
''', 1), (
    '''                if: row < 1 || row > 6
                    return: Walk\\state_form_to_int\\note(state "operand_row" "A numbered row of this operand (outside rows 1 to 6) is not written yet.")
''', '''                if: row < 1 || row > 6
                    return: Walk\\state_form_to_int\\note(state "operand_row" "A numbered row of this operand (outside rows 1 to 6) is not written yet.")
                # a number that is none: a digit its base has not, or an unknown suffix (LMX_grammar 1.3)
                probe_radix :uint 0U
                probe_digits :ulonglong 0
                probe_ending :int 0
                if: Literal\\text_count_written\\number(text count) = 0
                    return: Walk\\state_rule_to_int\\refuse(state "a written number is no number: a digit its base has not, or an unknown suffix (LMX_grammar 1.3)")
                if: Literal\\text_count_radix_value_suffix\\integer(text count @probe_radix @probe_digits @probe_ending) = 2 && probe_ending != 0
                    return: Walk\\state_rule_to_int\\refuse(state "the written number fits no numeric TYPE (LMX_grammar 1.3)")
''', 1)])

edit("interpreter.lm2", [(
    '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: value\\floating = 3 || (value\\type != 0 && ConversionTable\\admits\\allowed(arena value\\type type) = 0)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a floating value into a place of an integer TYPE is not interpreted yet")
''', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: Interpreter\\state_type_value_to_int_route\\routeless(state type value) != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a floating value into a place of an integer TYPE is not interpreted yet")
''', 1), (
    '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: value\\floating = 3 || (value\\type != 0 && ConversionTable\\admits\\allowed(arena value\\type type) = 0)
                        return: 0
''', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: Interpreter\\state_type_value_to_int_route\\routeless(state type value) != 0
                        return: 0
''', 1), (
    '''                if: result\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state result type) = 0
                    if: result\\floating = 3 || (result\\type != 0 && ConversionTable\\admits\\allowed(state\\arena result\\type type) = 0)
''', '''                if: result\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state result type) = 0
                    if: Interpreter\\state_type_value_to_int_route\\routeless(state type result) != 0
''', 1), (
    '''            none:
                arena :@KernelArena state\\arena
                if: type = 0 || value\\type = 0 || Interpreter\\state_type_to_int\\pointered(state value\\type) = 0 || Interpreter\\state_type_to_int\\pointered(state type) != 0
''', '''            # 1 where a floating value has no way into an integer TYPE (a whole number is made one before this is asked); the words name both TYPEs
            routeless:
                arena :@KernelArena state\\arena
                class :@KernelLmx Types\\item_to_ref_lmx\\numeric(type)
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
            none:
                arena :@KernelArena state\\arena
                if: type != 0 && value\\floating != 0
                    class_of :@KernelLmx Types\\item_to_ref_lmx\\numeric(type)
                    if: class_of != 0 && (class_of = Types\\arena_to_ref_lmx\\signed_class(arena) || class_of = Types\\arena_to_ref_lmx\\unsigned_class(arena))
                        if: Interpreter\\state_value_type_to_int\\whole(state value type) = 0 && Interpreter\\state_type_value_to_int_route\\routeless(state type value) != 0
                            return: 1
                if: type = 0 || value\\type = 0 || Interpreter\\state_type_to_int\\pointered(state value\\type) = 0 || Interpreter\\state_type_to_int\\pointered(state type) != 0
''', 1)])

edit("reader.lm2", [(
    '''                    if: Builder\\arena_structure\\settle(arena block) != 0
                        Memory\\address\\free(out)
                        Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                        return: 1
''', '''                    if: Builder\\arena_structure\\settle(arena block) != 0
                        Memory\\address\\free(out)
                        Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                        return: 1
                    if: Reader\\state_structure_to_int\\numbers(state block) != 0
                        Memory\\address\\free(out)
                        return: 1
''', 1), (
    '''                if: Builder\\arena_structure\\settle(arena made) != 0
                    Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
''', '''                if: Builder\\arena_structure\\settle(arena made) != 0
                    Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
                if: Reader\\state_structure_to_int\\numbers(state made) != 0
                    return: 0
''', 1), (
    '''        state_code_at_message:
''', '''        state_structure_to_int:
            state :@ReadState
            structure :@KernelLmx
            return: int
            # a declaration of a system TYPE whose written number is none, fits no TYPE, or has a fraction for an integer place (LMX_grammar 1.3: compilation detects it): 0, or 1
            # with the reader's refusal
            numbers:
                arena :@KernelArena state\\arena
                slots :@@ (cast: (@@) structure\\storage)
                at :size_t 0U
                while: at < length(structure)
                    if: Records\\value\\type_of((cast: (@byte) slots[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        declared :@KernelLmx (cast: (@KernelLmx) slots[at])
                        name :@KernelLmx 0
                        head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slots + at @name)
                        type :@KernelLmx 0
                        if: head != 0 && Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\characters(arena)
                            type := Types\\arena_spelling\\system(arena head)
                        class :@KernelLmx 0
                        if: type != 0
                            class := Types\\item_to_ref_lmx\\numeric(type)
                        floating_place :int (cast: (int) (class != 0 && class = Types\\arena_to_ref_lmx\\floating_class(arena)))
                        integer_place :int (cast: (int) (class != 0 && (class = Types\\arena_to_ref_lmx\\signed_class(arena) || class = Types\\arena_to_ref_lmx\\unsigned_class(arena))))
                        if: (floating_place != 0 || integer_place != 0) && length(declared) >= 3U
                            value :@byte (cast: (@byte) ((cast: (@@) declared\\storage))[2])
                            words :@char 0
                            text :@char 0
                            count :size_t 0U
                            left :int (cast: (int) (Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\literal_spelling(arena)))
                            if: left != 0
                                held :@@ (cast: (@@) value)
                                characters :@KernelLmx (cast: (@KernelLmx) held@)
                                text := (cast: (@char) characters\\storage)
                                count := length(characters)
                            else:
                                written_type :@KernelLmx Types\\arena_record_to_ref_lmx\\numeric(arena value)
                                spelled :@KernelLmx 0
                                if: written_type != 0
                                    spelled := Names\\arena_address\\lookup(arena (cast: (@) value))
                                if: spelled != 0 && Records\\value\\type_of((cast: (@byte) spelled)) = Types\\arena_to_ref_lmx\\characters(arena)
                                    text := (cast: (@char) spelled\\storage)
                                    count := length(spelled)
                            skip :size_t 0U
                            if: count > 1U && text[0] = '-'
                                skip := 1U
                            if: count > skip && Scan\\text_end_index_start_to_int\\number_at(text + skip count - skip 0U) != 0
                                if: Literal\\text_count_written\\number(text + skip count - skip) = 0
                                    words := "is no number: a digit its base has not, or an unknown suffix (LMX_grammar 1.3)"
                                else:
                                    if: left != 0
                                        radix :uint 0U
                                        digits :ulonglong 0
                                        ending :int 0
                                        got :int Literal\\text_count_radix_value_suffix\\integer(text + skip count - skip @radix @digits @ending)
                                        if: got = 2 && (ending != 0 || integer_place != 0)
                                            words := "fits no numeric TYPE (LMX_grammar 1.3)"
                                        if: got = 0
                                            precision :int 1
                                            if: type = Literal\\arena_spelled\\system(arena "float")
                                                precision := 0
                                            if: type = Literal\\arena_spelled\\system(arena "ldouble") || integer_place != 0
                                                precision := 2
                                            real :ldouble 0
                                            if: Literal\\text_count_precision_value\\floating(text + skip count - skip precision @real) = 2
                                                words := "fits no numeric TYPE (LMX_grammar 1.3)"
                            if: words = 0 && left = 0 && integer_place != 0
                                decimal_type :@KernelLmx Types\\arena_record_to_ref_lmx\\numeric(arena value)
                                if: decimal_type != 0 && Types\\item_to_ref_lmx\\numeric(decimal_type) = Types\\arena_to_ref_lmx\\written_decimal(arena)
                                    negative :int 0
                                    magnitude :ulonglong 0ULL
                                    whole_kind :int Builder\\arena_exact_whole\\whole(arena value @negative @magnitude)
                                    if: whole_kind = 0
                                        words := "has a fraction: the conversion table has no route into an integer TYPE (LMX_semantics 2.6: a loss is written, cast:)"
                                    if: whole_kind < 0
                                        words := "fits no numeric TYPE (LMX_grammar 1.3)"
                            if: words != 0
                                said :[256]char
                                shown :int (cast: (int) count)
                                if: shown > 80
                                    shown := 80
                                c.snprintf(@said[0] 256U "%.*s %s" shown (cast: (@char) text) words)
                                return: Reader\\state_code_at_message\\refuse(state 211 state\\at @said[0])
                    at := at + 1U
                return: 0
        ---
        state_code_at_message:
''', 1)])

# THE SIX TESTS THAT LEANED ON THE SILENT WAY: the rule changed, the programs that want the loss say it (`cast:`)
T = tree / "lmx-dev/kernel-3/tests"


def test_edit(name, pairs):
    global K
    kept, K = K, T
    edit(name, pairs)
    K = kept


test_edit("conversion_table.lm2", [(
    "ConversionTable\\admits\\allowed(arena double_type int_type) != 1 || ConversionTable\\admits\\allowed(arena int_type double_type) != 1",
    "ConversionTable\\admits\\allowed(arena double_type int_type) != 0 || ConversionTable\\admits\\allowed(arena int_type double_type) != 1", 1)])
test_edit("conversion_rule.lm2", [(
    '''            if: ConversionTable\\admits\\allowed(arena from_type to_type) != 1
                return: 5
''', '''            # a floating value into an integer (kind 5) has no route of the initial table (LMX_semantics 2.6)
            admitted :int 1
            if: kinds[pair] = 5
                admitted := 0
            if: ConversionTable\\admits\\allowed(arena from_type to_type) != admitted
                return: 5
''', 1)])
test_edit("call_result.lm2", [
    ("2 for identity(x) into an int (the result is converted", "2 for identity(x) into an int by cast (no route takes a double into an int; the result is converted", 1),
    ("        third :int Identity\\identity(x)\n", "        third :int (cast: (int) Identity\\identity(x))\n", 1)])
test_edit("array_other_type.lm2", [(
    '''        a :[2]int [0 0]
        b :[2]double [1.0 2.5]
        a := b
        if: a[0] != 1 || a[1] != 2
            return: 1
''', '''        a :[2]int [1 2]
        b :[2]double [0.0 0.0]
        b := a
        if: b[0] != 1.0 || b[1] != 2.0
            return: 1
''', 1)])
import re
# the family test: a cell that computes in a floating TYPE gives an int, so it says the loss (64 cells: float, double or a floating field of the holder)
for name in ("family/family_types.lm2", "control/family_types_control.lm2"):
    f = T / name
    s = f.read_bytes().decode("utf-8")
    floats = set(re.findall(r"\n        (f\d+[ab]) :(?:float|double|ldouble) ", s))
    done = []

    def said(m):
        body = m.group(2)
        if re.search(r"\b(float|double|ldouble)\b|\d\.\d", body) or set(re.findall(r"holder\\(f\d+[ab])", body)) & floats:
            body, n = re.subn(r"\n        return: (.*)\n", r"\n        return: cast: (int) (\1)\n", "\n" + body)
            assert n == 1, (m.group(1), n)
            done.append(m.group(1))
            body = body[1:]
        return "    " + m.group(1) + ":\n" + body

    s = re.sub(r"(?m)^    ([ch]\d+):\n((?:        .*\n)+)", said, s)
    assert len(done) == 64, (name, len(done))
    f.write_bytes(s.encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: no silent float to integer; written numbers that are none")
