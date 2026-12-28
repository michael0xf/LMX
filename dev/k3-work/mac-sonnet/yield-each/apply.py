#!/usr/bin/env python3
# `yield` in the body of `each:`, and references across a `yield` (mac-sonnet, 28 December 2026; fable_pc's choice B): `python3 -I apply.py KERNELFOLDER`.
# Over 229 (96304a03b).
import sys, pathlib, shutil, re
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == count, (name, old[:120], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# THE REFERENCES OF A SUSPENDED ACTIVATION: one Structure of cells on its link, its fifth cell, made once for an occurrence
lay('turn.lm2', r"""                hung :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, 4U)""", r"""                hung :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, 5U)""")
lay('turn.lm2', r"""                hung_cells[3] := (cast: (@) lexical)
""", r"""                hung_cells[3] := (cast: (@) lexical)
                hung_cells[4] := 0
""")
lay('turn.lm2', r"""        item_now_body_status:
""", r"""        occurrence_size_to_ref_lmx:
            occurrence :@KernelLmx
            count :size_t
            return: @KernelLmx
            # the Structure of the references of the suspended activation of the occurrence, what the collector must see (its Arrays and pointers; LMX_semantics 10.4;
            # fable_pc, 28 December): `count` cells on its link, made once and taken again by the later activations. The compiled method empties a cell as it takes the value
            # back. 0 where there is no link or memory is short
            places:
                link :@KernelLmx Turn\occurrence_to_ref_lmx\linked(occurrence)
                if: link = 0
                    return: 0
                cells :@@ (cast: (@@) link\storage)
                kept :@KernelLmx (cast: (@KernelLmx) cells[4])
                if: kept != 0 && length(kept) >= count
                    return: kept
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: arena = 0
                    return: 0
                made :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, count)
                if: made = 0
                    return: 0
                held :@@ (cast: (@@) made\storage)
                at :size_t 0U
                while: at < count
                    held[at] := 0
                    at := at + 1U
                cells[4] := (cast: (@) made)
                return: made
        ---
        item_now_body_status:
""")

# THE TRANSLATOR: the flags of the loops carry their kind in two bits: 0 `lm_f` (int), 1 `lm_u` (int), 2 `lm_s` (the Array of an `each:`, a reference), 3 `lm_e` (size_t)
lay('walk.lm2', r"""Walk\state_size_to_int_loop_mark\opened(state count_serial + count_serial) != 0""", r"""Walk\state_size_to_int_loop_mark\opened(state count_serial * 4U) != 0""")
lay('walk.lm2', r"""Walk\state_size_to_int_loop_mark\opened(state loop_serial + loop_serial + 1U) != 0""", r"""Walk\state_size_to_int_loop_mark\opened(state loop_serial * 4U + 1U) != 0""")
# the writer of `each:` opens its two places over the body
lay('walk.lm2', r"""                redone_each :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state slot body 2U depth + 4U text)
                if: redone_each != 0
                    return: redone_each
                at :size_t 2U
                while: at < length(body)
                    state\list := body
                    state\index := at
                    written_line :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                    if: written_line != 0
                        return: written_line
                    at := at + 1U
""", r"""                redone_each :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state slot body 2U depth + 4U text)
                if: redone_each != 0
                    return: redone_each
                each_marked :size_t state\loop_mark_count
                if: Walk\state_size_to_int_loop_mark\opened(state serial * 4U + 2U) != 0 || Walk\state_size_to_int_loop_mark\opened(state serial * 4U + 3U) != 0
                    return: 2
                at :size_t 2U
                while: at < length(body)
                    state\list := body
                    state\index := at
                    written_line :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                    if: written_line != 0
                        return: written_line
                    at := at + 1U
                state\loop_mark_count := each_marked
""")
# the flags of the loops are counted from the method's own text, with no ceiling (fable_pc, 28 December): the reserve of yield-words is that count, and the stack of
# open flags grows
lay('walk.lm2', r"""                # one size for every `yield` of the method: the flags of its loops follow the places (at most 32, loop_marks), and a size by the loops open at each `yield` would make
                # the words anew at each resumption of a method whose `yield` stand at other depths of loops
                reserve :size_t 0U
                if: Walk\state_list_word_to_int_yield\holds(state state\method "for") != 0 || Walk\state_list_word_to_int_yield\holds(state state\method "until") != 0
                    reserve := 32U
""", r"""                # one size for every `yield` of the method: the flags of its loops follow the places, as many as its loops can keep (counted from the text, so that the first `yield` knows it),
                # and a size by the loops open at each `yield` would make the words anew at each resumption of a method whose `yield` stand at other depths of loops
                reserve :size_t Walk\state_list_to_size_t_yield\marks(state state\method)
""")
lay('layout.lm2', r"""            loop_marks :@size_t, loop_mark_methods :@@, loop_mark_count :size_t
""", r"""            loop_marks :@size_t, loop_mark_methods :@@, loop_mark_count :size_t, loop_mark_room :size_t
""")
lay('walk.lm2', r"""            opened:
                if: state\loop_marks = 0
                    state\loop_marks := (cast: (@size_t) Memory\count_size\allocate(32U sizeof(size_t)))
                    state\loop_mark_methods := (cast: (@@) Memory\count_size\allocate(32U sizeof(@)))
                if: state\loop_marks = 0 || state\loop_mark_methods = 0
                    return: 2
                if: state\loop_mark_count < 32U
                    state\loop_marks[state\loop_mark_count] := flag
                    state\loop_mark_methods[state\loop_mark_count] := (cast: (@) state\method)
                    state\loop_mark_count := state\loop_mark_count + 1U
                return: 0
""", r"""            opened:
                if: state\loop_mark_count >= state\loop_mark_room
                    # no ceiling on the loops one inside another: the stack of flags doubles
                    room :size_t state\loop_mark_room * 2U
                    if: room = 0U
                        room := 32U
                    marks :@size_t (cast: (@size_t) Memory\count_size\allocate(room sizeof(size_t)))
                    methods :@@ (cast: (@@) Memory\count_size\allocate(room sizeof(@)))
                    if: marks = 0 || methods = 0
                        return: 2
                    at :size_t 0U
                    while: at < state\loop_mark_count
                        marks[at] := state\loop_marks[at]
                        methods[at] := state\loop_mark_methods[at]
                        at := at + 1U
                    if: state\loop_marks != 0
                        Memory\address\free(state\loop_marks)
                        Memory\address\free(state\loop_mark_methods)
                    state\loop_marks := marks
                    state\loop_mark_methods := methods
                    state\loop_mark_room := room
                state\loop_marks[state\loop_mark_count] := flag
                state\loop_mark_methods[state\loop_mark_count] := (cast: (@) state\method)
                state\loop_mark_count := state\loop_mark_count + 1U
                return: 0
""")
lay('walk.lm2', r"""        state_size_to_int_loop_mark:
""", r"""        state_list_to_size_t_yield:
            state :@WalkState
            list :@KernelLmx
            return: size_t
            # the flags that the loops written in the list, and inside it, can keep across a `yield`: one for a `for:` and an `until:`, two for an `each:` (its Array and its round)
            marks:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                number :size_t 0U
                at :size_t 0U
                while: at < length(list)
                    field :int Printer\arena_place\field(arena cells + at)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: field = Printer\field\frame && name != 0
                        if: Printer\arena_name_word\equals(arena name "for") != 0 || Printer\arena_name_word\equals(arena name "until") != 0
                            number := number + 1U
                        if: Printer\arena_name_word\equals(arena name "each") != 0
                            number := number + 2U
                    if: (field = Printer\field\frame || field = Printer\field\group) && cells[at] != 0
                        number := number + Walk\state_list_to_size_t_yield\marks(state (cast: (@KernelLmx) cells[at]))
                    at := at + 1U
                return: number
        ---
        state_size_to_int_loop_mark:
""")
# `each:` is refused no more, in the writer and in the question the interpreter asks
lay('walk.lm2', r"""                        if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && head != 0 && Printer\arena_name_word\equals(arena head "each") != 0
                            return: "A `yield` in the body of `each:` is not written yet."
""", '')
lay('walk.lm2', r"""                    if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && head != 0 && Printer\arena_name_word\equals(arena head "each") != 0
                        return: Walk\state_form_to_int\note(state "yield_loop" "A `yield` in the body of `each:` is not written yet.")
""", '')
# an Array and a pointer are kept by their reference, in the question the interpreter asks
lay('walk.lm2', r"""                        if: shape != 0 || hit != 1 || met\unknown != 0 || met\type = 0 || Types\arena_type_to_int\scalar(arena met\type) = 0
                            said := "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet."
""", r"""                        if: hit != 1 || met\unknown != 0 || met\type = 0 || (Walk\state_type_to_int_yield\reference(state met\type) = 0 && (shape != 0 || Types\arena_type_to_int\scalar(arena met\type) = 0))
                            said := "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet."
""")

# THE WRITER: a scalar place into its words as before; a reference into its cell of the Structure
p = K / 'walk.lm2'
s = p.read_text(encoding='utf-8')

def once(s, old, new):
    assert s.count(old) == 1, (old[:120], s.count(old))
    return s.replace(old, new)

s = once(s, r"""                back :@LowerText LowerOut\to_ref_text\new()
                if: back = 0
                    Memory\address\free(found)
                    return: 2
""", r"""                back :@LowerText LowerOut\to_ref_text\new()
                saves :@LowerText LowerOut\to_ref_text\new()
                loads :@LowerText LowerOut\to_ref_text\new()
                if: back = 0 || saves = 0 || loads = 0
                    Memory\address\free(found)
                    return: 2
""")
s = once(s, r"""                        if: shape != 0 || hit != 1 || met\unknown != 0 || met\type = 0 || Types\arena_type_to_int\scalar(arena met\type) = 0
                            outcome := Walk\state_form_to_int\note(state "yield_reference" "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet.")
                            break
""", r"""                        reference :int Walk\state_type_to_int_yield\reference(state met\type)
                        if: hit != 1 || met\unknown != 0 || met\type = 0 || (reference = 0 && (shape != 0 || Types\arena_type_to_int\scalar(arena met\type) = 0))
                            outcome := Walk\state_form_to_int\note(state "yield_reference" "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet.")
                            break
""")
# the words of a scalar: from the comment to the end of the place's turn
a = s.index("                        # lm_y<the yield>_<the place> :@T (cast: (@T) (lm_yw + <its word>U)), and the value through it\n")
b = s.index("                    each := each + 1U\n", a)
words = s[a:b]
words = ''.join('    ' + line if line.strip() else line for line in words.splitlines(True))
cell = r"""                        if: reference != 0
                            # the cell holds the Array itself or the pointer; taken back, it holds nothing
                            LowerOut\text_count_to_int\spaces(saves indent)
                            # the name of the place, not the cell it was first met in, which may be `name[i]`; a pointer as a value would be its target
                            if: LowerOut\text_word_to_int\add(saves "lm_yp[") != 0 || LowerOut\text_number_to_int\write(saves each) != 0 || LowerOut\text_word_to_int\add(saves "U] := (cast: (@) ") != 0 || LowerOut\text_lmx_to_int\add(saves state\wanted) != 0 || LowerOut\text_word_to_int\add(saves ")\n") != 0
                                outcome := 2
                                break
                            LowerOut\text_count_to_int\spaces(loads indent)
                            if: LowerOut\text_lmx_to_int\add(loads state\wanted) != 0 || LowerOut\text_word_to_int\add(loads " := (cast: (") != 0
                                outcome := 2
                                break
                            if: reference = 1
                                if: LowerOut\text_word_to_int\add(loads "@KernelLmx") != 0
                                    outcome := 2
                            if: reference = 2
                                WalkText\arena_type_text_to_int\spelled(arena met\type loads)
                            if: LowerOut\text_word_to_int\add(loads ") lm_yp[") != 0 || LowerOut\text_number_to_int\write(loads each) != 0 || LowerOut\text_word_to_int\add(loads "U])\n") != 0
                                outcome := 2
                            LowerOut\text_count_to_int\spaces(loads indent)
                            if: LowerOut\text_word_to_int\add(loads "lm_yp[") != 0 || LowerOut\text_number_to_int\write(loads each) != 0 || LowerOut\text_word_to_int\add(loads "U] := 0\n") != 0
                                outcome := 2
                        else:
"""
s = s[:a] + cell + words + s[b:]
# the flags: an Array of an `each:` into its cell
s = once(s, r"""                        outcome := Walk\state_size_size_size_size_indent_text_to_int_loop_mark\kept(state number taken flag count indent text back)
""", r"""                        if: flag % 4U = 2U
                            outcome := Walk\state_size_size_indent_text_to_int_yield\source(state count + taken flag / 4U indent saves loads)
                        else:
                            outcome := Walk\state_size_size_size_size_indent_text_to_int_loop_mark\kept(state number taken flag count indent text back)
""")
# the cells are reached where a reference stands at this `yield`
s = once(s, r"""                if: outcome != 0
                    LowerOut\text_to_int\release(back)
                    return: outcome
""", r"""                if: outcome = 0 && saves\used != 0U
                    outcome := Walk\state_size_indent_text_to_int_yield\reached(state count + reserve indent text)
                    if: outcome = 0
                        outcome := Walk\state_size_indent_text_to_int_yield\reached(state count + reserve indent back)
                    if: outcome = 0 && (LowerOut\text_bytes_count_to_int\add(text saves\bytes saves\used) != 0 || LowerOut\text_bytes_count_to_int\add(back loads\bytes loads\used) != 0)
                        outcome := 2
                LowerOut\text_to_int\release(saves)
                LowerOut\text_to_int\release(loads)
                if: outcome != 0
                    LowerOut\text_to_int\release(back)
                    return: outcome
""")
# the flag of `each:` is size_t; the kinds by two bits
s = once(s, r"""                name :@char "lm_f"
                if: flag % 2U = 1U
                    name := "lm_u"
""", r"""                name :@char "lm_f"
                held :@char "int"
                if: flag % 4U = 1U
                    name := "lm_u"
                if: flag % 4U = 3U
                    name := "lm_e"
                    held := "size_t"
""")
old_int_1 = r"""LowerOut\text_word_to_int\add(text " :@int (cast: (@int) (lm_yw + ") != 0"""
new_int_1 = r"""LowerOut\text_word_to_int\add(text " :@") != 0 || LowerOut\text_word_to_int\add(text held) != 0 || LowerOut\text_word_to_int\add(text " (cast: (@") != 0 || LowerOut\text_word_to_int\add(text held) != 0 || LowerOut\text_word_to_int\add(text ") (lm_yw + ") != 0"""
s = once(s, old_int_1, new_int_1)
old_int_2 = r"""LowerOut\text_word_to_int\add(back " :@int (cast: (@int) (lm_yw + ") != 0"""
new_int_2 = r"""LowerOut\text_word_to_int\add(back " :@") != 0 || LowerOut\text_word_to_int\add(back held) != 0 || LowerOut\text_word_to_int\add(back " (cast: (@") != 0 || LowerOut\text_word_to_int\add(back held) != 0 || LowerOut\text_word_to_int\add(back ") (lm_yw + ") != 0"""
s = once(s, old_int_2, new_int_2)
s = once(s, r"""LowerOut\text_number_to_int\write(text flag / 2U)""", r"""LowerOut\text_number_to_int\write(text flag / 4U)""")
s = once(s, r"""LowerOut\text_number_to_int\write(back flag / 2U)""", r"""LowerOut\text_number_to_int\write(back flag / 4U)""")
s = once(s, r"""        state_stage_to_ref_char_yield:
            state :@WalkState
""", r"""        state_type_to_int_yield:
            state :@WalkState
            type :@KernelLmx
            return: int
            # how a place of the TYPE is kept across a `yield`: 1 an Array, 2 a pointer (`@`, `@T`, `lmx`, `bigint`), each by its reference; 0 else, a scalar in its words or none
            reference:
                if: type = 0 || type\storage = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                if: fields\family = Types\arena_to_ref_lmx\characters(state\arena)
                    return: 1
                if: fields\family = Types\arena_to_ref_lmx\pointer(state\arena)
                    return: 2
                return: 0
        ---
        state_size_size_indent_text_to_int_yield:
            state :@WalkState
            slot :size_t
            serial :size_t
            indent :size_t
            saves :@LowerText
            loads :@LowerText
            return: int
            # the source Array of the `each:` numbered `serial`, into the cell `slot` and back; 0 or 2
            source:
                LowerOut\text_count_to_int\spaces(saves indent)
                if: LowerOut\text_word_to_int\add(saves "lm_yp[") != 0 || LowerOut\text_number_to_int\write(saves slot) != 0 || LowerOut\text_word_to_int\add(saves "U] := (cast: (@) lm_s") != 0 || LowerOut\text_number_to_int\write(saves serial) != 0 || LowerOut\text_word_to_int\add(saves ")\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(loads indent)
                if: LowerOut\text_word_to_int\add(loads "lm_s") != 0 || LowerOut\text_number_to_int\write(loads serial) != 0 || LowerOut\text_word_to_int\add(loads " := (cast: (@KernelLmx) lm_yp[") != 0 || LowerOut\text_number_to_int\write(loads slot) != 0 || LowerOut\text_word_to_int\add(loads "U])\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(loads indent)
                if: LowerOut\text_word_to_int\add(loads "lm_yp[") != 0 || LowerOut\text_number_to_int\write(loads slot) != 0 || LowerOut\text_word_to_int\add(loads "U] := 0\n") != 0
                    return: 2
                return: 0
        ---
        state_size_indent_text_to_int_yield:
            state :@WalkState
            count :size_t
            indent :size_t
            text :@LowerText
            return: int
            # lm_yp, the cells of the references of the activation; 0 or 2
            reached:
                made :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Turn" "occurrence_size_to_ref_lmx" "places")
                if: made = 0
                    return: Walk\state_form_to_int\note(state "yield: the tree has no Turn\\occurrence_size_to_ref_lmx" 0)
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_yq := ") != 0
                    return: 2
                kept :@KernelLmx state\callee
                state\callee := made
                written :int Walk\state_slot_text_to_int\named_path(state 0 text)
                state\callee := kept
                if: written != 0
                    return: written
                if: LowerOut\text_word_to_int\add(text "(lm_yn, ") != 0 || LowerOut\text_number_to_int\write(text count) != 0 || LowerOut\text_word_to_int\add(text "U)\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "if: lm_yq = 0\n") != 0
                    return: 2
                failing :int Walk\state_failing_text_to_int\opened(state indent + 4U text)
                if: failing = 0 && LowerOut\text_word_to_int\add(text "\"yield: the references of the activation are not kept: memory is short\\n\"") != 0
                    failing := 2
                if: failing = 0
                    failing := Walk\state_failing_text_to_int\closed(state indent + 4U text)
                if: failing != 0
                    return: failing
                LowerOut\text_count_to_int\spaces(text indent)
                return: LowerOut\text_word_to_int\add(text "lm_yp := (cast: (@@) lm_yq\\storage)\n")
        ---
        state_stage_to_ref_char_yield:
            state :@WalkState
""")
# the head of a method declares the cells only where its body keeps a reference
s = once(s, r"""                        if: met = 0
                            resumed :@KernelLmx""", r"""                        if: met = 0
                            references :int 0
                            seen :size_t 0U
                            while: seen + 6U <= body\used
                                if: Memory\left_right_count\compare(body\bytes + seen "lm_yp[" 6U) = 0
                                    references := 1
                                    break
                                seen := seen + 1U
                            if: references != 0 && LowerOut\text_word_to_int\add(text "    lm_yp :@@ 0\n    lm_yq :@KernelLmx 0\n") != 0
                                return: 2
                            resumed :@KernelLmx""")
# the new module is one a program may call
a = s.index('size_t_to_ref_char_group:')
m = re.compile(r'                if: at = (\d+)U\n                    return: "[^\n]*"\n(?=                return: 0\n)').search(s, a)
s = s[:m.end()] + '                if: at = %dU\n                    return: "Turn\\\\occurrence_size_to_ref_lmx"\n' % (int(m.group(1)) + 1) + s[m.end():]
p.write_text(s, encoding='utf-8', newline='\n')

# THE INTERPRETER: the Array an `each:` goes over and its round are places of the activation (records the collector traces), so a `yield` in the body keeps them;
# the walk goes on into the round it was suspended in, its element not loaded again. A block entered on the way back has its level already
lay('interpreter.lm2', r'''        # a new place of the activation, declared by the cell at slot, in the block that runs:''', r'''        state_slot_name_to_ref_ref:
            state :@InterpreterState
            slot :@@
            name :@KernelLmx
            return: @@
            # the place of the activation that the cell at slot declared under the name, 0 where there is none
            held:
                frame :@InterpreterFrame state\frame
                old :@@ (cast: (@@) frame\places\storage)
                at :size_t 0U
                while: at < frame\used
                    if: frame\declarers[at] = (cast: (@) slot) && Names\arena_slot\lookup(state\arena old + at) = name
                        return: old + at
                    at := at + 1U
                return: 0
        ---
        # a new place of the activation, declared by the cell at slot, in the block that runs:''')
p2 = K / 'interpreter.lm2'
s = p2.read_text(encoding='utf-8')
a = s.index("                source :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state cells + 1U)\n                # an Array that a root or an outer level declares")
b = s.index("            looped:\n", a)
old = s[a:b]
mid = old[old.index("                # an Array that a root or an outer level declares"):old.index("                each_kind :@KernelLmx")]
mid = ''.join('    ' + l + '\n' if l else l for l in mid.split('\n')[:-1])
new = r'''                # on the way to the statement that a suspended activation goes on after, the source and the round are those kept among its places
                resumed :int (cast: (int) (state\seek_list != 0))
                of_name :@KernelLmx Names\arena_bytes_count\intern(arena "each:of" 7U)
                at_name :@KernelLmx Names\arena_bytes_count\intern(arena "each:at" 7U)
                if: of_name = 0 || at_name = 0
                    return: Interpreter\flows\memory
                source :@byte 0
                kept_of :@@ 0
                kept_at :@@ 0
                if: resumed != 0
                    kept_of := Interpreter\state_slot_name_to_ref_ref\held(state cells of_name)
                    kept_at := Interpreter\state_slot_name_to_ref_ref\held(state cells + 1U at_name)
                    if: kept_of = 0 || kept_at = 0
                        return: Interpreter\state_rule_to_int\refuse(state "the statement that a suspended activation goes on after is not found")
                    source := (cast: (@byte) ((cast: (@@) kept_of@))@)
                else:
                    source := Interpreter\state_slot_to_ref_byte\arrayed(state cells + 1U)
''' + mid + r'''                each_kind :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(source))
                if: each_kind = 0
                    return: Interpreter\state_rule_to_int\refuse(state "an each: over what is no Array of a system TYPE or of pointers is not interpreted yet")
                items :@KernelLmx (cast: (@KernelLmx) source)
                flow :int Interpreter\flows\next
                at :size_t 0U
                part_from :size_t 2U
                if: resumed != 0
                    at := ((cast: (@size_t) kept_at@))@
                    if: state\seek_list = holder
                        part_from := state\seek_at + 1U
                        state\seek_list := 0
                    else:
                        leading :@KernelLmx state\seek_list
                        while: leading != 0 && leading\parent != holder
                            leading := leading\parent
                        if: leading = 0
                            state\seek_list := 0
                            return: Interpreter\state_rule_to_int\refuse(state "the statement that a suspended activation goes on after is not found")
                        part_from := Records\arena_list_child_to_size_t\position(arena holder leading)
                else:
                    flow := Interpreter\state_frame_to_int\entered_block(state)
                    if: flow != Interpreter\flows\next
                        return: flow
                    over :@@ RuntimeRecords\arena_value_to_ref_ref\make(arena (cast: (@) source))
                    counted :@size_t RuntimeRecords\arena_value_to_ref_size_t\make(arena 0U)
                    if: over = 0 || counted = 0
                        return: Interpreter\flows\memory
                    flow := Interpreter\state_slot_name_record_to_int\declare(state cells of_name (cast: (@byte) over))
                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_slot_name_record_to_int\declare(state cells + 1U at_name (cast: (@byte) counted))
                    if: flow != Interpreter\flows\next
                        return: flow
                    kept_at := Interpreter\state_slot_name_to_ref_ref\held(state cells + 1U at_name)
                    if: kept_at = 0
                        return: Interpreter\flows\memory
                # the statements of the body are cells of the `each:` itself: a `yield` among them stands in that list
                kept_running :@KernelLmx state\running_block
                state\running_block := holder
                back :int resumed
                while: flow = Interpreter\flows\next && at < length(items)
                    ((cast: (@size_t) kept_at@))@ := at
                    if: back = 0
                        flow := Interpreter\state_slot_to_int\statement(state element_at)
                        if: flow != Interpreter\flows\next
                            break
                        standing :@@ Interpreter\state_name_to_ref_ref\visible(state named_item)
                        if: standing = 0
                            flow := Interpreter\state_rule_to_int\refuse(state "an each: of this form is not interpreted yet")
                            break
                        base :@byte (cast: (@byte) items\storage)
                        flow := Interpreter\state_type_record_value_to_int\loaded(state each_kind base + at * Types\item\bytes(each_kind) state\answer)
                        if: flow != Interpreter\flows\next
                            break
                        record :@byte (cast: (@byte) standing@)
                        flow := Interpreter\state_type_record_value_to_int\stored(state Records\value\type_of(record) record state\answer)
                        if: flow != Interpreter\flows\next
                            break
                        Interpreter\state_from_found_to_int\written(state state\frame standing)
                    part :size_t 2U
                    if: back != 0
                        part := part_from
                        back := 0
                    while: flow = Interpreter\flows\next && part < length(holder)
                        flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\statement(state cells + part) named_loop 1)
                        part := part + 1U
                        if: flow = Interpreter\flows\redone
                            flow := Interpreter\flows\next
                            part := 2U
                    if: flow = Interpreter\flows\broken
                        flow := Interpreter\flows\next
                        break
                    if: flow = Interpreter\flows\continued
                        flow := Interpreter\flows\next
                    if: flow = Interpreter\flows\next
                        at := at + 1U
                state\running_block := kept_running
                # the places of a block that the activation is suspended in stay with it
                if: flow = Interpreter\flows\yielded
                    return: flow
                left :int Interpreter\state_frame_to_int\left_block(state)
                if: flow = Interpreter\flows\next
                    return: left
                return: flow
'''
s = s[:a] + new + s[b:]
p2.write_text(s, encoding='utf-8', newline='\n')
# a `for:` entered on the way back has its level already
lay('interpreter.lm2', r'''                step :@@ Interpreter\arena_slot_to_ref_ref\alone(arena cells + 2U)
                Interpreter\state_frame_to_int\entered_block(state)
''', r'''                step :@@ Interpreter\arena_slot_to_ref_ref\alone(arena cells + 2U)
                if: state\seek_list = 0
                    Interpreter\state_frame_to_int\entered_block(state)
''')
# and the loop that a `yield` leaves keeps its level: the places of a block that the activation is suspended in stay with it
lay('interpreter.lm2', r'''                        flow := Interpreter\state_slot_to_int\statement(state step)
                Interpreter\state_frame_to_int\left_block(state)
''', r'''                        flow := Interpreter\state_slot_to_int\statement(state step)
                if: flow != Interpreter\flows\yielded
                    Interpreter\state_frame_to_int\left_block(state)
''')
print('yield in each laid')

# the tests and programs of this share, beside the kernel
here = pathlib.Path(__file__).resolve().parent
for part in ('tests', 'programs'):
    for f in sorted((here / 'kernel-3' / part).glob('*.lm2')):
        shutil.copyfile(f, K.parent / part / f.name)
print('yield-each laid')
