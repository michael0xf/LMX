# `satisfies(@Candidate, @Model)` and `satisfies(@Candidate, @Model, @(Use\m))`, the static part (mac, 25 December 2026; LMX_semantics 7.5, 9.1;
# fable's STRUCTURE-AND-MODEL, point 5): 1 or 0 from the fields by their names; the translator writes the constant, the interpreter asks the same method.
# apply.py KERNELFOLDER, over ../words219 (which also gives arena_list_to_size_t through marks220). `test:` of a Consumer is not written
import sys
folder = sys.argv[1]
def edit(f, old, new):
    p = folder + '/' + f
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (f, old[:90], s.count(old))
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))

method = '''        # `satisfies(...)`: 1 where the candidate has the model's fields by their names and TYPEs (with a Consumer, the fields it uses), 0 where not, -1 where the
        # form is not written (a `test:` of a Consumer, a method field, an operand that names no Structure)
        state_holder_to_int_satisfies:
            state :@WalkState
            holder :@KernelLmx
            return: int
            asked:
                arena :@KernelArena state\\arena
                given :size_t Walk\\arena_list_to_size_t\\operands(arena holder)
                if: given < 2U || given > 3U
                    return: -1
                cells :@@ (cast: (@@) holder\\storage)
                candidate :@KernelLmx Walk\\state_slot_to_ref_lmx_addressed\\structure(state cells)
                model :@KernelLmx Walk\\state_slot_to_ref_lmx_addressed\\structure(state cells + 1U)
                if: candidate = 0 || model = 0
                    return: -1
                consumer :@KernelLmx 0
                if: given = 3U
                    consumer := Walk\\state_slot_to_ref_lmx_addressed\\consumer(state cells + 2U)
                    if: consumer = 0
                        return: -1
                fields :@@ (cast: (@@) model\\storage)
                at :size_t 0U
                while: at < length(model)
                    kind :int Printer\\arena_place\\field(arena fields + at)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena fields + at)
                    at := at + 1U
                    if: name = 0 || kind = Printer\\field\\comment || kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                        continue
                    if: Printer\\arena_name_word\\equals(arena name "return") != 0
                        continue
                    if: consumer != 0
                        used :int Walk\\state_holder_name_to_int_used\\under(state consumer model name consumer)
                        if: used < 0
                            return: -1
                        if: used = 0
                            continue
                    state\\wanted := name
                    state\\found := 0
                    ours :c.NameHit sys.c\\zero(c.NameHit)
                    ours\\level := 2
                    Walk\\state_container_limit_into_to_int\\scan(state model (cast: (size_t) -1) @ours)
                    if: ours\\hits != 1 || ours\\type = 0
                        return: -1
                    theirs :c.NameHit sys.c\\zero(c.NameHit)
                    theirs\\level := 2
                    state\\found := 0
                    Walk\\state_container_limit_into_to_int\\scan(state candidate (cast: (size_t) -1) @theirs)
                    if: theirs\\hits != 1 || theirs\\type != ours\\type
                        return: 0
                return: 1
        ---
        state_slot_to_ref_lmx_addressed:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the Structure `@Name` names, 0 for another form
            structure:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: word = 0
                    return: 0
                named :@KernelLmx 0
                # `@Name` is a Frame `@` of the name, or one word with its mark
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "@") != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    inner_cell :@@ (cast: (@@) (cast: (@KernelLmx) slot@)\\storage)
                    if: Printer\\arena_place\\field(arena inner_cell) = Printer\\field\\atom
                        named := Names\\arena_slot\\lookup(arena inner_cell)
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\atom && length(word) > 1U && ((cast: (@char) word\\storage))[0U] = '@' && ((cast: (@char) word\\storage))[1U] != '@'
                    named := Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) + 1U length(word) - 1U)
                if: named = 0 || Printer\\arena_name\\composite(arena named) != 0
                    return: 0
                return: Walk\\state_name_to_ref_lmx\\structure(state named)
            # the method `@(Use\\m)` names: the Frame `@` of a path of two names
            consumer:
                arena :@KernelArena state\\arena
                sign :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || sign = 0 || Printer\\arena_name_word\\equals(arena sign "@") = 0
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                while: length(over) = 1U && Printer\\arena_place\\field(arena (cast: (@@) over\\storage)) = Printer\\field\\group
                    over := (cast: (@KernelLmx) ((cast: (@@) over\\storage))[0])
                if: length(over) != 1U
                    return: 0
                path :@@ (cast: (@@) over\\storage)
                label :@KernelLmx Names\\arena_slot\\lookup(arena path)
                if: Printer\\arena_place\\field(arena path) != Printer\\field\\frame || label = 0 || Printer\\arena_name_word\\equals(arena label "\\\\") = 0
                    return: 0
                steps :@KernelLmx (cast: (@KernelLmx) path@)
                if: length(steps) != 2U
                    return: 0
                step_cells :@@ (cast: (@@) steps\\storage)
                module :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_slot\\lookup(arena step_cells))
                wanted :@KernelLmx Names\\arena_slot\\lookup(arena step_cells + 1U)
                if: module = 0 || wanted = 0
                    return: 0
                inner :@@ (cast: (@@) module\\storage)
                at :size_t 0U
                while: at < length(module)
                    if: Names\\arena_slot\\lookup(arena inner + at) = wanted && Records\\value\\type_of((cast: (@byte) (inner[at]))) = Types\\arena_to_ref_lmx\\structure(arena)
                        return: (cast: (@KernelLmx) inner[at])
                    at := at + 1U
                return: 0
        ---
        # does the Consumer use the field of this name through a place `@Model`: 1 yes, 0 no, -1 where a place of the Model is handed on whole (not followed yet)
        state_holder_name_to_int_used:
            state :@WalkState
            consumer :@KernelLmx
            model :@KernelLmx
            name :@KernelLmx
            level :@KernelLmx
            return: int
            under:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) level\\storage)
                found :int 0
                at :size_t 0U
                while: at < length(level)
                    slot :@@ cells + at
                    kind :int Printer\\arena_place\\field(arena slot)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    at := at + 1U
                    if: kind = Printer\\field\\atom && label != 0 && Walk\\state_name_to_int_modeled\\place(state consumer model label) != 0
                        return: -1
                    if: kind = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label "\\\\") != 0
                        steps :@KernelLmx (cast: (@KernelLmx) slot@)
                        step_cells :@@ (cast: (@@) steps\\storage)
                        if: length(steps) > 1U && Walk\\state_name_to_int_modeled\\place(state consumer model Names\\arena_slot\\lookup(arena step_cells)) != 0
                            if: Names\\arena_slot\\lookup(arena step_cells + 1U) = name
                                found := 1
                            continue
                    if: slot@ != 0 && (kind = Printer\\field\\frame || kind = Printer\\field\\group || kind = Printer\\field\\square)
                        deeper :int Walk\\state_holder_name_to_int_used\\under(state consumer model name (cast: (@KernelLmx) slot@))
                        if: deeper < 0
                            return: -1
                        if: deeper != 0
                            found := 1
                return: found
        ---
        # 1 where the name is a place of requirement `@Model` of the module the Consumer stands in (`item :@Model`)
        state_name_to_int_modeled:
            state :@WalkState
            consumer :@KernelLmx
            model :@KernelLmx
            name :@KernelLmx
            return: int
            place:
                arena :@KernelArena state\\arena
                module :@KernelLmx consumer\\parent
                if: name = 0 || module = 0
                    return: 0
                state\\wanted := name
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\level := 2
                Walk\\state_container_limit_into_to_int\\scan(state module (cast: (size_t) -1) @met)
                if: met\\hits != 1 || met\\type = 0
                    return: 0
                return: (cast: (int) (Walk\\state_model_to_ref_lmx\\of_type(state met\\type 0) = model))
        ---
'''
edit('walk.lm2', '''        state_copy_source_to_int:
            state :@WalkState
''', method + '''        state_copy_source_to_int:
            state :@WalkState
''')
# the counter of operands, where ../marks220 has not given it
s = open(folder + '/walk.lm2', encoding='utf-8', newline='').read()
if 'arena_list_to_size_t:' not in s:
    edit('walk.lm2', '''        # `satisfies(...)`: 1 where''', '''        # how many operands a list holds: a Mix mark of a string and a comment are superstructures, which the base passes over
        arena_list_to_size_t:
            arena :@KernelArena
            list :@KernelLmx
            return: size_t
            operands:
                cells :@@ (cast: (@@) list\\storage)
                count :size_t 0U
                at :size_t 0U
                while: at < length(list)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    if: kind != Printer\\field\\string_mark && kind != Printer\\field\\comment
                        count := count + 1U
                    at := at + 1U
                return: count
        ---
        # `satisfies(...)`: 1 where''')
