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
