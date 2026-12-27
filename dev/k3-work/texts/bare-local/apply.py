# apply.py KERNELFOLDER: a step by name through a local with a bare `@` whose written value is of no known model (a call, 0): the place is as unknown as an input
import sys
p=sys.argv[1]+'/walk.lm2'; t=open(p,encoding='utf-8').read()
def one(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:120]); t=t.replace(a,b)
one('''                        at := at + 1U
                    if: length(held) < 2U
                        return: 1
                return: 0
            # the same question of the first step of a path, `cell`: what the name there is declared as
''','''                        at := at + 1U
                    if: length(held) < 2U
                        return: 1
                    # a written value of no known model, the answer of a call or 0: what the place holds is known at run alone
                    typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
                    typed_chars :@char Builder\\arena_word_to_ref_char\\text(arena typed)
                    if: typed_chars != 0 && length(typed) = 1U && typed_chars[0] = '@'
                        if: Walk\\state_bare_to_ref_lmx\\model(state cell) = 0
                            return: 1
                return: 0
            # the same question of the first step of a path, `cell`: what the name there is declared as
''')
open(p,'w',encoding='utf-8').write(t); print('bare-local lies')
t=open(p,encoding='utf-8').read()
# `outcome :@ 0`: the builder has made a record of it, a pointer that holds nothing known
one('''                    if: written_as\\family != Types\\arena_to_ref_lmx\\absent_size(arena)
                        return: 0
                    return: 1
''','''                    if: written_as\\family != Types\\arena_to_ref_lmx\\absent_size(arena)
                        if: Records\\value\\type_of((cast: (@byte) cell@)) = Types\\arena_to_ref_lmx\\pointer(arena) && Walk\\state_bare_to_ref_lmx\\model(state cell) = 0
                            return: 1
                        return: 0
                    return: 1
''')
# the last step gives what a field that is a pointer holds; a step before it goes on through such a pointer
one('''                    begun :int Walk\\state_name_word_text_to_int_kept\\begun(state 0 "held" text)
''','''                    search_word :@char "held"
                    if: at = 1U && steps = length(holder)
                        search_word := "aimed"
                    begun :int Walk\\state_name_word_text_to_int_kept\\begun(state 0 search_word text)
''')
open(p,'w',encoding='utf-8').write(t)
p=sys.argv[1]+'/names.lm2'; t=open(p,encoding='utf-8').read()
def kept(word):
    return '''            %s:
                slot :@@ again()
                if: slot != 0
                    return: slot
                slot := Names\\arena_structure_bytes_count\\%s(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                number :size_t (cast: (size_t) (slot - (cast: (@@) structure\\storage)))
                # what a field that is a pointer gives is the cell of the pointer and no slot of this Structure: it is found anew each time
                if: number < length(structure)
                    kept_in@ := (cast: (@) structure)
                    kept_at@ := number
                    kept_of@ := slot@
                return: slot
''' % (word,word)
one('''            held:
                slot :@@ again()
                if: slot != 0
                    return: slot
                slot := Names\\arena_structure_bytes_count\\held(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                kept_in@ := (cast: (@) structure)
                kept_at@ := (cast: (size_t) (slot - (cast: (@@) structure\\storage)))
                kept_of@ := slot@
                return: slot
''',kept('held')+'''            # as `aimed` below
'''+kept('aimed'))
one('''            held:
                slot_of :@@ step()
                if: slot_of@ = 0 || Records\\value\\type_of((cast: (@byte) slot_of@)) != Types\\arena_to_ref_lmx\\structure(arena)
                    c.fputs("a value read''','''            held:
                slot_of :@@ step()
                if: slot_of@ != 0
                    typed :@KernelLmx Records\\value\\type_of((cast: (@byte) slot_of@))
                    # a field that is a pointer: the step goes on through what it holds now, a Structure
                    if: typed = Types\\arena_to_ref_lmx\\pointer(arena) || typed != Types\\arena_to_ref_lmx\\structure(arena) && typed != 0 && (cast: (@KernelTypeFields) typed\\storage)\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                        through :@@ (cast: (@@) slot_of@)
                        if: through@ = 0
                            Platform\\text\\abort("a dereference of a null pointer")
                        if: Records\\value\\type_of((cast: (@byte) through@)) != Types\\arena_to_ref_lmx\\structure(arena)
                            c.fputs("a path through a pointer to no Structure: " c.stderr)
                            c.fwrite(bytes 1U count c.stderr)
                            Platform\\text\\abort("\\n")
                        return: through
                if: slot_of@ = 0 || Records\\value\\type_of((cast: (@byte) slot_of@)) != Types\\arena_to_ref_lmx\\structure(arena)
                    c.fputs("a value read''')
