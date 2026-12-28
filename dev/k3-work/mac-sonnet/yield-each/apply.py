#!/usr/bin/env python3
# `yield` in the body of `each:` (mac-sonnet, 28 December 2026; the form of fable_pc, SUSPENSION-20261226): `python3 -I apply.py KERNELFOLDER`. Over join229.
import sys, pathlib
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == count, (name, old[:120], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# THE PLACES OF A SUSPENDED ACTIVATION: one Structure of records on its link, its fifth cell, made once for an activation and held with it
lay('turn.lm2', r'''                hung :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, 4U)''', r'''                hung :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, 5U)''')
lay('turn.lm2', r'''                hung_cells[3] := (cast: (@) lexical)
''', r'''                hung_cells[3] := (cast: (@) lexical)
                hung_cells[4] := 0
''')
lay('turn.lm2', r'''        item_now_body_status:
''', r'''        occurrence_size_char_to_ref_lmx:
            occurrence :@KernelLmx
            count :size_t
            kinds :@char
            return: @KernelLmx
            # the places of the suspended activation of the occurrence (LMX_semantics 10.4; fable_pc, 27 December: the form the interpreter keeps): a Structure of `count` cells.
            # A kind `a` is a reference, its cell holds the Array itself; any other is the offset from '0' of a system TYPE, its cell holds a `{type value}` record of it. Made
            # once; 0 where there is no link or memory is short
            places:
                link :@KernelLmx Turn\occurrence_to_ref_lmx\linked(occurrence)
                if: link = 0
                    return: 0
                cells :@@ (cast: (@@) link\storage)
                kept :@KernelLmx (cast: (@KernelLmx) cells[4])
                # without kinds, on the way back: the records as they were left
                if: kinds = 0
                    return: kept
                # word 3 of the Array: the kinds the records were made for. Another `yield` of the method may see other places
                words :@size_t (cast: (@size_t) (cast: (@KernelLmx) cells[1])\storage)
                if: kept != 0 && length(kept) = count && words[3] = (cast: (size_t) (cast: (uintptr_t) kinds))
                    return: kept
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(arena)
                if: arena = 0 || canonical = 0
                    return: 0
                made :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, count)
                if: made = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
                held :@@ (cast: (@@) made\storage)
                at :size_t 0U
                while: at < count
                    held[at] := 0
                    if: kinds[at] != 'a'
                        description :@KernelLmx Types\system_types_offset\description(roots\types (cast: (size_t) (kinds[at] - '0')))
                        held[at] := (cast: (@) Records\arena_description_source\write(arena description 0))
                        if: held[at] = 0
                            return: 0
                    at := at + 1U
                cells[4] := (cast: (@) made)
                words[3] := (cast: (size_t) (cast: (uintptr_t) kinds))
                return: made
        ---
        item_now_body_status:
''')

# THE TRANSLATOR: the flags of the loops carry their kind in two bits now: 0 `lm_f` (int), 1 `lm_u` (int), 2 `lm_s` (the Array of an `each:`), 3 `lm_e` (size_t)
lay('walk.lm2', r'''Walk\state_size_to_int_loop_mark\opened(state count_serial + count_serial) != 0''', r'''Walk\state_size_to_int_loop_mark\opened(state count_serial * 4U) != 0''')
lay('walk.lm2', r'''Walk\state_size_to_int_loop_mark\opened(state loop_serial + loop_serial + 1U) != 0''', r'''Walk\state_size_to_int_loop_mark\opened(state loop_serial * 4U + 1U) != 0''')
# the writer of `each:` opens its two places over the body
lay('walk.lm2', r'''                redone_each :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state slot body 2U depth + 4U text)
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
''', r'''                redone_each :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state slot body 2U depth + 4U text)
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
''')
# `each:` is refused no more, in the writer and in the question the interpreter asks
lay('walk.lm2', r'''                        if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && head != 0 && Printer\arena_name_word\equals(arena head "each") != 0
                            return: "A `yield` in the body of `each:` is not written yet."
''', '')
lay('walk.lm2', r'''                    if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && head != 0 && Printer\arena_name_word\equals(arena head "each") != 0
                        return: Walk\state_form_to_int\note(state "yield_loop" "A `yield` in the body of `each:` is not written yet.")
''', '')
# a place that is an Array is kept by its reference
lay('walk.lm2', r'''                        if: shape != 0 || hit != 1 || met\unknown != 0 || met\type = 0 || Types\arena_type_to_int\scalar(arena met\type) = 0
                            said := "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet."
''', r'''                        if: hit != 1 || met\unknown != 0 || met\type = 0 || (Walk\state_type_to_int_yield\array(state met\type) = 0 && (shape != 0 || Types\arena_type_to_int\scalar(arena met\type) = 0))
                            said := "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet."
''')
lay('walk.lm2', r'''                        if: shape != 0 || hit != 1 || met\unknown != 0 || met\type = 0 || Types\arena_type_to_int\scalar(arena met\type) = 0
                            outcome := Walk\state_form_to_int\note(state "yield_reference" "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet.")
''', r'''                        array :int Walk\state_type_to_int_yield\array(state met\type)
                        if: hit != 1 || met\unknown != 0 || met\type = 0 || (array = 0 && (shape != 0 || Types\arena_type_to_int\scalar(arena met\type) = 0))
                            outcome := Walk\state_form_to_int\note(state "yield_reference" "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet.")
''')
lay('walk.lm2', r'''        state_size_to_int_loop_mark:
''', r'''        state_type_to_int_yield:
            state :@WalkState
            type :@KernelLmx
            return: int
            # 1 where the TYPE is that of an Array, kept by its reference
            array:
                if: type = 0 || type\storage = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                return: (cast: (int) (fields\family = Types\arena_to_ref_lmx\characters(state\arena)))
            # the offset of the system TYPE in the roots, by which a record of it is made; -1 where it is none
            offset:
                canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(state\arena)
                if: canonical = 0 || type = 0
                    return: -1
                roots :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
                at :size_t 0U
                while: at < length(roots\types) && Types\system_types_offset\description(roots\types at) != type
                    at += 1U
                if: at >= length(roots\types) || at > 40U
                    return: -1
                return: (cast: (int) at)
        ---
        state_size_to_int_loop_mark:
''')
# the statement: the words keep the number, the number gone on from and the lexical reference; the places go into the records of the link
p = K / 'walk.lm2'
s = p.read_text(encoding='utf-8')
a = s.index('                flags :int Walk\\state_size_to_int_loop_mark\\counted(state)\n')
b = s.index('                LowerOut\\text_count_to_int\\spaces(text indent)\n                LowerOut\\text_word_to_int\\add(text "if: lm_y = 0\\n")', a)
s = s[:a] + r'''                if: LowerOut\text_word_to_int\add(text "lm_yn, 4U, lm0_graph)\n") != 0
                    Memory\address\free(found)
                    return: 2
''' + s[b:]
# the places: the records of each are reached through its cell
a = s.index('                # the places seen here, each into its two words; then the same back, after the label\n')
b = s.index('                LowerOut\\text_count_to_int\\spaces(text indent)\n                LowerOut\\text_word_to_int\\add(text "lm_yw[0] := ")', a)
new_places = r'''                # the places seen here, each through its cell of the records; then the same back, after the label
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                kept_rule :@char state\rule
                back :@LowerText LowerOut\to_ref_text\new()
                saves :@LowerText LowerOut\to_ref_text\new()
                loads :@LowerText LowerOut\to_ref_text\new()
                kinds :@LowerText LowerOut\to_ref_text\new()
                if: back = 0 || saves = 0 || loads = 0 || kinds = 0
                    Memory\address\free(found)
                    return: 2
                outcome :int 0
                slots :size_t 0U
                each :size_t 0U
                while: outcome = 0 && each < count
                    cell :@@ (cast: (@@) found[each])
                    met :c.NameHit sys.c\zero(c.NameHit)
                    shape :int 0
                    state\wanted := Walk\state_slot_shape_to_ref_lmx_yield\named(state cell @shape)
                    hit :int 0
                    if: state\wanted != 0
                        hit := Walk\state_into_to_int\find(state @met)
                    if: hit != 0
                        # a place of an owner above the group of the method is reached through a hidden input, which a later caller gives anew, and may end before the activation goes on
                        if: met\place != 1 && (met\place != 2 || met\owner != state\group)
                            outcome := Walk\state_form_to_int\note(state "yield_owner" "A `yield` in a method that names a place of an owner above its group is not written yet.")
                            break
                        array :int Walk\state_type_to_int_yield\array(state met\type)
                        if: shape = 1
                            outcome := Walk\state_form_to_int\note(state "yield_address" "A `yield` in a method that takes the address of one of its places is not written yet.")
                            break
                        if: hit != 1 || met\unknown != 0 || met\type = 0 || (array = 0 && (shape != 0 || Types\arena_type_to_int\scalar(arena met\type) = 0))
                            outcome := Walk\state_form_to_int\note(state "yield_reference" "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet.")
                            break
                        # a local of a block that hides a place of the same name further out: that place lives on too, and no name reaches it here
                        if: met\place = 1 && met\owner != 0 && met\owner != state\method && met\owner\parent != 0
                            inner_list :@KernelLmx state\list
                            inner_index :size_t state\index
                            hidden :c.NameHit sys.c\zero(c.NameHit)
                            state\list := met\owner\parent
                            state\index := Records\arena_list_child_to_size_t\position(arena met\owner\parent met\owner)
                            outer_hit :int Walk\state_into_to_int\find(state @hidden)
                            state\list := inner_list
                            state\index := inner_index
                            if: outer_hit != 0 && (hidden\place = 1 || (hidden\place = 2 && hidden\owner = state\group))
                                outcome := Walk\state_form_to_int\note(state "yield_hidden" "A `yield` where a local hides a place of the same name is not written yet.")
                                break
                        if: array != 0
                            if: LowerOut\text_char_to_int\put(kinds 'a') != 0
                                outcome := 2
                            # the cell holds the Array itself; taken back, the cell holds nothing
                            LowerOut\text_count_to_int\spaces(saves indent)
                            if: LowerOut\text_word_to_int\add(saves "lm_yp[") != 0 || LowerOut\text_number_to_int\write(saves slots) != 0 || LowerOut\text_word_to_int\add(saves "U] := (cast: (@) ") != 0 || LowerOut\text_lmx_to_int\add(saves state\wanted) != 0 || LowerOut\text_word_to_int\add(saves ")\n") != 0
                                outcome := 2
                            LowerOut\text_count_to_int\spaces(loads indent)
                            if: LowerOut\text_lmx_to_int\add(loads state\wanted) != 0 || LowerOut\text_word_to_int\add(loads " := (cast: (@KernelLmx) lm_yp[") != 0 || LowerOut\text_number_to_int\write(loads slots) != 0 || LowerOut\text_word_to_int\add(loads "U])\n") != 0
                                outcome := 2
                            LowerOut\text_count_to_int\spaces(loads indent)
                            if: LowerOut\text_word_to_int\add(loads "lm_yp[") != 0 || LowerOut\text_number_to_int\write(loads slots) != 0 || LowerOut\text_word_to_int\add(loads "U] := 0\n") != 0
                                outcome := 2
                        else:
                            offset :int Walk\state_type_to_int_yield\offset(state met\type)
                            if: offset < 0 || LowerOut\text_char_to_int\put(kinds (cast: (char) ('0' + offset))) != 0
                                outcome := Walk\state_form_to_int\note(state "yield_reference" "A `yield` where a place that is no scalar of a system TYPE is seen is not written yet.")
                                break
                            state\fault_value := 0
                            outcome := Walk\state_type_size_size_indent_text_to_int_yield\through(state met\type number slots indent saves loads cell)
                        slots := slots + 1U
                    each := each + 1U
                # the flags of the loops around the statement, kept and given back as the places are
                mark_at :size_t 0U
                while: outcome = 0 && mark_at < state\loop_mark_count
                    if: (cast: (@byte) state\loop_mark_methods[mark_at]) = (cast: (@byte) state\method)
                        flag :size_t state\loop_marks[mark_at]
                        outcome := Walk\state_size_size_size_indent_text_to_int_loop_mark\kept(state number slots flag indent saves loads kinds)
                        slots := slots + 1U
                    mark_at := mark_at + 1U
                Memory\address\free(found)
                state\wanted := kept_wanted
                state\found := kept_found
                state\rule := kept_rule
                if: outcome = 0 && slots != 0U
                    outcome := Walk\state_size_indent_text_to_int_yield\reached(state slots indent kinds text)
                    if: outcome = 0
                        outcome := Walk\state_size_indent_text_to_int_yield\reached(state slots indent 0 back)
                    if: outcome = 0 && (LowerOut\text_bytes_count_to_int\add(text saves\bytes saves\used) != 0 || LowerOut\text_bytes_count_to_int\add(back loads\bytes loads\used) != 0)
                        outcome := 2
                LowerOut\text_to_int\release(saves)
                LowerOut\text_to_int\release(loads)
                LowerOut\text_to_int\release(kinds)
                if: outcome != 0
                    LowerOut\text_to_int\release(back)
                    return: outcome
'''
s = s[:a] + new_places + s[b:]
p.write_text(s, encoding='utf-8', newline='\n')
# the old writer of a kept flag goes, the new writers come
p = K / 'walk.lm2'
s = p.read_text(encoding='utf-8')
a = s.index('        state_size_size_size_size_indent_text_to_int_loop_mark:\n')
b = s.index('        state_stage_to_ref_char_yield:\n', a)
s = s[:a] + r'''        state_size_size_size_indent_text_to_int_loop_mark:
            state :@WalkState
            number :size_t
            slot :size_t
            flag :size_t
            indent :size_t
            saves :@LowerText
            loads :@LowerText
            kinds :@LowerText
            return: int
            # the flag of a loop kept in the cell `slot` of the records at the `yield` numbered `number`, and taken back; 0 or 2
            kept:
                sort :size_t flag % 4U
                name :@char "lm_f"
                if: sort = 1U
                    name := "lm_u"
                if: sort = 2U
                    name := "lm_s"
                if: sort = 3U
                    name := "lm_e"
                serial :size_t flag / 4U
                if: sort = 2U
                    if: LowerOut\text_char_to_int\put(kinds 'a') != 0
                        return: 2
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
                word :@char "int"
                if: sort = 3U
                    word := "size_t"
                type :@KernelLmx Types\arena_spelling\system(state\arena Names\arena_bytes_count\intern(state\arena word Memory\text\measure(word)))
                offset :int Walk\state_type_to_int_yield\offset(state type)
                if: offset < 0 || LowerOut\text_char_to_int\put(kinds (cast: (char) ('0' + offset))) != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(saves indent)
                if: LowerOut\text_word_to_int\add(saves "lm_h") != 0 || LowerOut\text_number_to_int\write(saves number) != 0 || LowerOut\text_char_to_int\put(saves '_') != 0 || LowerOut\text_number_to_int\write(saves slot) != 0 || LowerOut\text_word_to_int\add(saves " :@") != 0 || LowerOut\text_word_to_int\add(saves word) != 0 || LowerOut\text_word_to_int\add(saves " (cast: (@") != 0 || LowerOut\text_word_to_int\add(saves word) != 0 || LowerOut\text_word_to_int\add(saves ") lm_yp[") != 0 || LowerOut\text_number_to_int\write(saves slot) != 0 || LowerOut\text_word_to_int\add(saves "U])\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(saves indent)
                if: LowerOut\text_word_to_int\add(saves "lm_h") != 0 || LowerOut\text_number_to_int\write(saves number) != 0 || LowerOut\text_char_to_int\put(saves '_') != 0 || LowerOut\text_number_to_int\write(saves slot) != 0 || LowerOut\text_word_to_int\add(saves "@ := ") != 0 || LowerOut\text_word_to_int\add(saves name) != 0 || LowerOut\text_number_to_int\write(saves serial) != 0 || LowerOut\text_char_to_int\put(saves '\n') != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(loads indent)
                if: LowerOut\text_word_to_int\add(loads "lm_g") != 0 || LowerOut\text_number_to_int\write(loads number) != 0 || LowerOut\text_char_to_int\put(loads '_') != 0 || LowerOut\text_number_to_int\write(loads slot) != 0 || LowerOut\text_word_to_int\add(loads " :@") != 0 || LowerOut\text_word_to_int\add(loads word) != 0 || LowerOut\text_word_to_int\add(loads " (cast: (@") != 0 || LowerOut\text_word_to_int\add(loads word) != 0 || LowerOut\text_word_to_int\add(loads ") lm_yp[") != 0 || LowerOut\text_number_to_int\write(loads slot) != 0 || LowerOut\text_word_to_int\add(loads "U])\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(loads indent)
                if: LowerOut\text_word_to_int\add(loads name) != 0 || LowerOut\text_number_to_int\write(loads serial) != 0 || LowerOut\text_word_to_int\add(loads " := lm_g") != 0 || LowerOut\text_number_to_int\write(loads number) != 0 || LowerOut\text_char_to_int\put(loads '_') != 0 || LowerOut\text_number_to_int\write(loads slot) != 0 || LowerOut\text_word_to_int\add(loads "@\n") != 0
                    return: 2
                return: 0
        ---
        state_type_size_size_indent_text_to_int_yield:
            state :@WalkState
            type :@KernelLmx
            number :size_t
            slot :size_t
            indent :size_t
            saves :@LowerText
            loads :@LowerText
            cell :@@
            return: int
            # a scalar place named by the word at cell: stored through the record of the cell `slot`, and taken back
            through:
                LowerOut\text_count_to_int\spaces(saves indent)
                LowerOut\text_word_to_int\add(saves "lm_y")
                LowerOut\text_number_to_int\write(saves number)
                LowerOut\text_char_to_int\put(saves '_')
                LowerOut\text_number_to_int\write(saves slot)
                LowerOut\text_word_to_int\add(saves " :@")
                WalkText\arena_type_text_to_int\spelled(state\arena type saves)
                LowerOut\text_word_to_int\add(saves " (cast: (@")
                WalkText\arena_type_text_to_int\spelled(state\arena type saves)
                LowerOut\text_word_to_int\add(saves ") lm_yp[")
                LowerOut\text_number_to_int\write(saves slot)
                LowerOut\text_word_to_int\add(saves "U])\n")
                LowerOut\text_count_to_int\spaces(saves indent)
                LowerOut\text_word_to_int\add(saves "lm_y")
                LowerOut\text_number_to_int\write(saves number)
                LowerOut\text_char_to_int\put(saves '_')
                LowerOut\text_number_to_int\write(saves slot)
                LowerOut\text_word_to_int\add(saves "@ := ")
                outcome :int Walk\state_slot_indent_text_to_int\expression(state cell indent saves)
                LowerOut\text_char_to_int\put(saves '\n')
                if: outcome != 0
                    return: outcome
                LowerOut\text_count_to_int\spaces(loads indent)
                LowerOut\text_word_to_int\add(loads "lm_z")
                LowerOut\text_number_to_int\write(loads number)
                LowerOut\text_char_to_int\put(loads '_')
                LowerOut\text_number_to_int\write(loads slot)
                LowerOut\text_word_to_int\add(loads " :@")
                WalkText\arena_type_text_to_int\spelled(state\arena type loads)
                LowerOut\text_word_to_int\add(loads " (cast: (@")
                WalkText\arena_type_text_to_int\spelled(state\arena type loads)
                LowerOut\text_word_to_int\add(loads ") lm_yp[")
                LowerOut\text_number_to_int\write(loads slot)
                LowerOut\text_word_to_int\add(loads "U])\n")
                LowerOut\text_count_to_int\spaces(loads indent)
                outcome := Walk\state_slot_indent_text_to_int\expression(state cell indent loads)
                LowerOut\text_word_to_int\add(loads " := lm_z")
                LowerOut\text_number_to_int\write(loads number)
                LowerOut\text_char_to_int\put(loads '_')
                LowerOut\text_number_to_int\write(loads slot)
                LowerOut\text_word_to_int\add(loads "@\n")
                return: outcome
        ---
        state_size_indent_text_to_int_yield:
            state :@WalkState
            count :size_t
            indent :size_t
            kinds :@LowerText
            text :@LowerText
            return: int
            # lm_yp, the cells of the records of the activation, made at its first `yield`; 0 or 2
            reached:
                made :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Turn" "occurrence_size_char_to_ref_lmx" "places")
                if: made = 0
                    return: Walk\state_form_to_int\note(state "yield: the tree has no Turn\\occurrence_size_char_to_ref_lmx" 0)
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_yq := ") != 0
                    return: 2
                kept :@KernelLmx state\callee
                state\callee := made
                written :int Walk\state_slot_text_to_int\named_path(state 0 text)
                state\callee := kept
                if: written != 0
                    return: written
                if: LowerOut\text_word_to_int\add(text "(lm_yn, ") != 0 || LowerOut\text_number_to_int\write(text count) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                    return: 2
                if: kinds = 0
                    if: LowerOut\text_word_to_int\add(text "0)\n") != 0
                        return: 2
                else:
                    if: LowerOut\text_char_to_int\put(text '"') != 0 || LowerOut\text_bytes_count_to_int\add(text kinds\bytes kinds\used) != 0 || LowerOut\text_word_to_int\add(text "\")\n") != 0
                        return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "if: lm_yq = 0\n") != 0
                    return: 2
                failing :int Walk\state_failing_text_to_int\opened(state indent + 4U text)
                if: failing = 0 && LowerOut\text_word_to_int\add(text "\"yield: the places of the activation are not kept: memory is short\\n\"") != 0
                    failing := 2
                if: failing = 0
                    failing := Walk\state_failing_text_to_int\closed(state indent + 4U text)
                if: failing != 0
                    return: failing
                LowerOut\text_count_to_int\spaces(text indent)
                return: LowerOut\text_word_to_int\add(text "lm_yp := (cast: (@@) lm_yq\\storage)\n")
        ---
''' + s[b:]
p.write_text(s, encoding='utf-8', newline='\n')
# the head of the method declares the cells of the records; the new module is one a program may call
lay('walk.lm2', r'''"(lm_yn)\n    lm_yw :@size_t 0\n''', r'''"(lm_yn)\n    lm_yp :@@ 0\n    lm_yq :@KernelLmx 0\n    lm_yw :@size_t 0\n''')
import re
p = K / 'walk.lm2'
s = p.read_text(encoding='utf-8')
a = s.index('size_t_to_ref_char_group:')
m = re.compile(r'                if: at = (\d+)U\n                    return: "[^\n]*"\n(?=                return: 0\n)').search(s, a)
s = s[:m.end()] + '                if: at = %dU\n                    return: "Turn\\\\occurrence_size_char_to_ref_lmx"\n' % (int(m.group(1)) + 1) + s[m.end():]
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
import shutil
here = pathlib.Path(__file__).resolve().parent
for part in ('tests', 'programs'):
    for f in sorted((here / 'kernel-3' / part).glob('*.lm2')):
        shutil.copyfile(f, K.parent / part / f.name)
print('yield-each laid')
