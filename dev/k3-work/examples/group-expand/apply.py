#!/usr/bin/env python3
# PLAN 65: A BARE NAME OF A DECLARED STRUCTURE STANDS FOR THE GROUP OF ITS CONTENTS, AND THE ASSIGNMENT HAS NO BRANCH OF ITS OWN FOR STRUCTURES (the author, 29
# December: «Группировщик это должен делать автоматически»; LMX_semantics 11.1, #group-assign). One expansion for both roads (which members, their names, the
# nesting and the shape of a side: walk.lm2); a path and an element that is an instance stand for their group too. The translator writes the members as the
# expressions `owner\label`, the interpreter takes their cells. `First := Second`, `Pair\left := Pair\right` and `xs[0] := xs[1]` are then the ordinary group
# assignment: all values got and kept, count and shape checked before the first store. The whole-Structure branches of both roads leave. Over 232x (laid by text).
# Usage: apply.py KERNELFOLDER
import pathlib, sys


def read(name):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    return p, t.replace("\r\n", "\n"), crlf


def write(p, t, crlf):
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


def swap(t, old, new, times=1):
    assert t.count(old) == times, (old[:160], t.count(old))
    return t.replace(old, new)


def cut(t, start, stop, new):
    # the text from the unique mark `start` to the next mark `stop` (kept) is replaced by `new`
    assert t.count(start) == 1, (start[:160], t.count(start))
    a = t.index(start)
    b = t.index(stop, a + len(start))
    return t[:a] + new + t[b:]


# ---------------------------------------------------------------- the translator and the shared expansion
p, t, crlf = read("walk.lm2")

