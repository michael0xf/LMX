# apply_bare.py KERNELFOLDER [files]: A NUMBER AS WRITTEN THAT LEAVES ITS PLACE (opus, 24 December; the author's table of bare numbers, kernel/numbers.lm2): in a letter, in a throw, in `Door.tell` a fraction is the exact decimal that it was written as, and no double;
# an integer is the first TYPE of row 1 that holds it. One place says it, Exchange `travelled`; the input that receives it converts it to its own TYPE. exchange, interpreter_post, walk, interpreter, door; after apply_door.py
import sys,os
d=sys.argv[1]; only=sys.argv[2:]
def lay(name,prs):
    if only and name not in only: return
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        # laid already, by a share of mac-sonnet that holds the same place
        if name=='interpreter.lm2' and t.count(n)==1: continue
        assert t.count(o)==1,(name,t.count(o),o[:110]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('exchange.lm2',[(r'''                # a number as written has no TYPE until a place gives it one, and a letter has no place: the TYPE of its digits then, as in C (C99 6.4.4.1, 6.4.4.2)
                if: value\type = 0 && value\floating != 0
                    Interpreter\state_value_type_to_int\converted(state value Literal\arena_spelled\system(state\arena "double"))
''',r'''                # a number as written has no TYPE until a place gives it one, and a letter has no place: it leaves as the table of bare numbers has it (kernel/numbers.lm2), a fraction as its exact decimal and an integer
                # of the first TYPE that holds it; the input that receives it gives it its own
                if: value\type = 0 && value\floating = 1
                    return: Numbers\arena_family_negative_magnitude_exponent_to_ref_byte\exact(state\arena Types\arena_to_ref_lmx\written_decimal(state\arena) value\negative value\magnitude value\exponent)
'''),(r'''        ask_text_count:
            ask :@ExchangeAsk
''',r'''        ask_negative_magnitude_exponent:
            ask :@ExchangeAsk
            negative :int
            magnitude :ulonglong
            exponent :int
            return: int
            # a fraction as written, the next actual: its exact decimal, magnitude times ten to the exponent (kernel/numbers.lm2, rows 4 to 6)
            given:
                if: ask = 0 || ask\failed != 0
                    return: 1
                slots :@@ (cast: (@@) ask\inputs\storage)
                slots[ask\given] := (cast: (@) Numbers\arena_family_negative_magnitude_exponent_to_ref_byte\exact(ask\donor Types\arena_to_ref_lmx\written_decimal(ask\donor) negative magnitude exponent))
                if: slots[ask\given] = 0
                    ask\failed := 1
                ask\given := ask\given + 1U
                return: ask\failed
        ---
        ask_text_count:
            ask :@ExchangeAsk
''')])
lay('interpreter_post.lm2',[(r'''                    # a number as written has no TYPE till a place gives it one
                    if: answer\type = 0
                        if: answer\floating != 0
                            answer\type := Literal\arena_spelled\system(arena "double")
                        else:
                            answer\type := Literal\arena_spelled\system(arena "longlong")
''',r'''                    # a number as written goes to the agent as it goes into a letter
                    if: answer\type = 0
                        record := Exchange\arena_state_value_to_ref_byte\travelled(arena state answer)
                        if: record = 0
                            return: Interpreter\state_rule_to_int\refuse(state "Door.tell: this value has no text")
''')])
lay('walk.lm2',[(r'''                    if: word = 0 && kind != 0 && Printer\arena_place\field(arena valued) = Printer\field\literal && Walk\arena_type_to_int\array(arena kind) != 0
                        at := at + 1U
                        continue
''',r'''                    if: word = 0 && kind != 0 && Printer\arena_place\field(arena valued) = Printer\field\literal && Walk\arena_type_to_int\array(arena kind) != 0
                        at := at + 1U
                        continue
                    # a fraction as written has no TYPE of C: the letter carries its exact decimal
                    if: word = 0 && Walk\arena_slot_out_to_int\fraction(arena valued 0 0 0) != 0
                        at := at + 1U
                        continue
'''),(r'''                    group_word :@char "ask_type_place"
                    if: carried_word = 0
                        group_word := "ask_text_count"
''',r'''                    group_word :@char "ask_type_place"
                    below :int 0
                    coefficient :ulonglong 0ULL
                    tens :int 0
                    fraction :int 0
                    if: carried_word = 0
                        group_word := "ask_text_count"
                        numbered :@@ values + at
                        if: labels[at] != 0
                            numbered := (cast: (@@) ((cast: (@KernelLmx) numbered@))\storage) + 1U
                        fraction := Walk\arena_slot_out_to_int\fraction(arena numbered @below @coefficient @tens)
                        if: fraction != 0
                            group_word := "ask_negative_magnitude_exponent"
'''),(r'''                    LowerOut\text_word_to_int\add(text ", ")
                    if: carried_word = 0
                        written_text :@@ values + at
''',r'''                    LowerOut\text_word_to_int\add(text ", ")
                    if: fraction != 0
                        LowerOut\text_number_to_int\write(text (cast: (size_t) below))
                        LowerOut\text_word_to_int\add(text ", ")
                        LowerOut\text_number_to_int\write(text (cast: (size_t) coefficient))
                        LowerOut\text_word_to_int\add(text "ULL, ")
                        if: tens < 0
                            LowerOut\text_char_to_int\put(text '-')
                            LowerOut\text_number_to_int\write(text (cast: (size_t) (0 - tens)))
                        else:
                            LowerOut\text_number_to_int\write(text (cast: (size_t) tens))
                        if: LowerOut\text_word_to_int\add(text ")\n") != 0
                            return: 2
                    if: carried_word = 0 && fraction = 0
                        written_text :@@ values + at
'''),(r'''                            return: once
                        if: LowerOut\text_word_to_int\add(text ") - 1U)\n") != 0
                            return: 2
                    else:
''',r'''                            return: once
                        if: LowerOut\text_word_to_int\add(text ") - 1U)\n") != 0
                            return: 2
                    if: carried_word != 0
'''),(r'''        state_holder_name_body_to_int:
''',r'''        arena_slot_out_to_int:
            arena :@KernelArena
            slot :@@
            negative :@int
            coefficient :@ulonglong
            exponent :@int
            return: int
            # 1 where the cell is a number as written with a fraction or an exponent, whose exact decimal its record holds; the outs may be 0
            fraction:
                if: Printer\arena_place\field(arena slot) != Printer\field\literal
                    return: 0
                record :@byte (cast: (@byte) slot@)
                if: record = 0
                    return: 0
                below :int 0
                magnitude :ulonglong 0ULL
                tens :int 0
                if: Numbers\arena_record_to_int\exact(arena record @below @magnitude @tens) = 0
                    return: 0
                if: negative != 0
                    negative@ := below
                    coefficient@ := magnitude
                    exponent@ := tens
                return: 1
        ---
        state_holder_name_body_to_int:
''')])
lay('interpreter.lm2',[(r'''                if: Records\value\type_of(record) = type
                    Static\arena_record_result_to_int\literal(arena record value)
                else:
''',r'''                if: Records\value\type_of(record) = type
                    # a fraction as written, which a letter or a graph holds: its exact decimal, with no TYPE till a place gives it one (kernel/numbers.lm2)
                    if: Numbers\arena_record_to_int\exact(arena record @(value\negative) @(value\magnitude) @(value\exponent)) != 0
                        value\state := Static\states\known
                        value\floating := 1
                        value\type := 0
                        return: Interpreter\flows\next
                    Static\arena_record_result_to_int\literal(arena record value)
                else:
''')])
lay('door.lm2',[(r'''                if: record != 0
                    slots[at] := (cast: (@) record)
''',r'''                if: record != 0
                    slots[at] := (cast: (@) record)
                    # a fraction as written is a literal: it has no TYPE, and bears no name but its own, so it stands in a block of the name, `value: 0.1`
                    below :int 0
                    coefficient :ulonglong 0ULL
                    tens :int 0
                    if: Numbers\arena_record_to_int\exact(arena record @below @coefficient @tens) != 0
                        named :@KernelLmx Graph\arena_parent_count\create(arena block 1U)
                        if: named = 0
                            return: 0
                        ((cast: (@@) named\storage))[0] := (cast: (@) record)
                        slots[at] := (cast: (@) named)
''')])
