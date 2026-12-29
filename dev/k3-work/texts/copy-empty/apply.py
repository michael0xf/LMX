# apply.py KERNEL: the copy of an empty group is an empty Structure of its own (LMX_semantics :2598), on both roads; a call without inputs, `copy(f())`, is no empty group (texts, 28 December 2026)
import sys,os
K=sys.argv[1]
def ed(f,prs):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,c,n in prs:
        if s.count(a)!=n: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s)
# the one question of both roads
s=open(os.path.join(K,'printer.lm2'),encoding='utf-8',newline='').read()
a='        arena_place:\n            arena :@KernelArena\n'; i=s.index(a)
if s.count(a)!=1: sys.exit('printer.lm2: arena_place')
j=s.index('            return: int\n',i)+len('            return: int\n')
place=s[i+len(a):j].split(':')[0].strip()
s=s[:j]+'''            # 1 where the place holds a group in brackets with nothing in it, `()`; a call without inputs, `f()`, has a head and is none
            empty_group:
                held :@byte (cast: (@byte) %s@)
                if: held = 0 || Records\\value\\type_of(held) != Types\\arena_to_ref_lmx\\structure(arena) || length((cast: (@KernelLmx) held)) != 0U
                    return: 0
                return: (cast: (int) (Names\\arena_slot\\lookup(arena %s) = 0))
'''%(place,place)+s[j:]
open(os.path.join(K,'printer.lm2'),'w',encoding='utf-8',newline='').write(s)
ed('arrays.lm2',[('''        # merge of one model and nothing more: deep, by one source-to-copy map''','''        empty_to_ref_lmx:
            return: @KernelLmx
            # an empty Structure of its own in the arena of the current Thread: what `copy(())` gives («one empty Structure is still one source for copy», 14.3). The group is
            # written in code and stands in no Structure of the program, so the copy has no parent
            made:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                made :@KernelLmx 0
                if: arena != 0
                    made := Graph\\arena_parent_count\\create(arena 0 0U)
                if: made = 0
                    Platform\\text\\abort("lmx: copy: the copy could not be made\\n")
                return: made
        ---
        # merge of one model and nothing more: deep, by one source-to-copy map''',1)])