SHARED = r'''                return: Walk\state_name_to_ref_lmx\structure(state name)
            # the Structure that the cell denotes, which stands for its group (LMX_semantics 11.1): a declared Structure by its bare name or by a path of names, or
            # an element of an Array of Structures held by value; 0 else
            denoted:
                bare :@KernelLmx Walk\state_many_to_ref_lmx\structure(state slot)
                if: bare != 0
                    return: bare
                if: Walk\state_owner_slot_text_to_int\simple(state slot (cast: (@LowerText) 0)) = 0 || Printer\arena_place\field(state\arena slot) = Printer\field\atom
                    return: 0
                if: Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena slot) "\\") != 0
                    return: Walk\state_data_to_ref_lmx\node(state slot 0)
                return: Walk\state_element_to_ref_lmx\model(state slot)
        ---
        state_owner_slot_text_to_int:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            # 1 where the source text of the cell can be written again: a name, a path of names, an element `xs[i]` whose index is a name or a literal
            simple:
                arena :@KernelArena state\arena
                kind :int Printer\arena_place\field(arena slot)
                if: kind != Printer\field\atom && kind != Printer\field\frame && kind != Printer\field\square
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0
                    return: 0
                if: kind = Printer\field\atom
                    return: 1
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                if: Printer\arena_name_word\equals(arena word "\\") != 0
                    at :size_t 0U
                    while: at < length(holder)
                        if: Printer\arena_place\field(arena cells + at) != Printer\field\atom || Names\arena_slot\lookup(arena cells + at) = 0
                            return: 0
                        at := at + 1U
                    return: (cast: (int) (length(holder) >= 2U))
                if: Printer\arena_name\composite(arena word) != 0 || length(word) <= 1U || ((cast: (@char) word\storage))[length(word) - 1U] != '[' || length(holder) != 1U
                    return: 0
                index :int Printer\arena_place\field(arena cells)
                return: (cast: (int) ((index = Printer\field\atom || index = Printer\field\literal) && Names\arena_slot\lookup(arena cells) != 0))
            written:
                if: Walk\state_owner_slot_text_to_int\simple(state slot text) = 0
                    return: 1
                arena :@KernelArena state\arena
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: Printer\arena_place\field(arena slot) = Printer\field\atom
                    return: LowerOut\text_lmx_to_int\add(text word)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                if: Printer\arena_name_word\equals(arena word "\\") != 0
                    at :size_t 0U
                    while: at < length(holder)
                        if: at != 0U && LowerOut\text_char_to_int\put(text '\\') != 0
                            return: 1
                        if: LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena cells + at)) != 0
                            return: 1
                        at := at + 1U
                    return: 0
                if: LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena cells)) != 0
                    return: 1
                return: LowerOut\text_char_to_int\put(text ']')
        ---
        state_structure_member_to_int:
            state :@WalkState
            structure :@KernelLmx
            k :size_t
            out :@@
            return: int
            # the member of a Structure at k as its group holds it: 0 and its label in out, 1 where the cell is no member, 2 where it has no label
            labelled:
                arena :@KernelArena state\arena
                member :@@ (cast: (@@) structure\storage) + k
                kind :int Printer\arena_place\field(arena member)
                if: kind = Printer\field\comment || kind = Printer\field\skip || Walk\state_slot_to_int\disabled(state member) != 0
                    return: 1
                label :@KernelLmx Walk\state_member_to_ref_lmx\declared(state structure k)
                if: label = 0
                    asked :c.CellAsked sys.c\zero(c.CellAsked)
                    Graph\cell_asked\fill(arena member @asked)
                    label := asked\name
                if: label = 0
                    return: 2
                out[0] := (cast: (@) label)
                return: 0
        ---
        state_structure_member_to_ref_lmx:
            state :@WalkState
            structure :@KernelLmx
            label :@KernelLmx
            return: @KernelLmx
            # the Structure that a member holds by its own block, whose group stays a group of its own; 0 for a value, a pointer, an Array or a method
            nested:
                arena :@KernelArena state\arena
                members :@@ (cast: (@@) structure\storage)
                seen :size_t 0U
                while: seen < length(structure)
                    if: Names\arena_slot\lookup(arena members + seen) = label && Printer\arena_place\field(arena members + seen) = Printer\field\declaration
                        return: 0
                    seen := seen + 1U
                under :@KernelLmx Builder\arena_level_name_to_ref_lmx\only(arena structure label)
                if: under = 0
                    return: 0
                cells :@@ (cast: (@@) under\storage)
                at :size_t 0U
                while: at < length(under)
                    head :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: head != 0 && Printer\arena_name_word\equals(arena head "return") != 0
                        return: 0
                    at := at + 1U
                return: under
        ---
        state_structure_to_size_t:
            state :@WalkState
            structure :@KernelLmx
            return: size_t
            # the form of the group of a Structure: a member is a leaf or a group of its own; a group of one is its member (the grouper takes single wrappers off)
            shaped:
                whole :size_t 1U
                last :size_t 2U
                count :size_t 0U
                k :size_t 0U
                while: k < length(structure)
                    held :@ 0
                    kind :int Walk\state_structure_member_to_int\labelled(state structure k (@held))
                    k := k + 1U
                    if: kind = 1
                        continue
                    one :size_t 2U
                    if: kind = 0
                        under :@KernelLmx Walk\state_structure_member_to_ref_lmx\nested(state structure (cast: (@KernelLmx) held))
                        if: under != 0
                            one := Walk\state_structure_to_size_t\shaped(state under)
                    whole := whole * 131U + one
                    last := one
                    count := count + 1U
                if: count = 1U
                    return: last
                return: whole * 131U + 3U
        ---
        state_many_slot_to_size_t:
            state :@WalkState
            slot :@@
            return: size_t
            # the form of one side of a group assignment: written groups and the Structures names stand for, nested as they are written
            shaped:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) = Printer\field\group
                    inner :@KernelLmx (cast: (@KernelLmx) slot@)
                    members :@@ (cast: (@@) inner\storage)
                    if: length(inner) = 1U
                        return: Walk\state_many_slot_to_size_t\shaped(state members)
                    whole :size_t 1U
                    i :size_t 0U
                    while: i < length(inner)
                        whole := whole * 131U + Walk\state_many_slot_to_size_t\shaped(state members + i)
                        i := i + 1U
                    return: whole * 131U + 3U
                structure :@KernelLmx Walk\state_many_to_ref_lmx\denoted(state slot)
                if: structure != 0
                    return: Walk\state_structure_to_size_t\shaped(state structure)
                return: 2U
        ---
        state_structure_prefix_out_to_int:
            state :@WalkState
            structure :@KernelLmx
            prefix :@LowerText
            out :@@
            used :@size_t
            return: int
            # the members of the group a Structure stands for, as the expressions `owner\label`, a nested Structure member by member; counted into used and kept in out
            expanded:
                arena :@KernelArena state\arena
                k :size_t 0U
                while: k < length(structure)
                    held :@ 0
                    kind :int Walk\state_structure_member_to_int\labelled(state structure k (@held))
                    k := k + 1U
                    if: kind = 1
                        continue
                    if: kind != 0
                        return: Walk\state_form_to_int\note(state "group_member" "A member of a group written without a label is not written yet.")
                    label :@KernelLmx (cast: (@KernelLmx) held)
                    path :@LowerText LowerOut\to_ref_text\new()
                    if: path = 0
                        return: 2
                    if: LowerOut\text_bytes_count_to_int\add(path prefix\bytes prefix\used) != 0 || LowerOut\text_char_to_int\put(path '\\') != 0 || LowerOut\text_lmx_to_int\add(path label) != 0
                        LowerOut\text_to_int\release(path)
                        return: 2
                    under :@KernelLmx Walk\state_structure_member_to_ref_lmx\nested(state structure label)
                    if: under != 0
                        inner :int Walk\state_structure_prefix_out_to_int\expanded(state under path out used)
                        LowerOut\text_to_int\release(path)
                        if: inner != 0
                            return: inner
                        continue
                    graph :@KernelLmx 0
                    detail :@char 0
                    if: LowerOut\text_char_to_int\put(path '\n') = 0
                        if: Translator\arena_bytes_count_name_out_out_to_int\read(arena path\bytes path\used "group" @graph @detail) != 0
                            graph := 0
                        Memory\address\free(detail)
                    LowerOut\text_to_int\release(path)
                    if: graph = 0 || length(graph) = 0U
                        return: 2
                    if: out != 0
                        out[used@] := (cast: (@) (cast: (@@) graph\storage))
                    used@ := used@ + 1U
                return: 0
        ---
'''
t = swap(t, r'''                return: Walk\state_name_to_ref_lmx\structure(state name)
        ---
        state_many_left_right_to_ref:
''', SHARED + "        state_many_left_right_to_ref:\n")

