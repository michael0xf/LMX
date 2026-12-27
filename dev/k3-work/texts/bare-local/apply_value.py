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