ed('walk.lm2',[('if: Records\\value\\type_of((cast: (@byte) operands[over])) != Types\\arena_to_ref_lmx\\structure(state\\arena) || length((cast: (@KernelLmx) operands[over])) != 0U','if: Printer\\arena_place\\empty_group(state\\arena operands + over) = 0',1),
('if: Records\\value\\type_of((cast: (@byte) operands[from])) != Types\\arena_to_ref_lmx\\structure(state\\arena) || length((cast: (@KernelLmx) operands[from])) != 0U','if: Printer\\arena_place\\empty_group(state\\arena operands + from) = 0',1),
('''                    if: Records\\value\\type_of((cast: (@byte) source_frame@)) = Types\\arena_to_ref_lmx\\structure(state\\arena) && length((cast: (@KernelLmx) source_frame@)) = 0U
                        return: Walk\\state_form_to_int\\note(state "copy of an empty group in code" 0)
''','''                    # the copy of an empty group, and the merge of empty groups alone: an empty Structure of its own
                    if: Printer\\arena_place\\empty_group(state\\arena source_frame) != 0
                        emptied :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "empty_to_ref_lmx")
                        if: emptied = 0
                            return: Walk\\state_form_to_int\\note(state "copy: the tree has no Arrays\\\\empty_to_ref_lmx" 0)
                        kept_emptied :@KernelLmx state\\callee
                        state\\callee := emptied
                        emptied_said :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                        state\\callee := kept_emptied
                        if: emptied_said != 0 || LowerOut\\text_word_to_int\\add(text "()") != 0
                            return: 2
                        return: 0
''',1)])
ed('interpreter.lm2',[('if: Records\\value\\type_of((cast: (@byte) cells[over])) != Types\\arena_to_ref_lmx\\structure(arena) || length((cast: (@KernelLmx) cells[over])) != 0U','if: Printer\\arena_place\\empty_group(arena cells + over) = 0',3),
('''                    return: Interpreter\\state_slot_to_int\\merged_anew(state slot)
                came :int Interpreter\\state_slot_to_int\\computed(state cells)
''','''                    return: Interpreter\\state_slot_to_int\\merged_anew(state slot)
                # an empty group: an empty Structure of its own, as the translator writes it
                if: Printer\\arena_place\\empty_group(arena cells) != 0
                    emptied :@StaticValue state\\answer
                    Memory\\destination_value_count\\fill(emptied 0 sizeof(StaticValue))
                    emptied\\state := Static\\states\\known
                    emptied\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    emptied\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) Arrays\\empty_to_ref_lmx\\made()))
                    return: Interpreter\\flows\\next
                came :int Interpreter\\state_slot_to_int\\computed(state cells)
''',1)])
# the TYPE: of the first source that supplies something; of empty groups alone an lmx
ed('walk.lm2',[('''                    # `copy(@S)` and `merge(@M ())` in code give a Structure shaped as their source (semantics 14.3): typed as it is
                    return: Walk\\state_slot_out_to_int\\type(state (cast: (@@) (cast: (@KernelLmx) slot@)\\storage) out)
''','''                    # `copy(@S)` and `merge(@M ())` in code give a Structure shaped as their source (semantics 14.3): typed as it is. An empty group supplies nothing: the TYPE is
                    # that of the first source that does, and of empty groups alone an lmx
                    shaping :@@ (cast: (@@) (cast: (@KernelLmx) slot@)\\storage)
                    shaping_at :size_t 0U
                    while: shaping_at < length((cast: (@KernelLmx) slot@)) && Printer\\arena_place\\empty_group(arena shaping + shaping_at) != 0
                        shaping_at := shaping_at + 1U
                    if: shaping_at < length((cast: (@KernelLmx) slot@))
                        return: Walk\\state_slot_out_to_int\\type(state shaping + shaping_at out)
                    out\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    out\\sort := Operations\\sorts\\value
                    state\\rule := "the copy of an empty group is an empty Structure (LMX_semantics 14.3)"
                    return: 0
''',1),
('''                if: Walk\\lmx_text_to_int\\among(word "copy merge") != 0
                    return: Walk\\state_written_value_to_ref_lmx\\of(state holder cells depth + 1U)
''','''                if: Walk\\lmx_text_to_int\\among(word "copy merge") != 0
                    shaped :size_t 0U
                    while: shaped < length(node) && Printer\\arena_place\\empty_group(arena cells + shaped) != 0
                        shaped := shaped + 1U
                    if: shaped = length(node)
                        return: 0
                    return: Walk\\state_written_value_to_ref_lmx\\of(state holder cells + shaped depth + 1U)
''',1)])
# sys.resize of a Structure: «`sys.resize` can change a variable Structure's length/storage while preserving its descriptor» (LMX_semantics, edit-api-placement); the table of the fields moves
# whole, the header and the values stay (dev/k3-actors/fable/INSTANCE-IN-ONE-PIECE-20261226.md, point 2); a name belongs to the value, so none is bound anew
ed('arrays.lm2',[('''            resize:
                if: arena = 0 || item = 0 || Arena\\arena_address\\held_record(arena, (cast: (@byte) item)) = 0
                    return: 1
''','''            # a Structure: its table of fields moves whole where it must, the header and the values stay; an added field is empty until it is written. A name belongs to the
            # value, so none is bound anew. The room beyond the length is kept in the table of reserves, as an Array's is
            structure:
                room :size_t length(item)
                noted :@size_t 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: (roots\\reserves)@ != 0
                    noted := Arrays\\arena_item\\find(arena item)
                if: noted != 0 && noted@ > room
                    room := noted@
                if: count > room
                    wide :size_t count
                    if: room <= (cast: (size_t) -1) / 2U && wide < room * 2U
                        wide := room * 2U
                    if: wide > (cast: (size_t) -1) / sizeof(@)
                        return: 1
                    moved :@byte Arena\\arena_count_alignment_owner_behind\\allocate(arena, wide * sizeof(@), sizeof(@), item 0U)
                    if: moved = 0
                        return: 1
                    if: length(item) != 0U
                        Memory\\destination_source_count\\copy(moved, item\\storage, length(item) * sizeof(@))
                    # the whole room beyond the length is empty: a path by a number past the length reads no stray bytes
                    Memory\\destination_value_count\\fill(moved + length(item) * sizeof(@), 0, (wide - length(item)) * sizeof(@))
                    item\\storage := moved
                    room := wide
                if: Arrays\\arena_item_capacity_count\\put(arena item room count) != 0
                    return: 1
                held :size_t length(item)
                item\\length := count
                if: count > held
                    Memory\\destination_value_count\\fill((cast: (@byte) item\\storage) + held * sizeof(@), 0, (count - held) * sizeof(@))
                return: 0
            resize:
                if: arena = 0 || item = 0 || Arena\\arena_address\\held_record(arena, (cast: (@byte) item)) = 0
                    return: 1
                if: Records\\value\\type_of((cast: (@byte) item)) = Types\\arena_to_ref_lmx\\structure(arena)
                    return: structure()
''',1)])
# an EMPTY SLOT is a state of the Structure of its own (LMX_semantics :3358 «empty slots»; kernel-implementation 8 «null slots»), no omission: what sys.resize adds, and what a field moved to
# another parent leaves
ed('printer.lm2',[('''            composite :int 15
        ---
''','''            composite :int 15
            # a slot that holds no value: a state of the Structure itself, and no omission, which is a record (LMX_semantics :3358, «empty slots»)
            empty :int 16
        ---
''',1)])
ed('graph.lm2',[('''                value :@byte (cast: (@byte) place@)
                @KernelLmx: name := Names\\arena_slot\\lookup(arena place), type := Records\\value\\type_of(value)
''','''                value :@byte (cast: (@byte) place@)
                # an empty slot, which sys.resize adds and a field moved to another parent leaves
                if: value = 0
                    asked\\place := place
                    asked\\value := 0
                    asked\\name := 0
                    asked\\type := 0
                    asked\\family := 0
                    asked\\head := 0
                    asked\\kind := Printer\\field\\empty
                    return: 0
                @KernelLmx: name := Names\\arena_slot\\lookup(arena place), type := Records\\value\\type_of(value)
''',1)])
print('copy-empty lies')