# the unfolding: every Structure the cell denotes, by the one expansion
t = cut(t, r'''                structure :@KernelLmx Walk\state_many_to_ref_lmx\structure(state slot)
                if: structure != 0
                    cells :@@ (cast: (@@) structure\storage)
                    owner :@KernelLmx Names\arena_slot\lookup(arena slot)
''', r'''                if: out != 0
                    out[used@] := (cast: (@) slot)
''', r'''                structure :@KernelLmx Walk\state_many_to_ref_lmx\denoted(state slot)
                if: structure != 0
                    prefix :@LowerText LowerOut\to_ref_text\new()
                    if: prefix = 0
                        return: 2
                    if: Walk\state_owner_slot_text_to_int\written(state slot prefix) != 0
                        LowerOut\text_to_int\release(prefix)
                        return: Walk\state_form_to_int\note(state "a Structure assigned whole by a path" 0)
                    outcome :int Walk\state_structure_prefix_out_to_int\expanded(state structure prefix out used)
                    LowerOut\text_to_int\release(prefix)
                    return: outcome
''')

# a path or an element that denotes a Structure enters the group assignment too
t = swap(t, r'''                if: Printer\arena_place\field(arena cell) != Printer\field\group && Walk\state_many_to_ref_lmx\structure(state cell) = 0
                    return: -1
''', r'''                if: Printer\arena_place\field(arena cell) != Printer\field\group && Walk\state_many_to_ref_lmx\structure(state cell) = 0
                    # a path or an element that denotes a Structure stands for its group too, taken whole by a Structure or a group
                    if: Walk\state_many_to_ref_lmx\denoted(state cell) = 0
                        return: -1
                    taken :@@ cell + 1U
                    while: Printer\arena_place\field(arena taken) = Printer\field\group && length((cast: (@KernelLmx) taken@)) = 1U
                        taken := (cast: (@@) ((cast: (@KernelLmx) taken@))\storage)
                    if: Printer\arena_place\field(arena taken) != Printer\field\group && Walk\state_many_to_ref_lmx\denoted(state taken) = 0
                        return: -1
''')

# the shape, before the first store
t = swap(t, r'''                if: places = 0U
                    return: 0
                # the places, the values, and the numbers of the locals of the fields found by name
''', r'''                if: places = 0U
                    return: 0
                if: Walk\state_many_slot_to_size_t\shaped(state cell) != Walk\state_many_slot_to_size_t\shaped(state cell + 1U)
                    return: Walk\state_rule_to_int\refuse(state "the two sides of a group assignment have different shapes (html #group-assign: shape is checked before the first store)")
                # the places, the values, and the numbers of the locals of the fields found by name
''')

# the branch of its own for a Structure assigned whole leaves
t = swap(t, r'''                            return: Walk\state_structure_whole_to_int\assigned(state inner indent text)
''', r'''                            return: Walk\state_form_to_int\note(state "a Structure assigned whole by a path" 0)
''')
a = t.index("        state_structure_whole_to_int:\n")
b = t.index("\n        ---\n", a)
t = t[:a] + t[b + len("\n        ---\n"):]

