# apply.py KERNELFOLDER: inputs of a method that stand in the block of a modifier, `const: text :@char`, `required: n :int`, are inputs as the others: counted, named and filled in their order. interpreter.lm2; over dev/k3-work/texts/joint (mac-sonnet's dfc041215 and the decimals)
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read()
def lay(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:120]); t=t.replace(o,n)
# 1. the number and the position of the inputs
a=t.index('''            # how many inputs the DATA of the group declares, and the position among them of the input named label'''); b=t.index('''        # A FORMAL DECLARED IN A BLOCK, `@T: a b`''')
t=t[:a]+'''            # how many inputs the DATA of the group declares, and the position among them of the input named label, their number where none has that name
            inputs:
                return: position()
            position:
                seen :size_t 0U
                Interpreter\\state_group_holder_label_seen_to_int\\met(state group group label @seen)
                return: seen
        ---
        state_group_holder_label_seen_to_int:
            state :@InterpreterState
            group :@KernelLmx
            holder :@KernelLmx
            label :@KernelLmx
            seen :@size_t
            return: int
            # the inputs that the cells of holder declare, the DATA of group itself or the block of a modifier in it: 1 where the input named label is met, seen the inputs before it
            met:
                arena :@KernelArena state\\arena
                places :@@ (cast: (@@) holder\\storage)
                over :size_t 0U
                while: over < length(holder)
                    modified :@KernelLmx Interpreter\\state_block_to_ref_lmx\\modified(state places + over)
                    if: modified != 0
                        if: Interpreter\\state_group_holder_label_seen_to_int\\met(state group modified label seen) != 0
                            return: 1
                        ---
                    else:
                        if: Builder\\list_place_to_int\\cell(state\\list places + over) = Builder\\cells\\declaration
                            if: Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena places + over)) = 0
                                if: label != 0 && Names\\arena_slot\\lookup(arena places + over) = label
                                    return: 1
                                seen@ := seen@ + 1U
                            ---
                        else:
                            body :@KernelLmx Interpreter\\state_block_to_ref_lmx\\body(state places + over)
                            if: body != 0
                                names_of :@@ (cast: (@@) body\\storage)
                                in_it :size_t 0U
                                while: in_it < length(body)
                                    named :@KernelLmx Interpreter\\state_block_to_ref_lmx\\named(state names_of + in_it)
                                    if: named != 0
                                        if: named = label
                                            return: 1
                                        seen@ := seen@ + 1U
                                    in_it := in_it + 1U
                                ---
                            ---
                        ---
                    over := over + 1U
                return: 0
        ---
'''+t[b:]
# 2. the block of a modifier
i=t.index('        state_block_to_ref_lmx:\n'); j=t.index('            body:\n',i)
t=t[:j]+'''            # the block of `const:` or `required:`, whose cells stand as if beside it; 0 for any other cell
            modified:
                if: Printer\\arena_place\\field(state\\arena slot) != Printer\\field\\frame
                    return: 0
                over_it :@KernelLmx Names\\arena_slot\\lookup(state\\arena slot)
                if: over_it = 0
                    return: 0
                if: Printer\\arena_name_word\\equals(state\\arena over_it "const") = 0 && Printer\\arena_name_word\\equals(state\\arena over_it "required") = 0
                    return: 0
                return: (cast: (@KernelLmx) slot@)
'''+t[j:]
# 3. the filling: the cells of one holder, with the count of the inputs taken and whether a result is described
o='''            described:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                taken :size_t 0U
                described_result :int 0
                at :size_t 0U
                while: at < length(group)
'''
i=t.index(o); e=t.index('''                if: count > taken
                    return: Interpreter\\state_rule_to_int\\refuse(state "more arguments than the method has inputs")
''',i); body=t[i+len(o):e]
assert body.rstrip().endswith('at := at + 1U')
body=body.replace('described_result := 1','described_result@ := 1').replace('taken < count','taken@ < count').replace('present[taken]','present[taken@]').replace('same taken from','same taken@ from').replace('taken := taken + 1U','taken@ := taken@ + 1U')
k=t.index('        # the place of an input declared in a block, of the block\'s TYPE\n',e)
t=t[:i]+'''            described:
                arena :@KernelArena state\\arena
                taken :size_t 0U
                described_result :int 0
                stands :int Interpreter\\state_group_holder_same_from_count_present_taken_result_to_int\\filled(state group group same from count present @taken @described_result)
                if: stands != Interpreter\\flows\\next
                    return: stands
'''+t[e:k]+'''        # the inputs that the cells of holder declare, the DATA of group itself or the block of a modifier in it: taken counts them on, described_result is 1 where a `return:` stands
        state_group_holder_same_from_count_present_taken_result_to_int:
            state :@InterpreterState
            group :@KernelLmx
            holder :@KernelLmx
            same :@InterpreterFrame
            from :size_t
            count :size_t
            present :@byte
            taken :@size_t
            described_result :@int
            return: int
            filled:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    modified :@KernelLmx Interpreter\\state_block_to_ref_lmx\\modified(state cells + at)
                    if: modified != 0
                        inside :int Interpreter\\state_group_holder_same_from_count_present_taken_result_to_int\\filled(state group modified same from count present taken described_result)
                        if: inside != Interpreter\\flows\\next
                            return: inside
                        ---
'''+body.replace('                        holder :@KernelLmx (cast: (@KernelLmx) (cells + at)@)\n                        if: length(holder) = 1U\n','                        answers :@KernelLmx (cast: (@KernelLmx) (cells + at)@)\n                        if: length(answers) = 1U\n').replace('(cast: (@@) holder\\storage))','(cast: (@@) answers\\storage))')+'''                return: Interpreter\\flows\\next
        ---
'''+t[k:]
# 4. a handler's group met as statements, and a constant local
lay('''                        if: Builder\\list_place_to_int\\cell(state\\list slot) = Builder\\cells\\declaration || Interpreter\\state_block_to_ref_lmx\\body(state slot) != 0
                            return: Interpreter\\flows\\next
''','''                        if: Builder\\list_place_to_int\\cell(state\\list slot) = Builder\\cells\\declaration || Interpreter\\state_block_to_ref_lmx\\body(state slot) != 0
                            return: Interpreter\\flows\\next
                        if: Interpreter\\state_block_to_ref_lmx\\modified(state slot) != 0
                            return: Interpreter\\flows\\next
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2 4')
# 5. A string taken as a pointer ends with a zero, as the C literal of the compiled program does (records.lm2 create): an empty one has no storage, and a zero inside of one is a character of it
t=open(p,encoding='utf-8').read()
lay('''                    value\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) text\\storage))
                    return: Interpreter\\flows\\next
                if: Interpreter\\state_type_to_int\\pointered(state type) != 0
