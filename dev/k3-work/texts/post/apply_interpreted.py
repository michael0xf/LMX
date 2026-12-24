# apply_interpreted.py FOLDER: `post:` in a method that the interpreter runs; layout, walk, exchange, interpreter (one line) of FOLDER; interpreter_post.lm2 beside them is a file of its own
import sys,os
d=sys.argv[1]; only=sys.argv[2:]
def lay(name,prs):
    if only and name not in only: return
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:100]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("        ExchangeAsk:\n","""        # the parts of a `post:` as they stand in the graph of the program, 0 for one that is not written
        PostParts:
            asks :@KernelLmx, answers :@KernelLmx
            losses :@KernelLmx, catches :@KernelLmx, lates :@KernelLmx, limits :@KernelLmx
        ExchangeAsk:
""")])
p=os.path.join(d,'walk.lm2')
if not only or 'walk.lm2' in only:
    t=open(p,encoding='utf-8').read()
    a=t.index("                parts :@@ (cast: (@@) holder\\storage)\n                asks :@KernelLmx 0\n                answers :@KernelLmx 0\n"); b=t.index("                if: asks = 0 || length(asks) = 0U\n",a)
    t=t[:a]+"""                told :c.PostParts sys.c\\zero(c.PostParts)
                if: Walk\\arena_holder_parts_wanted_to_int\\read(arena holder @told @(state\\wanted)) != 0
                    return: Walk\\state_form_to_int\\note(state "post (a part of it that the book does not name, or one written twice)")
                asks :@KernelLmx told\\asks
                answers :@KernelLmx told\\answers
                losses :@KernelLmx told\\losses
                catches :@KernelLmx told\\catches
                lates :@KernelLmx told\\lates
                limits :@KernelLmx told\\limits
"""+t[b:]
    o="        state_slot_indent_text_to_int_post:\n"; assert t.count(o)==1
    c=t.rindex("        # A CALL TO ANOTHER THREAD, `post:`",0,t.index(o))
    t=t[:c]+"""        # the parts of a `post:`, read in one place for the translator and for the interpreter (interpreter_post.lm2)
        arena_holder_parts_wanted_to_int:
            arena :@KernelArena
            holder :@KernelLmx
            parts :@PostParts
            wanted :@@KernelLmx
            return: int
            # 1 where a part is not one of the book's or is written twice: its name in wanted
            read:
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: field != Printer\\field\\comment && field != Printer\\field\\skip
                        place :@@KernelLmx 0
                        if: field = Printer\\field\\frame
                            if: Walk\\lmx_text_to_int\\among(name "ask") != 0
                                place := @(parts\\asks)
                            if: Walk\\lmx_text_to_int\\among(name "answer") != 0
                                place := @(parts\\answers)
                            if: Walk\\lmx_text_to_int\\among(name "undelivered") != 0
                                place := @(parts\\losses)
                            if: Walk\\lmx_text_to_int\\among(name "catch") != 0
                                place := @(parts\\catches)
                            if: Walk\\lmx_text_to_int\\among(name "unanswered") != 0
                                place := @(parts\\lates)
                            if: Walk\\lmx_text_to_int\\among(name "timeout") != 0
                                place := @(parts\\limits)
                        wanted@ := name
                        if: place = 0
                            return: 1
                        if: place@ != 0
                            return: 1
                        place@ := (cast: (@KernelLmx) cells[at])
                    at := at + 1U
                return: 0
        ---
"""+t[c:]
    open(p,'w',encoding='utf-8').write(t); print('walk.lm2')
lay('exchange.lm2',[("            travelled:\n","""            travelled:
                # a number as written has no TYPE until a place gives it one, and a letter has no place: the TYPE of its digits then, as in C (C99 6.4.4.1, 6.4.4.2)
                if: value\\type = 0 && value\\floating != 0
                    Interpreter\\state_value_type_to_int\\converted(state value Literal\\arena_spelled\\system(state\\arena "double"))
                if: value\\type = 0
                    value\\type := Static\\arena_negative_magnitude_to_ref_lmx\\holding(state\\arena value\\negative value\\magnitude)
                if: value\\type = 0
                    return: 0
"""),
("        ask_type_place:\n            ask :@ExchangeAsk\n","""        # the same three for the interpreter, which has names and values of the graph and not texts of C: the storage of a name has no NUL behind it
        ask_name:
            ask :@ExchangeAsk
            name :@KernelLmx
            return: int
            step:
                if: ask = 0 || name = 0 || ask\\failed != 0
                    return: 1
                slots :@@ (cast: (@@) ask\\path\\storage)
                slots[ask\\named] := (cast: (@) Literal\\arena_bytes_count\\text(ask\\donor (cast: (@char) name\\storage) length(name)))
                if: slots[ask\\named] = 0
                    ask\\failed := 1
                ask\\named := ask\\named + 1U
                return: ask\\failed
            label:
                if: ask = 0 || name = 0 || ask\\failed != 0 || ask\\given = 0U
                    return: 1
                slots :@@ (cast: (@@) ask\\inputs\\storage)
                bound :@KernelLmx Names\\arena_bytes_count\\intern(ask\\donor (cast: (@char) name\\storage) length(name))
                if: bound = 0 || Names\\arena_slot_record\\rename(ask\\donor slots + (ask\\given - 1U) bound) != 0
                    ask\\failed := 1
                return: ask\\failed
        ---
        arena_ask_value_to_int:
            arena :@KernelArena
            ask :@ExchangeAsk
            value :@StaticValue
            return: int
            # a value of this Thread as the next actual, by the rule of a value that leaves its Thread; 1 where no letter carries it
            given:
                if: ask = 0 || ask\\failed != 0
                    return: 1
                state :@InterpreterState (cast: (@InterpreterState) Memory\\count_size\\allocate(1U sizeof(InterpreterState)))
                record :@byte 0
                if: state != 0
                    state\\arena := ask\\donor
                    record := Exchange\\arena_state_value_to_ref_byte\\travelled(arena state value)
                Memory\\address\\free(state)
                ((cast: (@@) ask\\inputs\\storage))[ask\\given] := (cast: (@) record)
                if: record = 0
                    ask\\failed := 1
                ask\\given := ask\\given + 1U
                return: ask\\failed
        ---
        ask_type_place:
            ask :@ExchangeAsk
""")])
lay('interpreter.lm2',[("""                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "throw") != 0
                    failing""","""                # a call to another Thread (html/LMX_semantics 15.11)
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "post") != 0
                    return: InterpreterPost\\state_slot_to_int\\posted(state slot)
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "throw") != 0
                    failing""")])