# ---------------------------------------------------------------- the initializer of an Array asks the same expansion (opus, 29 December): an item that stands for a
# Structure is a row of its members, a written group or [...] is a row; rows are laid in order into one flat list, the rows even and the written extents agreeing
LISTS = r'''        state_list_slot_to_int:
            state :@WalkState
            slot :@@
            return: int
            # 1 where a [...] or a group holds, at any depth, a name, a path or an element that stands for a Structure
            structured:
                arena :@KernelArena state\arena
                kind :int Printer\arena_place\field(arena slot)
                if: kind != Printer\field\group && kind != Printer\field\square
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                at :size_t 0U
                while: at < length(holder)
                    inner :int Printer\arena_place\field(arena cells + at)
                    if: inner = Printer\field\group || (inner = Printer\field\square && Walk\state_list_slot_to_int\row(state cells + at) != 0)
                        if: Walk\state_list_slot_to_int\structured(state cells + at) != 0
                            return: 1
                    else:
                        if: inner != Printer\field\string_mark && inner != Printer\field\comment && Walk\state_many_to_ref_lmx\denoted(state cells + at) != 0
                            return: 1
                    at := at + 1U
                return: 0
            # 1 where the cell is a row written as such: a group, or a [...] of its own (not an element `x[`)
            row:
                arena :@KernelArena state\arena
                kind :int Printer\arena_place\field(arena slot)
                if: kind = Printer\field\group
                    return: 1
                if: kind != Printer\field\square
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                return: (cast: (int) (word = 0 || length(word) = 1U))
        ---
        state_list_row_to_int:
            state :@WalkState
            slot :@@
            structure :@KernelLmx
            prefix :@LowerText
            depth :size_t
            widths :@size_t
            leaf :@size_t
            text :@LowerText
            return: int
            # one row, at depth: the members of structure (written `prefix\label`), or the items of the list at slot; its leaves are added to text, rows of one
            # depth as long as each other (widths keeps the length + 1), a row holding rows alone or elements alone, every leaf at one depth
            laid:
                arena :@KernelArena state\arena
                if: depth >= 8U
                    return: Walk\state_form_to_int\note(state "array_element" "An element of an Array written in a list is not written yet in this position.")
                size_t: count := 0U, rows := 0U
                if: structure != 0
                    k :size_t 0U
                    while: k < length(structure)
                        held :@ 0
                        kind :int Walk\state_structure_member_to_int\labelled(state structure k (@held))
                        k := k + 1U
                        if: kind = 1
                            continue
                        if: kind != 0
                            return: Walk\state_form_to_int\note(state "group_member" "A member of a group written without a label is not written yet.")
                        label :@KernelLmx (cast: (@KernelLmx) held)
                        path :@LowerText LowerOut\to_ref_text\new()
                        if: path = 0
                            return: 2
                        if: LowerOut\text_bytes_count_to_int\add(path prefix\bytes prefix\used) != 0 || LowerOut\text_char_to_int\put(path '\\') != 0 || LowerOut\text_lmx_to_int\add(path label) != 0
                            LowerOut\text_to_int\release(path)
                            return: 2
                        under :@KernelLmx Walk\state_structure_member_to_ref_lmx\nested(state structure label)
                        outcome :int 0
                        if: under != 0
                            outcome := Walk\state_list_row_to_int\laid(state slot under path depth + 1U widths leaf text)
                            rows := rows + 1U
                        else:
                            if: LowerOut\text_char_to_int\put(text ' ') != 0 || LowerOut\text_bytes_count_to_int\add(text path\bytes path\used) != 0
                                outcome := 2
                        LowerOut\text_to_int\release(path)
                        if: outcome != 0
                            return: outcome
                        count := count + 1U
                else:
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    cells :@@ (cast: (@@) holder\storage)
                    minus :int 0
                    at :size_t 0U
                    while: at < length(holder)
                        item :@@ cells + at
                        at := at + 1U
                        kind :int Printer\arena_place\field(arena item)
                        if: kind = Printer\field\string_mark || kind = Printer\field\comment
                            continue
                        word :@KernelLmx Names\arena_slot\lookup(arena item)
                        if: kind = Printer\field\atom && minus = 0 && word != 0 && Printer\arena_name_word\equals(arena word "-") != 0
                            minus := 1
                            continue
                        outcome :int 0
                        inner :@KernelLmx 0
                        if: Walk\state_list_slot_to_int\row(state item) != 0
                            outcome := Walk\state_list_row_to_int\laid(state item 0 prefix depth + 1U widths leaf text)
                            rows := rows + 1U
                        else:
                            inner := Walk\state_many_to_ref_lmx\denoted(state item)
                            if: inner != 0
                                owner :@LowerText LowerOut\to_ref_text\new()
                                if: owner = 0
                                    return: 2
                                if: Walk\state_owner_slot_text_to_int\written(state item owner) != 0
                                    outcome := Walk\state_form_to_int\note(state "a Structure assigned whole by a path" 0)
                                else:
                                    outcome := Walk\state_list_row_to_int\laid(state item inner owner depth + 1U widths leaf text)
                                LowerOut\text_to_int\release(owner)
                                rows := rows + 1U
                            else:
                                if: LowerOut\text_char_to_int\put(text ' ') != 0 || (minus != 0 && LowerOut\text_char_to_int\put(text '-') != 0)
                                    return: 2
                                if: Walk\state_owner_slot_text_to_int\simple(state item (cast: (@LowerText) 0)) != 0
                                    outcome := Walk\state_owner_slot_text_to_int\written(state item text)
                                else:
                                    spelled :@KernelLmx word
                                    if: spelled = 0
                                        spelled := Names\arena_address\lookup(arena (cast: (@) item@))
                                    if: spelled = 0
                                        return: Walk\state_form_to_int\note(state "array_element" "An element of an Array written in a list is not written yet in this position.")
                                    outcome := LowerOut\text_lmx_to_int\add(text spelled)
                        if: outcome != 0
                            return: outcome
                        minus := 0
                        count := count + 1U
                if: rows != 0U && rows != count
                    return: Walk\state_rule_to_int\refuse(state "the Array does not take that shape: a row holds rows alone or elements alone")
                if: count != 0U && rows = 0U
                    if: leaf@ = 0U
                        leaf@ := depth + 1U
                    if: leaf@ != depth + 1U
                        return: Walk\state_rule_to_int\refuse(state "the Array does not take that shape: its rows differ")
                width :@size_t widths + depth
                if: width@ = 0U
                    width@ := count + 1U
                if: width@ != count + 1U
                    return: Walk\state_rule_to_int\refuse(state "the Array does not take that shape: its rows differ")
                return: 0
        ---
        state_list_slot_to_ref_ref:
            state :@WalkState
            slot :@@
            shape :@KernelLmx
            return: @@
            # the list of an Array of scalars as one flat list: slot itself where no item stands for a Structure; 0 where refused
            flat:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) != Printer\field\square || Walk\state_list_slot_to_int\row(state slot) = 0 || Walk\state_list_slot_to_int\structured(state slot) = 0
                    return: slot
                text :@LowerText LowerOut\to_ref_text\new()
                widths :@size_t (cast: (@size_t) Memory\count_size\allocate(9U sizeof(size_t)))
                size_t: leaf := 0U, at := 0U
                if: text = 0 || widths = 0
                    return: 0
                while: at < 9U
                    one :@size_t widths + at
                    one@ := 0U
                    at := at + 1U
                made :@@ 0
                if: LowerOut\text_char_to_int\put(text '[') = 0 && Walk\state_list_row_to_int\laid(state slot 0 (cast: (@LowerText) 0) 0U widths (@leaf) text) = 0
                    fit :int 1
                    rank :size_t length(shape)
                    if: leaf > rank
                        fit := 0
                    # every axis above the leaves keeps its written extent; the last holds the product of the axes left
                    at := 0U
                    while: fit != 0 && leaf > 1U && at < leaf
                        last :int (cast: (int) (at + 1U = leaf))
                        size_t: wanted := 1U, axis := at
                        known :int 1
                        while: axis < rank && (last != 0 || axis = at)
                            extent :@byte (cast: (@byte) Records\owner_index_to_ref\read(shape axis))
                            if: extent = 0 || Records\value\type_of(extent) != Types\arena_to_ref_lmx\size(arena)
                                known := 0
                            else:
                                wanted := wanted * (cast: (@size_t) extent)@
                            axis := axis + 1U
                        got :@size_t widths + at
                        if: known != 0 && got@ != wanted + 1U
                            fit := 0
                        at := at + 1U
                    if: fit = 0
                        Walk\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                    else:
                        graph :@KernelLmx 0
                        detail :@char 0
                        if: LowerOut\text_word_to_int\add(text "]\n") = 0
                            if: Translator\arena_bytes_count_name_out_out_to_int\read(arena text\bytes text\used "group" @graph @detail) != 0
                                graph := 0
                            Memory\address\free(detail)
                        if: graph != 0 && length(graph) != 0U
                            made := (cast: (@@) graph\storage)
                LowerOut\text_to_int\release(text)
                Memory\address\free(widths)
                return: made
        ---
'''
t = swap(t, r'''        state_array_list_to_int:
            state :@WalkState
''', LISTS + r'''        state_array_list_to_int:
            state :@WalkState
''')
# the translator: the declaration of a local Array and the list of an assignment (and of a field)
t = swap(t, r'''                fields :@KernelTypeFields (cast: (@KernelTypeFields) kind\storage)
                element :@KernelLmx (cast: (@KernelLmx) (fields\target)@)
                shape :@KernelLmx (cast: (@KernelLmx) (fields\axes)@)
                if: element = 0 || shape = 0 || length(shape) = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "This form of Array declaration is not written yet.")
''', r'''                fields :@KernelTypeFields (cast: (@KernelTypeFields) kind\storage)
                element :@KernelLmx (cast: (@KernelLmx) (fields\target)@)
                shape :@KernelLmx (cast: (@KernelLmx) (fields\axes)@)
                if: element = 0 || shape = 0 || length(shape) = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "This form of Array declaration is not written yet.")
                if: square != 0 && Walk\arena_type_to_int\structure(arena element) = 0 && Walk\arena_type_to_int\pointer(arena element) = 0
                    square := Walk\state_list_slot_to_ref_ref\flat(state square shape)
                    if: square = 0
                        return: 1
''')
t = swap(t, r'''                holder :@KernelLmx (cast: (@KernelLmx) value@)
                cells :@@ (cast: (@@) holder\storage)
                size_t: at := 0U, count := 0U
                base :size_t state\array_serial + 1U
''', r'''                value := Walk\state_list_slot_to_ref_ref\flat(state value shape)
                if: value = 0
                    return: 1
                holder :@KernelLmx (cast: (@KernelLmx) value@)
                cells :@@ (cast: (@@) holder\storage)
                size_t: at := 0U, count := 0U
                base :size_t state\array_serial + 1U
''')
write(p, t, crlf)

