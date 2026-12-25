# apply.py KERNELFOLDER: a path to a named block, `M\f + 1`, in the translator (LMX_semantics 6.2.1: «Resolve visible names and paths in their context»). walk.lm2, by words; after ../named-blocks-2.
# A block of numbers and of such blocks; one that reads a place or calls is refused by name: whether a method reads a name is not asked through a path
import sys,os
p=os.path.join(sys.argv[1],'walk.lm2'); t=open(p,encoding='utf-8',newline='').read()
crlf='\r\n' in t; t=t.replace('\r\n','\n')
def lay(o,w):
    global t
    assert t.count(o)==1,(t.count(o),o[:120]); t=t.replace(o,w)
lay('''                if: use = 5
                    return: path()
                return: Walk\\state_form_to_int\\note(state "path_use")
''','''                if: use = 5
                    whole_path :@KernelLmx (cast: (@KernelLmx) slot@)
                    path_block :@KernelLmx Walk\\state_path_to_ref_lmx_block\\ended(state whole_path)
                    if: path_block != 0
                        return: Walk\\state_block_out_text_to_int\\through(state path_block out 0)
                    return: path()
                return: Walk\\state_form_to_int\\note(state "path_use")
''')
lay('''                if: use = 5
                    return: path()
                if: use < 1 || use > 3
''','''                if: use = 5
                    whole_path :@KernelLmx (cast: (@KernelLmx) slot@)
                    path_block :@KernelLmx Walk\\state_path_to_ref_lmx_block\\ended(state whole_path)
                    if: path_block != 0
                        return: Walk\\state_block_out_text_to_int\\through(state path_block 0 text)
                    return: path()
                if: use < 1 || use > 3
''')
lay('''        state_block_into_to_int:
''','''        state_path_to_ref_lmx_block:
            state :@WalkState
            path :@KernelLmx
            return: @KernelLmx
            # the named block that a path of plain names ends at, `M\\f`: a Structure of one expression, whose name no place of its Structure bears; 0 for any other path
            ended:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) path\\storage)
                if: length(path) < 2U
                    return: 0
                at :size_t 0U
                while: at < length(path)
                    if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom || Walk\\name_to_int\\blockable(Names\\arena_slot\\lookup(arena steps + at)) = 0
                        return: 0
                    at := at + 1U
                wanted :@KernelLmx state\\wanted
                found :@KernelLmx state\\found
                named :int state\\named
                met :c.NameHit sys.c\\zero(c.NameHit)
                base :@KernelLmx 0
                state\\wanted := Names\\arena_slot\\lookup(arena steps)
                if: Walk\\state_into_to_int\\find(state @met) = 0
                    base := Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_slot\\lookup(arena steps))
                at := 1U
                while: base != 0 && at < length(path)
                    # a place of that name in the Structure is the step, and no block
                    here :c.NameHit sys.c\\zero(c.NameHit)
                    here\\level := 2
                    state\\wanted := Names\\arena_slot\\lookup(arena steps + at)
                    Walk\\state_container_limit_into_to_int\\scan(state base (cast: (size_t) -1) @here)
                    if: here\\hits != 0
                        base := 0
                    else:
                        base := Walk\\state_holder_name_to_ref_lmx\\level(state base Names\\arena_slot\\lookup(arena steps + at))
                        if: state\\named != 1
                            base := 0
                    at := at + 1U
                state\\wanted := wanted
                state\\found := found
                state\\named := named
                if: base = 0 || length(base) != 1U || Walk\\state_block_slot_to_int\\declares(state base (cast: (@@) base\\storage)) != 0
                    return: 0
                # a call is what a method of one statement looks like too: such a path is what it was
                if: Walk\\state_block_slot_to_int\\plain(state base (cast: (@@) base\\storage)) = 0 && Walk\\state_block_slot_to_int\\signed(state base (cast: (@@) base\\storage)) = 0
                    return: 0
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
open(p,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t); print('walk.lm2 4')