''','''                    value\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) text\\storage))
                    # an empty string has no storage, and its address is not 0
                    if: text\\storage = 0
                        empty :@char ""
                        value\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) empty))
                    return: Interpreter\\flows\\next
                if: Interpreter\\state_type_to_int\\pointered(state type) != 0
''')
lay('''(state characters (cast: (@byte) text\\storage) Memory\\text\\measure((cast: (@char) text\\storage)))''','''(state characters (cast: (@byte) text\\storage) length(text))''')
open(p,'w',encoding='utf-8').write(t)
p=os.path.join(sys.argv[1],'records.lm2'); t=open(p,encoding='utf-8').read()
lay('''                    owner :@KernelLmx 0
                    if: fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                        owner := result
                    backing := Arena\\arena_count_alignment_owner\\allocate(arena, count * element_size, element_alignment, owner)
                    if: backing = 0
                        return: 0
                    ---
''','''                    owner :@KernelLmx 0
                    # characters, `char` and `wchar_t`, end with a zero: the address of a string is given where C takes one (`@char`), and the compiled program gives a C literal there. The zero lies behind the storage: neither the
                    # length nor the region of the Array counts it, so one past the last character is still the end
                    behind :size_t 0U
                    if: fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                        owner := result
                        if: Records\\arena_type_to_int\\character(arena (cast: (@KernelLmx) (fields\\target)@)) != 0
                            behind := element_size
                        ---
                    backing := Arena\\arena_count_alignment_owner_behind\\allocate(arena, count * element_size, element_alignment, owner behind)
                    if: backing = 0
                        return: 0
                    if: behind != 0U
                        Memory\\destination_value_count\\fill(backing + count * element_size, 0, behind)
                    ---
''')
lay('''        owner_index_to_ref_ref:
            owner :@KernelLmx
            index :size_t
''','''        arena_type_to_int:
            arena :@KernelArena
            type :@KernelLmx
            return: int
            # 1 where the TYPE is that of a character, `char` or `wchar_t`: asked by the TYPE, for an int is as wide as a wchar_t
            character:
                if: type = 0
                    return: 0
                narrow :@KernelTypeFields (cast: (@KernelTypeFields) Types\\arena_to_ref_lmx\\characters(arena)\\storage)
                if: type = (cast: (@KernelLmx) (narrow\\target)@)
                    return: 1
                if: Types\\item\\bytes(type) != sizeof(wchar_t)
                    return: 0
                return: (cast: (int) (type = Types\\arena_spelled_description\\get(Types\\arena_to_ref_KernelArena\\canonical(arena) "wchar_t")))
        ---
        owner_index_to_ref_ref:
            owner :@KernelLmx
            index :size_t