# ---------------------------------------------------------------- the interpreter
p, t, crlf = read("interpreter.lm2")

HELPERS = r'''        state_leaves_slot_to_int:
            state :@InterpreterState
            slot :@@
            slots :@@
            flags :@char
            used :@size_t
            shape :@size_t
            return: int
            # the leaves of one side of a group assignment, left to right: a written group gives those of its members, a name, a path or an element that denotes a
            # Structure the members of its group, as the translator writes them (flag 1); every other expression is a leaf itself (flag 0); shape takes the form of the
            # side. Counted where slots is 0
            flattened:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) = Printer\field\group
                    inner :@KernelLmx (cast: (@KernelLmx) slot@)
                    members :@@ (cast: (@@) inner\storage)
                    if: length(inner) = 1U
                        return: Interpreter\state_leaves_slot_to_int\flattened(state members slots flags used shape)
                    whole :size_t 1U
                    i :size_t 0U
                    while: i < length(inner)
                        one :size_t 0U
                        flow :int Interpreter\state_leaves_slot_to_int\flattened(state members + i slots flags used (@one))
                        if: flow != Interpreter\flows\next
                            return: flow
                        whole := whole * 131U + one
                        i := i + 1U
                    shape@ := whole * 131U + 3U
                    return: Interpreter\flows\next
                structure :@KernelLmx Interpreter\state_slot_to_ref_lmx\stood_for(state slot)
                if: structure != 0
                    walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    prefix :@LowerText LowerOut\to_ref_text\new()
                    if: walking = 0 || prefix = 0
                        return: Interpreter\flows\memory
                    shape@ := Walk\state_structure_to_size_t\shaped(walking structure)
                    before :size_t used@
                    outcome :int Walk\state_owner_slot_text_to_int\written(walking slot prefix)
                    if: outcome = 0
                        outcome := Walk\state_structure_prefix_out_to_int\expanded(walking structure prefix slots used)
                    LowerOut\text_to_int\release(prefix)
                    if: outcome != 0
                        return: Interpreter\state_rule_to_int\refuse(state "an assignment of this form is not interpreted yet")
                    while: flags != 0 && before < used@
                        flags[before] := 1
                        before := before + 1U
                    return: Interpreter\flows\next
                if: slots != 0
                    slots[used@] := (cast: (@) slot)
                    flags[used@] := 0
                used@ := used@ + 1U
                shape@ := 2U
                return: Interpreter\flows\next
        ---
'''

