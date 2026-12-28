# apply.py KERNEL: a member of a declaring block (`int: a := v, x := May\fail(a)`) asks its failure after its own line, as a declaration of its own does (walk.lm2)
import sys,os
K=sys.argv[1]
def ed(f,prs):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,c in prs:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:80]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s)
ed('walk.lm2',[
('''                        valued :int Walk\\state_slot_indent_text_to_int\\expression(state (cast: (@@) pair\\storage) + 1U indent text)
                        if: valued != 0
                            state\\index := state\\index - 1U
                            return: valued
                        while: closes > 0
                            LowerOut\\text_char_to_int\\put(text ')')
                            closes := closes - 1
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        state\\index := state\\index - 1U
                        return: 2
                    at := at + 1U
''','''                        # the value may call a method that declares failures: it is asked after the line of its member, so a later member reads the earlier ones
                        given :@@ (cast: (@@) pair\\storage) + 1U
                        state\\fault_callee := 0
                        state\\fault_guarded := 0
                        state\\fault_serial := 0U
                        state\\fault_value := given
                        state\\fault_inner := 0
                        kept_held :size_t state\\held_count
                        kept_top :size_t state\\top
                        kept_serial :size_t state\\array_serial
                        kept_heads :size_t 0U
                        if: state\\heads != 0
                            kept_heads := state\\heads\\used
                        value_from :size_t text\\used
                        valued :int Walk\\state_slot_indent_text_to_int\\expression(state given indent text)
                        # such a call inside a larger value is written before the line of its member, and the line again after it
                        if: valued != 0 && state\\fault_inner != 0
                            head_text :@LowerText LowerOut\\to_ref_text\\new()
                            if: head_text = 0 || LowerOut\\text_bytes_count_to_int\\add(head_text text\\bytes + member_from value_from - member_from) != 0
                                state\\index := state\\index - 1U
                                return: 2
                            text\\used := member_from
                            if: state\\heads != 0
                                state\\heads\\used := kept_heads
                            state\\array_serial := kept_serial
                            state\\top := kept_top
                            state\\form := 0
                            state\\form_sentence := 0
                            state\\ruled := 0
                            state\\fault_callee := 0
                            state\\fault_guarded := 0
                            state\\fault_value := 0
                            valued := Walk\\state_root_slot_unsure_indent_text_to_int\\taken_out(state given given 0 indent text)
                            state\\fault_callee := 0
                            state\\fault_guarded := 0
                            state\\fault_serial := 0U
                            state\\fault_value := given
                            member_from := text\\used
                            if: valued = 0 && LowerOut\\text_bytes_count_to_int\\add(text head_text\\bytes head_text\\used) != 0
                                valued := 2
                            LowerOut\\text_to_int\\release(head_text)
                            if: valued = 0
                                valued := Walk\\state_slot_indent_text_to_int\\expression(state given indent text)
                            state\\fault_inner := 0
                        state\\held_count := kept_held
                        if: valued != 0
                            state\\index := state\\index - 1U
                            return: valued
                        while: closes > 0
                            LowerOut\\text_char_to_int\\put(text ')')
                            closes := closes - 1
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        state\\index := state\\index - 1U
                        return: 2
                    if: Printer\\arena_place\\field(arena members + at) = Printer\\field\\frame
                        asked_member :int Walk\\state_from_value_type_indent_text_to_int\\asked(state member_from 0U 0 indent text)
                        state\\fault_value := 0
                        if: asked_member != 0
                            state\\index := state\\index - 1U
                            return: asked_member
                    at := at + 1U
'''),
('''                        return: Walk\\state_form_to_int\\note(state "block_member" "A block member written without a label is not written yet.")
                    LowerOut\\text_count_to_int\\spaces(text indent)
''','''                        return: Walk\\state_form_to_int\\note(state "block_member" "A block member written without a label is not written yet.")
                    member_from :size_t text\\used
                    LowerOut\\text_count_to_int\\spaces(text indent)
'''),
])
print('block-faults lies')