one('''                    c.fputs("a value read through a step by name is not written yet: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    Platform\\text\\abort("\\n")
                return: slot_of
''','''                    c.fputs("a value read through a step by name is not written yet: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    Platform\\text\\abort("\\n")
                return: slot_of
            # the last step, where the position takes an address: the address of a field that is a Structure, and of a field that is a pointer what it holds, 0 too
            aimed:
                slot_of :@@ step()
                if: slot_of@ != 0
                    typed :@KernelLmx Records\\value\\type_of((cast: (@byte) slot_of@))
                    if: typed = Types\\arena_to_ref_lmx\\structure(arena)
                        return: slot_of
                    if: typed = Types\\arena_to_ref_lmx\\pointer(arena) || typed != 0 && (cast: (@KernelTypeFields) typed\\storage)\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                        return: (cast: (@@) slot_of@)
                c.fputs("a value read through a step by name is not written yet: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                Platform\\text\\abort("\\n")
                return: slot_of
''')
open(p,'w',encoding='utf-8').write(t)
# THE WRITTEN VALUE TELLS WHAT A BARE `@` HOLDS ONLY WHERE THE TEXT OF THE METHOD PROVES IT (fable_pc, 27 December, WALK-NOTES «Section 57, the assumption withdrawn», 1 and 2)
p=sys.argv[1]+'/walk.lm2'; t=open(p,encoding='utf-8').read()
one('''        state_recorded_to_ref_lmx:
            state :@WalkState
            cell :@@
            return: @KernelLmx
''','''        # A place declared with a bare `@`, a local of the method that is walked or an input of its group, and the model of the value written in its declaration
        state_cell_model_to_int_told:
            state :@WalkState
            cell :@@
            model :@KernelLmx
            return: int
            # 1 where the text of the method does not prove that the place holds the model: an input, whose actual the text does not show; a local to which a value of another or of no known model is
            # assigned, or whose address is taken. An assignment of 0 changes nothing
            unsure:
                if: state\\flat = 0 || state\\method = 0 || cell = 0 || model = 0
                    return: 0
                if: state\\group != 0 && (cast: (@byte) cell) >= (cast: (@byte) state\\group\\storage) && (cast: (@byte) cell) < (cast: (@byte) ((cast: (@@) state\\group\\storage) + length(state\\group)))
                    return: 1
                name :@KernelLmx Names\\arena_slot\\lookup(state\\arena cell)
                if: name = 0 || Walk\\state_node_cell_to_int_told\\holds(state state\\method cell 0U) = 0
                    return: 0
                if: state\\told_depth > 3
                    return: 1
                state\\told_depth := state\\told_depth + 1
                answer :int Walk\\state_node_name_model_to_int_told\\changed(state state\\method name model 0U)
                state\\told_depth := state\\told_depth - 1
                return: answer
        ---
        state_node_cell_to_int_told:
            state :@WalkState
            node :@KernelLmx
            cell :@@
            depth :size_t
            return: int
            # 1 where the cell stands in the code of node, at any depth
            holds:
                if: node = 0 || depth > 200U || Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                if: (cast: (@byte) cell) >= (cast: (@byte) cells) && (cast: (@byte) cell) < (cast: (@byte) (cells + length(node)))
                    return: 1
                at :size_t 0U
                while: at < length(node)
                    kind :int Printer\\arena_place\\field(state\\arena cells + at)
                    if: kind = Printer\\field\\frame || kind = Printer\\field\\group
                        if: Walk\\state_node_cell_to_int_told\\holds(state (cast: (@KernelLmx) cells[at]) cell depth + 1U) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_node_name_model_to_int_told:
            state :@WalkState
            node :@KernelLmx
            name :@KernelLmx
            model :@KernelLmx
            depth :size_t
            return: int
            changed:
                arena :@KernelArena state\\arena
                if: node = 0 || depth > 200U || Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    child :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: child = 0 || (kind != Printer\\field\\frame && kind != Printer\\field\\group && kind != Printer\\field\\square && kind != Printer\\field\\declaration) || Records\\value\\type_of((cast: (@byte) child)) != Types\\arena_to_ref_lmx\\structure(arena)
                        at := at + 1U
                        continue
                    if: kind = Printer\\field\\frame && label != 0 && Printer\\arena_name\\composite(arena label) = 0 && length(child) != 0U
                        aim :@@ (cast: (@@) child\\storage)
                        writes :int Walk\\lmx_text_to_int\\among(label ":= += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var ++ --")
                        aimed :int (cast: (int) (Printer\\arena_place\\field(arena aim) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena aim) = name))
                        # `(a b) := …`: the name among the places of a group
                        if: writes != 0 && Printer\\arena_place\\field(arena aim) = Printer\\field\\group && aim@ != 0
                            several :@KernelLmx (cast: (@KernelLmx) aim@)
                            one :size_t 0U
                            while: one < length(several)
                                if: Names\\arena_slot\\lookup(arena (cast: (@@) several\\storage) + one) = name
                                    return: 1
                                one := one + 1U
                        if: writes != 0 && aimed != 0
                            if: Walk\\lmx_text_to_int\\among(label ":=") = 0 || length(child) < 2U
                                return: 1
                            if: Walk\\state_slot_to_int\\written_zero(state aim + 1U) = 0 && Walk\\state_written_value_to_ref_lmx\\of(state child aim + 1U 0U) != model
                                return: 1
                        # the address of the place goes out; `name@` after the name is a read through it
                        if: aimed != 0 && length(child) = 1U && Walk\\lmx_text_to_int\\among(label "@") != 0 && Operations\\list_node_to_int\\usage(state\\ops child) != 3
                            return: 1
                    if: Walk\\state_node_name_model_to_int_told\\changed(state child name model depth + 1U) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_recorded_to_ref_lmx:
            state :@WalkState
            cell :@@
            return: @KernelLmx
''')
one('''                return: Builder\\arena_type_count\\pointers(arena described 1U 0)
        ---
        state_written_to_ref_lmx:
''','''                aimed_at :@KernelLmx Builder\\arena_type_count\\pointers(arena described 1U 0)
                if: Walk\\state_cell_model_to_int_told\\unsure(state cell aimed_at) != 0
                    return: 0
                return: aimed_at
        ---
        state_written_to_ref_lmx:
''')
one('''                return: Walk\\state_written_value_to_ref_lmx\\of(state declaration ((cast: (@@) declaration\\storage) + 2U) 0U)
        ---
        # the model Structure that the local named at slot goes by''','''                told :@KernelLmx Walk\\state_written_value_to_ref_lmx\\of(state declaration ((cast: (@@) declaration\\storage) + 2U) 0U)
                typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
                typed_chars :@char Builder\\arena_word_to_ref_char\\text(arena typed)
                if: told != 0 && typed_chars != 0 && length(typed) = 1U && typed_chars[0] = '@'
                    if: Walk\\state_cell_model_to_int_told\\unsure(state cell told) != 0
                        return: 0
                return: told
        ---
        # the model Structure that the local named at slot goes by''')
open(p,'w',encoding='utf-8').write(t)
p=sys.argv[1]+'/layout.lm2'; t=open(p,encoding='utf-8').read()
one('''            entry_through :int
''','''            entry_through :int
            # how deep the question stands, what a value written to a bare place is (state_cell_model_to_int_told): `o := q`, `q := o` ends
            told_depth :int
''')
open(p,'w',encoding='utf-8').write(t)

# a path by name is a path: `h = k`, whose operands are names too, is none (it fell for an input `h :@` before this part)
p=sys.argv[1]+'/walk.lm2'; t=open(p,encoding='utf-8').read()
one('''                operands :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U
                    return: 0
                # `p[i]\\x`: the entry is the head''','''                operands :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U
                    return: 0
                joined :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                if: joined != 0 && Printer\\arena_name_word\\equals(arena joined "\\\\") = 0
                    return: 0
                # `p[i]\\x`: the entry is the head''')
open(p,'w',encoding='utf-8').write(t)