# where the method `grouped` and `assigned` stand: the helpers go before that group
a = t.index("\n            grouped:\n")
s = t.rfind("\n        state_slot_to_int:\n", 0, a)
assert s > 0
t = t[:s + 1] + HELPERS + t[s + 1:]

# the Structure a cell stands for
t = swap(t, r'''            instance_at:
                arena :@KernelArena state\arena
''', r'''            stood_for:
                # the Structure a cell of a group assignment denotes: a name or a path of a declared Structure, or an element that is an instance, at an index
                # that asks nothing (a name or a literal); 0 else
                if: Interpreter\state_slot_to_int\subscript(state slot) != 0
                    walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    if: walking = 0 || Walk\state_owner_slot_text_to_int\simple(walking slot (cast: (@LowerText) 0)) = 0
                        return: 0
                    return: Interpreter\state_slot_to_ref_lmx\instance_at(state slot)
                return: Interpreter\state_slot_to_ref_lmx\structured(state slot)
            instance_at:
                arena :@KernelArena state\arena
''')

# the group assignment over leaves: no branch for a Structure
GROUPED = r'''            grouped:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                right :@@ cells + 1U
                # single wrappers go, the group of the values stays: `(((y x)))` is `(y x)`
                while: Printer\arena_place\field(arena right) = Printer\field\group && length((cast: (@KernelLmx) right@)) = 1U
                    right := (cast: (@@) ((cast: (@KernelLmx) right@))\storage)
                size_t: places := 0U, values := 0U, left_shape := 0U, right_shape := 0U
                flow :int Interpreter\state_leaves_slot_to_int\flattened(state cells (cast: (@@) 0) (cast: (@char) 0) (@places) (@left_shape))
                if: flow != Interpreter\flows\next
                    return: flow
                # the Structure that an expression on the right gives, `(p q r) := f()`, `A := copy(@B)`: its cells are the values, by position
                given :@KernelLmx 0
                if: Printer\arena_place\field(arena right) = Printer\field\group || Interpreter\state_slot_to_ref_lmx\stood_for(state right) != 0
                    flow := Interpreter\state_leaves_slot_to_int\flattened(state right (cast: (@@) 0) (cast: (@char) 0) (@values) (@right_shape))
                    if: flow != Interpreter\flows\next
                        return: flow
                else:
                    flow := Interpreter\state_slot_to_int\computed(state right)
                    if: flow != Interpreter\flows\next
                        return: flow
                    if: Interpreter\state_type_to_int\pointered(state state\answer\type) != 0 && state\answer\magnitude != 0ULL
                        given := (cast: (@KernelLmx) (cast: (uintptr_t) state\answer\magnitude))
                    if: given = 0 || Records\value\type_of((cast: (@byte) given)) != Types\arena_to_ref_lmx\structure(arena)
                        if: places != 1U
                            return: Interpreter\state_rule_to_int\refuse(state "the two sides of a group assignment have different numbers of places (html #group-assign: count is checked before the first store)")
                        return: Interpreter\state_rule_to_int\refuse(state "an assignment of this form is not interpreted yet")
                    values := length(given)
                if: places != values
                    return: Interpreter\state_rule_to_int\refuse(state "the two sides of a group assignment have different numbers of places (html #group-assign: count is checked before the first store)")
                if: places = 0U
                    return: Interpreter\state_rule_to_int\refuse(state "an assignment of this form is not interpreted yet")
                if: given = 0 && left_shape != right_shape
                    return: Interpreter\state_rule_to_int\refuse(state "the two sides of a group assignment have different shapes (html #group-assign: shape is checked before the first store)")
                left_slots :@@ (cast: (@@) Memory\count_size\allocate(places sizeof(@)))
                left_flags :@char (cast: (@char) Memory\count_size\allocate(places 1U))
                right_slots :@@ (cast: (@@) Memory\count_size\allocate(places sizeof(@)))
                right_flags :@char (cast: (@char) Memory\count_size\allocate(places 1U))
                held :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(places sizeof(StaticValue)))
                if: left_slots = 0 || left_flags = 0 || right_slots = 0 || right_flags = 0 || held = 0
                    flow := Interpreter\flows\memory
                size_t: at := 0U, told := 0U, form := 0U
                if: flow = Interpreter\flows\next
                    flow := Interpreter\state_leaves_slot_to_int\flattened(state cells left_slots left_flags (@told) (@form))
                if: flow = Interpreter\flows\next && given = 0
                    told := 0U
                    flow := Interpreter\state_leaves_slot_to_int\flattened(state right right_slots right_flags (@told) (@form))
                # every value is got and kept before the first store
                given_cells :@@ 0
                if: given != 0
                    given_cells := (cast: (@@) given\storage)
                at := 0U
                while: flow = Interpreter\flows\next && at < places
                    if: given != 0
                        flow := Interpreter\state_record_value_to_int\loaded(state (cast: (@byte) given_cells[at]) held + at)
                    else:
                        one_slot :@@ (cast: (@@) right_slots[at])
                        array_of :@byte Interpreter\state_slot_to_ref_byte\arrayed(state one_slot)
                        if: array_of != 0
                            taken :@byte Interpreter\state_type_source_count_to_ref_byte\filled(state Records\value\type_of(array_of) 0 length((cast: (@KernelLmx) array_of)))
                            if: taken = 0
                                flow := Interpreter\flows\memory
                            else:
                                flow := Interpreter\state_destination_source_to_int\assigned(state taken array_of)
                                Interpreter\state_value_object_to_int\handed(state held + at taken)
                            ---
                        else:
                            flow := Interpreter\state_slot_to_int\computed(state one_slot)
                            if: flow = Interpreter\flows\next
                                Memory\destination_source_count\copy(held + at state\answer sizeof(StaticValue))
                            ---
                            # an Array that a member of a Structure holds is read by its path as the address of its first element: the Array itself is taken, as a copy
                            if: flow = Interpreter\flows\next && right_flags[at] != 0 && Interpreter\state_type_to_int\pointered(state (held + at)\type) != 0 && Interpreter\state_type_to_ref_lmx\behind(state (held + at)\type) = 0
                                reached :@byte Interpreter\state_slot_to_ref_byte\array_reached(state one_slot)
                                if: reached != 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(reached)) != 0
                                    copied :@byte Interpreter\state_type_source_count_to_ref_byte\filled(state Records\value\type_of(reached) 0 length((cast: (@KernelLmx) reached)))
                                    if: copied = 0
                                        flow := Interpreter\flows\memory
                                    else:
                                        flow := Interpreter\state_destination_source_to_int\assigned(state copied reached)
                                        Interpreter\state_value_object_to_int\handed(state held + at copied)
                                    ---
                                ---
                        ---
                    at := at + 1U
                # the members of a Structure: admission of every one before the first store (their places ask nothing but names)
                at := 0U
                while: flow = Interpreter\flows\next && at < places
                    if: left_flags[at] != 0
                        member_slot :@@ (cast: (@@) left_slots[at])
                        state\entered_at := 0
                        flow := Interpreter\state_slot_to_int\targeted(state member_slot)
                        if: flow = Interpreter\flows\next
                            member_type :@KernelLmx state\aimed_type
                            if: member_type = 0
                                member_type := Records\value\type_of(state\target)
                            if: Interpreter\state_type_value_to_int_route\none(state member_type held + at) != 0
                                flow := Interpreter\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                            ---
                        ---
                    at := at + 1U
                at := 0U
                while: flow = Interpreter\flows\next && at < places
                    place_slot :@@ (cast: (@@) left_slots[at])
                    state\entered_at := 0
                    flow := Interpreter\state_slot_to_int\targeted(state place_slot)
                    if: flow = Interpreter\flows\next && state\entered_at != 0 && state\entered_at = state\target && given = 0 && Interpreter\state_slot_value_to_int_entry\numbered(state (cast: (@@) right_slots[at]) held + at) != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                    if: flow = Interpreter\flows\next && Interpreter\state_cell_to_int_const\bound(state place_slot) != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                    if: flow = Interpreter\flows\next && state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                    record :@byte state\target
                    of_record :@KernelLmx state\aimed_type
                    placed :@@ state\aimed_at
                    if: flow = Interpreter\flows\next && of_record = 0
                        of_record := Records\value\type_of(record)
                    if: flow = Interpreter\flows\next
                        # the place is written: it holds a value from here on
                        if: placed != 0
                            Interpreter\state_from_found_to_int\written(state state\frame placed)
                        if: Interpreter\state_type_to_ref_lmx\element(state of_record) != 0 && Interpreter\state_type_to_ref_lmx\element(state (held + at)\type) != 0
                            flow := Interpreter\state_destination_source_to_int\assigned(state record (cast: (@byte) (cast: (uintptr_t) (held + at)\magnitude)))
                        else:
                            if: Interpreter\state_type_to_ref_lmx\element(state of_record) != 0
                                filled :@KernelLmx (cast: (@KernelLmx) record)
                                each :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state of_record)
                                base :@byte (cast: (@byte) filled\storage)
                                width :size_t Types\item\bytes(each)
                                i :size_t 0U
                                if: Interpreter\state_type_to_int\pointered(state (held + at)\type) != 0 && Interpreter\state_type_to_int\pointered(state each) = 0
                                    flow := Interpreter\state_rule_to_int\refuse(state "an address is not written into the elements of an Array")
                                while: i < length(filled) && flow = Interpreter\flows\next
                                    flow := Interpreter\state_type_record_value_to_int\stored(state each base + i * width held + at)
                                    i := i + 1U
                            else:
                                flow := Interpreter\state_type_record_value_to_int\stored(state of_record record held + at)
                        ---
                    at := at + 1U
                Memory\address\free(left_slots)
                Memory\address\free(left_flags)
                Memory\address\free(right_slots)
                Memory\address\free(right_flags)
                Memory\address\free(held)
                return: flow
'''
a = t.index("\n            grouped:\n") + 1
b = t.index("\n            # -1 where the assignment gives no input of a call being made", a) + 1
t = t[:a] + GROUPED + t[b:]