# its TYPE is int
edit('walk.lm2', '''                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sizeof length sys.alignof") != 0
                    return: sized()
''', '''                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sizeof length sys.alignof") != 0
                    return: sized()
                if: label != 0 && Printer\\arena_name_word\\equals(arena label "satisfies") != 0 && Walk\\state_name_to_ref_lmx\\structure(state label) = 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := Literal\\arena_spelled\\system(arena "int")
                    return: 0
''')
# and its C is the constant
edit('walk.lm2', '''                if: Walk\\lmx_text_to_int\\among(name "sizeof") != 0 && length(holder) = 1U && Printer\\arena_place\\field(arena operands) = Printer\\field\\atom && Walk\\state_sized_to_int\\c_sized(''', '''                if: Printer\\arena_name_word\\equals(arena name "satisfies") != 0 && Walk\\state_name_to_ref_lmx\\structure(state name) = 0
                    answered :int Walk\\state_holder_to_int_satisfies\\asked(state holder)
                    if: answered < 0
                        state\\wanted := name
                        return: Walk\\state_form_to_int\\note(state "satisfies" "This form of satisfies is not written yet.")
                    if: (answered = 1 && LowerOut\\text_word_to_int\\add(text "1") != 0) || (answered = 0 && LowerOut\\text_word_to_int\\add(text "0") != 0)
                        return: 2
                    return: 0
                if: Walk\\lmx_text_to_int\\among(name "sizeof") != 0 && length(holder) = 1U && Printer\\arena_place\\field(arena operands) = Printer\\field\\atom && Walk\\state_sized_to_int\\c_sized(''')