''')
open(p,'w',encoding='utf-8').write(t)
# 7. the room behind an owned storage: arena.lm2, arrays.lm2
p=os.path.join(sys.argv[1],'arena.lm2'); t=open(p,encoding='utf-8').read()
lay('''return: Arena\\arena_count_alignment_owner\\allocate(arena count alignment 0)''','''return: Arena\\arena_count_alignment_owner_behind\\allocate(arena count alignment 0 0U)''')
lay('''        arena_count_alignment_owner:
            arena :@KernelArena
            size_t: count alignment
            owner :@KernelLmx
            return: @byte
''','''        arena_count_alignment_owner_behind:
            arena :@KernelArena
            size_t: count alignment
            owner :@KernelLmx
            # bytes that lie behind the count and belong to no one: the region of the owner ends before them
            behind :size_t
            return: @byte
''')
lay('''                extra :size_t (alignment - 1U)
                if: owner != 0
                    # the byte before owned''','''                extra :size_t (alignment - 1U + behind)
                if: owner != 0
                    # the byte before owned''')
t=t.replace('Arena\\\\arena_count_alignment_owner\\\\chunk\\\\take'.replace('\\\\','\\'),'Arena\\\\arena_count_alignment_owner_behind\\\\chunk\\\\take'.replace('\\\\','\\'))
lay('''                    if: padding > remaining || count > remaining - padding
                        return: 0
                    chunk\\used := from + padding + count
''','''                    if: padding > remaining || count > remaining - padding || behind > remaining - padding - count
                        return: 0
                    chunk\\used := from + padding + count + behind
''')
assert 'arena_count_alignment_owner\\' not in t
open(p,'w',encoding='utf-8').write(t)
p=os.path.join(sys.argv[1],'arrays.lm2'); t=open(p,encoding='utf-8').read()
lay('''Arena\\arena_count_alignment_owner\\allocate(arena, new_capacity * item_size, Types\\item\\alignment(target), item)''','''Arena\\arena_count_alignment_owner_behind\\allocate(arena, new_capacity * item_size, Types\\item\\alignment(target), item 0U)''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2 2, records.lm2 2, arena.lm2 5, arrays.lm2 1')
# 6. `@: a b := 0`, pointers with no TYPE told, among the inputs and among the locals
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read()
lay('''                if: Printer\\arena_name_word\\equals(arena word "@") != 0
                    if: length(holder) = 1U && Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) = Printer\\field\\frame
                        return: (cast: (@KernelLmx) (cast: (@@) holder\\storage)@)
                    return: 0
                if: Printer\\arena_name_word\\equals(arena word "@@") != 0''','''                if: Printer\\arena_name_word\\equals(arena word "@") != 0
                    # `@int: a b` is `@` over the Frame of its TYPE; `@: a b := 0` holds the names itself, pointers with no TYPE told
                    if: untyped() != 0
                        return: holder
                    return: (cast: (@KernelLmx) (cast: (@@) holder\\storage)@)
                if: Printer\\arena_name_word\\equals(arena word "@@") != 0''')
lay('''                if: Printer\\arena_name_word\\equals(arena word "@") != 0
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    under :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))
                    pointee :@KernelLmx 0
''','''                if: Printer\\arena_name_word\\equals(arena word "@") != 0
                    if: untyped() != 0
                        return: Types\\arena_to_ref_lmx\\pointer(arena)
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    under :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))
                    pointee :@KernelLmx 0
''')
lay('''            # the block of `const:` or `required:`, whose cells''','''            # the holder of a Frame `@` that names no TYPE under it: 0 where the one cell is the Frame of a TYPE
            untyped:
                names :@KernelLmx (cast: (@KernelLmx) slot@)
                first :@@ (cast: (@@) names\\storage)
                if: length(names) = 1U && Printer\\arena_place\\field(state\\arena first) = Printer\\field\\frame
                    if: Printer\\arena_name_word\\equals(state\\arena Names\\arena_slot\\lookup(state\\arena first) ":=") = 0
                        return: 0
                    ---
                return: names
            # the block of `const:` or `required:`, whose cells''')
lay('''                    if: length(holder) != 1U
                        return: Interpreter\\state_rule_to_int\\refuse(state "a declaration of this form is not interpreted yet")
                    under :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))
                    body := (cast: (@KernelLmx) (cast: (@@) holder\\storage)@)
                    pointee :@KernelLmx 0
                    if: under != 0
                        pointee := Interpreter\\state_word_to_ref_lmx\\typed(state under)
                    if: pointee != 0
                        kind := Builder\\arena_type_count\\pointers(arena pointee 1U 0)
                    ---
''','''                    if: length(holder) = 0U
                        return: Interpreter\\state_rule_to_int\\refuse(state "a declaration of this form is not interpreted yet")
                    body := Interpreter\\state_block_to_ref_lmx\\body(state slot)
                    kind := Interpreter\\state_block_to_ref_lmx\\kind(state slot)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2 4')