# a name, a path or an element that stands for a group enters the group assignment; the branch of its own for a Structure leaves
t = cut(t, r'''                if: Printer\arena_place\field(arena cells) = Printer\field\group && Printer\arena_name_word\equals(arena word ":=") != 0
                    return: grouped()
''', r'''                if: Interpreter\state_cell_to_int_const\bound(state cells) != 0
''', r'''                # a written group, or a cell that denotes a Structure and so stands for its group (LMX_semantics 11.1): the group assignment
                if: Printer\arena_name_word\equals(arena word ":=") != 0 && (Printer\arena_place\field(arena cells) = Printer\field\group || Interpreter\state_slot_to_ref_lmx\stood_for(state cells) != 0)
                    return: grouped()
''')
t = cut(t, r'''                if: of_record = Types\arena_to_ref_lmx\structure(arena) && Interpreter\state_slot_to_int\subscript(state cells) != 0
                    if: Printer\arena_name_word\equals(arena word ":=") = 0
''', r'''                copied_over :int 0
''', r'''                if: of_record = Types\arena_to_ref_lmx\structure(arena) && Interpreter\state_slot_to_int\subscript(state cells) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "an assignment to a Structure of this form is not interpreted yet")
''')
t = swap(t, r'''            listed:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                count :size_t length(holder)
                element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state type)
''', r'''            listed:
                arena :@KernelArena state\arena
                # an item that stands for a Structure is a row of its members: the list laid flat, the same expansion as the group assignment
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                if: walking = 0
                    return: Interpreter\flows\memory
                laid :@@ Walk\state_list_slot_to_ref_ref\flat(walking slot Interpreter\state_type_to_ref_lmx\shape(state type))
                if: laid = 0
                    return: Interpreter\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                holder :@KernelLmx (cast: (@KernelLmx) laid@)
                count :size_t length(holder)
                element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state type)
''')
write(p, t, crlf)
print("laid: a Structure's name stands for its group on both roads; the whole-Structure branches left")