# the interpreter asks the same method
edit('interpreter.lm2', '''                if: Printer\\arena_name_word\\equals(arena word "sizeof") != 0
                    return: sized()
''', '''                if: Printer\\arena_name_word\\equals(arena word "sizeof") != 0
                    return: sized()
                if: Printer\\arena_name_word\\equals(arena word "satisfies") != 0 && Interpreter\\state_name_to_ref_lmx\\modeled(state word) = 0
                    asking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: asking = 0
                        return: Interpreter\\flows\\memory
                    answered :int Walk\\state_holder_to_int_satisfies\\asked(asking holder)
                    if: answered < 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "this form of satisfies is not interpreted yet")
                    state\\answer\\state := Static\\states\\known
                    state\\answer\\negative := 0
                    state\\answer\\floating := 0
                    state\\answer\\exponent := 0
                    state\\answer\\magnitude := (cast: (ulonglong) answered)
                    state\\answer\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "int" 3U))
                    return: Interpreter\\flows\\next
''')
# the frame goes the way of `sizeof` and `type`, not the way of a call, unless the program declares the name itself
edit('walk.lm2', 'if: (Walk\\lmx_text_to_int\\among(name "cast sizeof length parent sys.alignof type linear") != 0 && (Walk\\lmx_text_to_int\\among(name "type linear") = 0 || ', 'if: (Walk\\lmx_text_to_int\\among(name "cast sizeof length parent sys.alignof type linear satisfies") != 0 && (Walk\\lmx_text_to_int\\among(name "type linear satisfies") = 0 || ')
