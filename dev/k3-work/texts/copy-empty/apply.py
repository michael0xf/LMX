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
print('copy-empty lies')
