# apply.py KERNELFOLDER: the row of a method names its entry, so that the interpreter can give machine code the address of a method that reads the graph. layout.lm2, native_thunks.lm2, interpreter.lm2, by words
import sys,os
F=sys.argv[1]; T={}; E={}; N={}
def lay(f,o,w,c=1):
    if f not in T:
        s=open(os.path.join(F,f),encoding='utf-8',newline='').read(); E[f]='\r\n' in s; T[f]=s.replace('\r\n','\n'); N[f]=0
    assert T[f].count(o)==c,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=c
lay('layout.lm2','''            # 4, it declares failures (throws)
            takes :uint
''','''            # 4, it declares failures (throws)
            takes :uint
            # the C function that stands for the method's address where its own takes more than the signature: the entry (walk.lm2 state_entry_text_to_int); 0 where it has none
            address :@
''')
lay('native_thunks.lm2','path :@char 0\\n    takes :uint 0\\nstruct: lm_native_shape','path :@char 0\\n    takes :uint 0\\n    address :@ 0\\nstruct: lm_native_shape')
lay('native_thunks.lm2','lm_program_rows :[]lm_native_row [[0 0 0 0]]','lm_program_rows :[]lm_native_row [[0 0 0 0 0]]')
lay('native_thunks.lm2','''add(out "[0 0 0 0] ") != 0''','''add(out "[0 0 0 0 0] ") != 0''')
lay('native_thunks.lm2','''LowerOut\\text_number_to_int\\write(rows takes) != 0 || LowerOut\\text_char_to_int\\put(rows '\\n') != 0
                            return: 1
''','''LowerOut\\text_number_to_int\\write(rows takes) != 0 || LowerOut\\text_char_to_int\\put(rows ' ') != 0
                            return: 1
                        if: NativeThunks\\arena_module_group_method_text_to_int\\entered(arena module_name module group_name name rows) != 0 || LowerOut\\text_char_to_int\\put(rows '\\n') != 0
                            return: 1
''')
lay('native_thunks.lm2','''        arena_structure_to_size_t:
''','''        arena_module_group_method_text_to_int:
            arena :@KernelArena
            module_name :@KernelLmx
            module :@KernelLmx
            group_name :@KernelLmx
            method_name :@KernelLmx
            rows :@LowerText
            return: int
            # the C name of the method's entry, which stands in the group `<group>_lm_entry` of the same module under the method's name; `0` where there is none
            entered:
                tail :@char "_lm_entry"
                at :size_t 0U
                while: at < L1Graph\\slots\\count(module)
                    cell :@@ L1Graph\\slot_at\\address(module at)
                    at := at + 1U
                    title :@KernelLmx L1Graph\\cell_name\\lookup(arena cell)
                    body :@KernelLmx cell@
                    if: title = 0 || body = 0 || length(title) != length(group_name) + 9U
                        continue
                    if: Memory\\left_right_count\\compare((cast: (@char) title\\storage) (cast: (@char) group_name\\storage) length(group_name)) != 0
                        continue
                    if: Memory\\left_right_count\\compare((cast: (@char) title\\storage) + length(group_name) tail 9U) != 0
                        continue
                    inner :size_t 0U
                    while: inner < L1Graph\\slots\\count(body)
                        member :@@ L1Graph\\slot_at\\address(body inner)
                        inner := inner + 1U
                        if: L1Graph\\cell_name\\lookup(arena member) != method_name || L1EmitDecl\\code_child\\check(arena member) = 0
                            continue
                        path :@LowerText LowerOut\\to_ref_text\\new()
                        if: path = 0 || LowerOut\\text_lmx_to_int\\add(path module_name) != 0 || LowerOut\\text_char_to_int\\put(path '\\\\') != 0 || LowerOut\\text_lmx_to_int\\add(path title) != 0
                            return: 1
                        if: LowerOut\\text_char_to_int\\put(path '\\\\') != 0 || LowerOut\\text_lmx_to_int\\add(path method_name) != 0
                            return: 1
                        c_name :@char L1CName\\name(0, 0U, 0U, path\\bytes, path\\used)
                        LowerOut\\text_to_int\\release(path)
                        if: c_name = 0
                            return: 1
                        added :int LowerOut\\text_word_to_int\\add(rows c_name)
                        Memory\\address\\free(c_name)
                        return: added
                return: LowerOut\\text_char_to_int\\put(rows '0')
        ---
        arena_structure_to_size_t:
''')
lay('interpreter.lm2','''                row :@KernelNativeRow rows + number
                if: row\\takes != 0U
                    return: 0
                return: row\\entry
''','''                row :@KernelNativeRow rows + number
                # a method that reads the graph is given by its entry, which has the public signature and finds the graph itself
                if: row\\address != 0
                    return: row\\address
                if: row\\takes != 0U
                    return: 0
                return: row\\entry
''')
# a path that ends at a method is the address of the method, as the translator has it (walk.lm2 path, method_ref); at a block of one operation or number it is the block's value
lay('interpreter.lm2','''                        if: block_there != 0
                            return: Interpreter\\state_named_block_to_int\\valued(state block_there)
''','''                        if: block_there != 0 && Interpreter\\state_named_block_to_int\\acts(state block_there) != 0
                            method_walk :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                            if: method_walk = 0
                                return: Interpreter\\flows\\memory
                            acting :@KernelLmx Builder\\arena_type_count\\pointers(arena Walk\\state_owner_to_ref_lmx\\described(method_walk block_there) 1U 0)
                            if: acting = 0
                                return: Interpreter\\flows\\memory
                            method_at :@StaticValue state\\answer
                            method_at\\state := Static\\states\\known
                            method_at\\negative := 0
                            method_at\\floating := 0
                            method_at\\exponent := 0
                            method_at\\type := acting
                            method_at\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) block_there))
                            return: Interpreter\\flows\\next
                        if: block_there != 0
                            return: Interpreter\\state_named_block_to_int\\valued(state block_there)
''')
lay('interpreter.lm2','''            # the value of the block, in state answer: computed at each occurrence, its names read from where the block stands
            valued:
''','''            # 1 where the Structure is a method: it holds a statement and no method below it, and is not one operation or number, which is a block (the translator tells them apart so too)
            acts:
                arena :@KernelArena state\\arena
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0 || length(block) = 0U
                    return: 0
                cells :@@ (cast: (@@) block\\storage)
                if: length(block) = 1U
                    what :int Builder\\list_place_to_int\\cell(state\\list cells)
                    if: what = Builder\\cells\\value || Printer\\arena_place\\field(arena cells) = Printer\\field\\group
                        return: 0
                    if: what = Builder\\cells\\operation && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells) "\\\\") = 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells) ":=") = 0
                        return: 0
                if: UnitDeclarations\\arena_slot_to_int\\is_method(arena (cast: (@@) @block)) = 0
                    return: 0
                return: (cast: (int) (Unit\\state_slot_to_int\\holds_method(walking (cast: (@@) @block)) = 0))
            # the value of the block, in state answer: computed at each occurrence, its names read from where the block stands
            valued:
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8',newline='').write(T[f].replace('\n','\r\n') if E[f] else T[f]); print(f,N[f])
