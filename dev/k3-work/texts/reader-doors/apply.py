# apply.py KERNELFOLDER: three faults of the reader found by cloud-opus-3 with broken texts, and the memory check of an Array input found by cloud-sonnet-3 (over 222; stands alone, or after ../array-forms). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# `[*][]`: a square operation is no field of the list below, so the [ glued to it has nothing to index (LMX_grammar :1054: a square operation is separated from both operands or adjoins the one after it)
edit('reader.lm2',[(r"""                # list is reopened as that index, and not closed here (state_list_to_int\reopen)
                if: list\modifier = 0 && (state\text[at] = ')'""",r"""                # list is reopened as that index, and not closed here (state_list_to_int\reopen)
                if: list\square = 1 && state\text[at] = ']' && at + 1U < stop && state\text[at + 1U] = '['
                    return: Reader\state_code_at_message\refuse(state 207 at + 1U "an expression that the rules of the operations refuse")
                if: list\modifier = 0 && (state\text[at] = ')'"""),
# `.` at the end of the text: the byte after the dots is asked for only where the text has it
(r"""                if: (state\text[first] = '=' || state\text[first] = '*') && first + 2U < stop && state\text[first + 1U]""",r"""                if: first + 2U < stop && (state\text[first] = '=' || state\text[first] = '*') && state\text[first + 1U]""")])
# a long path: from eight positions on the Structure of the path has room for twice as many, and the next steps go into it
edit('layout.lm2',[(r"""            # 1 in the level of `linear(...)`: its operators compare""",r"""            # the path that grows last, and the positions it has room for: more than its length says where it is long
            grown :@KernelLmx, grown_room :size_t
            # 1 in the level of `linear(...)`: its operators compare""")])
edit('operations.lm2',[(r"""                list\part := 0U
                return: list
""",r"""                list\part := 0U
                list\grown := 0
                list\grown_room := 0U
                return: list
"""),
(r"""            # operand waits at the new position. Paths are short, and the one it replaces is left to the arena
            extend:
                path :@KernelLmx (cast: (@KernelLmx) list\last)
                count :size_t length(path)
                grown :@KernelLmx Operations\list_name_count_to_ref_lmx\make(list list\step count + 1U)
                if: grown = 0
                    return: -1
""",r"""            # operand waits at the new position; the one it replaces is left to the arena. A text from outside may hold a path of any length: a long one gets room for twice its
            # positions, and grows in place while the room lasts
            extend:
                path :@KernelLmx (cast: (@KernelLmx) list\last)
                count :size_t length(path)
                if: path = list\grown && count < list\grown_room
                    held :@@ (cast: (@@) path\storage)
                    held[count] := 0
                    path\length := count + 1U
                    list\last := 0
                    list\waiting := path
                    list\slot := count
                    return: 0
                room :size_t count + 1U
                if: count >= 8U
                    room := count * 2U
                grown :@KernelLmx Operations\list_name_count_to_ref_lmx\make(list list\step room)
                if: grown = 0
                    return: -1
                grown\length := count + 1U
                list\grown := grown
                list\grown_room := room
""")])
# A METHOD THAT GIVES A COMPILED PROGRAM A PLACE OF THE ARENA ENDS THE PROGRAM BY WORDS WHERE THE ARENA GIVES NONE: the program has no way to go on, and nobody at the call asked (the copy of an
# Array input was then read at address 0). `copy` and `merge` do so already (Arrays copied_source_to_ref_lmx); the interpreter, which can refuse, asks the maker under it
edit('arrays.lm2',[(r"""            copied:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: arena = 0 || source = 0
                    return: 0
                return: Arrays\arena_description_parent_count_source\create(arena Records\value\type_of((cast: (@byte) source)) 0 length(source) source\storage)
""",r"""            copied:
                return: Arrays\duplicate_source_to_ref_lmx\made(source)
"""),
(r"""        # a new Array of the description of source with its elements: the value of a group assignment held before the first store (html #group-assign); 0 where memory is short
""",r"""        # a new Array of the description of source with its elements: the value of a group assignment held before the first store (html #group-assign); 0 where source is 0.
        # The compiled program calls it and cannot go on without the place: where memory is short it ends here, by words
"""),
(r"""                if: arena = 0 || source = 0
                    return: 0
                return: Arrays\arena_description_parent_count_source\create(arena Records\value\type_of((cast: (@byte) source)) 0 length(source) source\storage)
        ---
        # a new Structure of the shape""",r"""                if: arena = 0 || source = 0
                    return: 0
                made :@KernelLmx Arrays\arena_description_parent_count_source\create(arena Records\value\type_of((cast: (@byte) source)) 0 length(source) source\storage)
                if: made = 0
                    Platform\no_local_memory\end()
                return: made
        ---
        # a new Structure of the shape"""),
(r"""                return: Arrays\duplicate_fields_owner_to_ref_lmx\made(source, source)
""",r"""                made :@KernelLmx Arrays\duplicate_fields_owner_to_ref_lmx\made(source, source)
                if: made = 0 && source != 0
                    Platform\no_local_memory\end()
                return: made
"""),
(r"""                    axes :@KernelLmx Graph\arena_parent_count\create(arena 0 rank)
                    if: axes = 0
                        return: 0
                    cells :@@ (cast: (@@) axes\storage)
                    at :size_t 0U
""",r"""                    axes :@KernelLmx Graph\arena_parent_count\create(arena 0 rank)
                    if: axes = 0
                        Platform\no_local_memory\end()
                    cells :@@ (cast: (@@) axes\storage)
                    at :size_t 0U
""")])
edit('interpreter.lm2',[(r"""held_fields :@KernelLmx Arrays\duplicate_fields_to_ref_lmx\made(whole_from)""",r"""held_fields :@KernelLmx Arrays\duplicate_fields_owner_to_ref_lmx\made(whole_from, whole_from)""")])
