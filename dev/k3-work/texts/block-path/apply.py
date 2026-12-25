# apply.py KERNELFOLDER: a path to a named block, `M\f + 1`, in the translator (LMX_semantics 6.2.1: «Resolve visible names and paths in their context»). walk.lm2, by words; after ../named-blocks-2.
# A block of numbers and of such blocks; one that reads a place or calls is refused by name: whether a method reads a name is not asked through a path
# The question is asked only where the ordinary walk of a path has ended at a Structure and a value is due (opus, 25 December: asked of every path it cost 4.4 % of the calls)
import sys,os
F=sys.argv[1]; T={}; E={}; N={}
def lay(o,w,f='walk.lm2'):
    if f not in T:
        s=open(os.path.join(F,f),encoding='utf-8',newline='').read(); E[f]='\r\n' in s; T[f]=s.replace('\r\n','\n'); N[f]=0
    assert T[f].count(o)==1,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=1
lay('''            method_ref :@KernelLmx
''','''            method_ref :@KernelLmx
            # the named block that the path of this value ends at, `M\\f`: its text is the block's expression
            path_block :@KernelLmx
''','layout.lm2')
lay('''            open_blocks :''','''            # 1 where the path that is walked next is asked for its value: one that ends at a named block has the block's
            block_due :int
            open_blocks :''','layout.lm2')
lay('''                out\\method_ref := 0
                out\\container := 0
                field :int''','''                out\\method_ref := 0
                out\\path_block := 0
                out\\container := 0
                field :int''')
lay('''                if: use = 5
                    return: path()
                return: Walk\\state_form_to_int\\note(state "path_use")
''','''                if: use = 5
                    state\\block_due := 1
                    return: path()
                return: Walk\\state_form_to_int\\note(state "path_use")
''')
lay('''                if: outcome = 0 && state\\callee = 0
                    state\\callee := kept_callee
                current :@KernelLmx state\\pathtype
''','''                if: outcome = 0 && state\\callee = 0
                    state\\callee := kept_callee
                if: value_due != 0 && outcome = 0 && out\\container != 0
                    ended_block :@KernelLmx Walk\\state_path_to_ref_lmx_block\\ended(state holder out\\container)
                    if: ended_block != 0
                        state\\structures := 0
                        state\\callee := 0
                        state\\top := state\\top - 1U
                        block_told :int Walk\\state_block_out_text_to_int\\through(state ended_block out 0)
                        out\\path_block := ended_block
                        return: block_told
                current :@KernelLmx state\\pathtype
''')
lay('''                base :@WalkType Walk\\state_to_ref_type\\cell(state)
                outcome :int 0
                at :size_t 1U
                kept_callee :@KernelLmx 0
''','''                base :@WalkType Walk\\state_to_ref_type\\cell(state)
                # taken once: the paths inside this one are asked for themselves
                value_due :int state\\block_due
                state\\block_due := 0
                outcome :int 0
                at :size_t 1U
                kept_callee :@KernelLmx 0
''')
lay('''                    if: graph_outcome = 0 && graph_cell\\method_ref != 0
''','''                    if: graph_outcome = 0 && graph_cell\\path_block != 0
                        return: Walk\\state_block_out_text_to_int\\through(state graph_cell\\path_block 0 text)
                    if: graph_outcome = 0 && graph_cell\\method_ref != 0
''')
lay('''        state_block_into_to_int:
''','''        state_path_to_ref_lmx_block:
            state :@WalkState
            path :@KernelLmx
            # the Structure that the walk of the path has ended at
            base :@KernelLmx
            return: @KernelLmx
            # the named block that a path of plain names ends at, `M\\f`: a Structure of one expression; 0 for any other
            ended:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) path\\storage)
                if: length(base) != 1U || length(path) < 2U || Walk\\state_block_slot_to_int\\declares(state base (cast: (@@) base\\storage)) != 0
                    return: 0
                # a call is what a method of one statement looks like too: such a path is what it was
                if: Walk\\state_block_slot_to_int\\plain(state base (cast: (@@) base\\storage)) = 0 && Walk\\state_block_slot_to_int\\signed(state base (cast: (@@) base\\storage)) = 0
                    return: 0
                at :size_t 0U
                while: at < length(path)
                    if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom || Walk\\name_to_int\\blockable(Names\\arena_slot\\lookup(arena steps + at)) = 0
                        return: 0
                    at := at + 1U
                return: base
        ---
        state_block_out_text_to_int:
            state :@WalkState
            block :@KernelLmx
            out :@WalkType
            text :@LowerText
            return: int
            # the block that a path ends at: its TYPE into out, or its expression in round brackets into text; its names are read from where it stands
            through:
                slot :@@ 0
                # a refusal names the block
                state\\wanted := Names\\arena_address\\lookup(state\\arena (cast: (@) block))
                told :int Walk\\state_block_into_to_int\\expression(state block @slot)
                if: told != 0
                    return: told
                state\\wanted := Names\\arena_address\\lookup(state\\arena (cast: (@) block))
                if: state\\block_within != 0
                    return: Walk\\state_form_to_int\\note(state "a path to a named block that reads a place or calls")
                here :c.FailureVisit sys.c\\zero(c.FailureVisit)
                here\\method := block
                here\\above := state\\open_blocks
                kept_method :@KernelLmx state\\method
                kept_group :@KernelLmx state\\group
                kept_list :@KernelLmx state\\list
                kept_index :size_t state\\index
                state\\open_blocks := @here
                state\\method := block
                state\\group := block\\parent
                state\\list := block
                state\\index := 0U
                done :int 0
                if: text = 0
                    done := Walk\\state_slot_out_to_int\\type(state slot out)
                else:
                    done := LowerOut\\text_char_to_int\\put(text '(')
                    if: done = 0
                        done := Walk\\state_slot_indent_text_to_int\\expression(state slot 0U text)
                    if: done = 0
                        done := LowerOut\\text_char_to_int\\put(text ')')
                state\\open_blocks := here\\above
                state\\method := kept_method
                state\\group := kept_group
                state\\list := kept_list
                state\\index := kept_index
                return: done
        ---
        state_block_into_to_int:
''')
lay('''            # 1 where the expression is of written numbers,''','''            # 1 where the cell is an operation by a sign of C: a block and no statement of a method
            signed:
                if: Printer\\arena_place\\field(state\\arena slot) != Printer\\field\\frame || Builder\\list_place_to_int\\cell(state\\ops slot) != Builder\\cells\\operation
                    return: 0
                return: Walk\\lmx_text_to_int\\among(Names\\arena_slot\\lookup(state\\arena slot) "+ - * / % < > <= >= = != && || ! ~ << >> & | ^ ?:")
            # 1 where the expression is of written numbers,''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8',newline='').write(T[f].replace('\n','\r\n') if E[f] else T[f]); print(f,N[f])
