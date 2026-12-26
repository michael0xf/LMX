#!/usr/bin/env python3
# Labels of regions (html/LMX_semantics.en.md #transfer-labels: «In CODE a head that names nothing, whose only field is a loop or a `retryable` block, gives that region its
# name; `break`, `continue`, `redo` and `retry` with that name select it»; the body of a loop with a postcondition is named by its own head, the author's decision of
# 26 December given by fable_pc), both roads; and three things asked with them (FROM-OPUS.md, 26 December 12:09): `redo` and `retry`
# in a body handed to a method where their region stands inside that body; the words of the interpreter for one that leaves such a body; `break` and `continue` with no loop
# refused by the translator's own words.
# After apply_restart.py:    python3 -I apply_restart.py TREE && python3 -I apply_labels.py TREE
# Every place is found by its text and must stand there once: where it does not, the script stops and nothing of that file is written.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1]); K = TREE/'lmx-dev/kernel-3/kernel'


class File:
    def __init__(self, path):
        self.path = path
        raw = path.read_bytes()
        self.nl = '\r\n' if b'\r\n' in raw else '\n'
        self.s = raw.decode('utf-8').replace('\r\n', '\n')

    def once(self, old):
        assert self.s.count(old) == 1, (self.path.name, self.s.count(old), old[:90])

    def before(self, mark, add):
        self.once(mark)
        self.s = self.s.replace(mark, add + mark)

    def after(self, mark, add):
        self.once(mark)
        self.s = self.s.replace(mark, mark + add)

    def swap(self, old, new):
        self.once(old)
        self.s = self.s.replace(old, new)

    def write(self):
        self.path.write_bytes(self.s.replace('\n', self.nl).encode('utf-8'))


# ---------------------------------------------------------------- the records
f = File(K/'layout.lm2')
f.after('''            piece_leave_count :size_t, piece_looped :size_t
''', '''            # the `retryable:` blocks of its own that are open while the transfers of a piece are gathered
            piece_blocks :size_t
''')
f.after('''            stepped_to :@KernelLmx
''', '''            # the name that the statement about to run takes for its region (a loop or a `retryable:` block reads it at its entry and clears it), and the name of a transfer with
            # a label on its way out to the region of that name (LMX_semantics #transfer-labels)
            region_label :@KernelLmx
            flow_label :@KernelLmx
''')
f.write()

# ---------------------------------------------------------------- the translator's walk
w = File(K/'walk.lm2')

# 1. the statements: `name: <region>` and a transfer with a name
w.before(r'''                if: name != 0 && Printer\arena_name_word\equals(arena name "retryable") != 0
                    return: Walk\state_slot_indent_text_to_int_restart\block(state slot indent text)
''', r'''                if: name != 0 && Walk\state_slot_to_ref_lmx_label\region(state slot) != 0
                    return: Walk\state_slot_indent_text_to_int_label\headed(state slot indent text)
                if: name != 0 && Walk\lmx_text_to_int\among(word "break continue redo retry") != 0 && length(body) = 1U && Printer\arena_place\field(arena inner) = Printer\field\atom
                    return: Walk\state_slot_indent_text_to_int_label\jumped(state slot indent text)
''')

# 2. `break` and `continue` with no loop around them are refused here, not by the C compiler
w.before(r'''                    if: name != 0 && Walk\lmx_text_to_int\among(word "redo retry") != 0
''', r'''                    if: name != 0 && state\piece_catches = 0 && Walk\lmx_text_to_int\among(word "break continue") != 0 && state\list != 0 && (cast: (@@) state\list\storage) + state\index = slot && Walk\state_kind_to_ref_lmx_restart\around(state 1) = 0
                        state\wanted := name
                        return: Walk\state_rule_to_int\refuse(state "break and continue require a loop around them (LMX_semantics #branches)")
''')

# 3. the labels at the head: a `redo: name` or a `retry: name` selects the region as the bare word does
w.swap(r'''                if: Walk\state_list_at_kind_to_int_restart\held(state region from 1) = 0
                    return: 0
''', r'''                named_loop :@KernelLmx Walk\state_region_to_ref_lmx_label\of(state region)
                if: Walk\state_list_at_kind_to_int_restart\held(state region from 1) = 0 && (named_loop = 0 || Walk\state_list_at_label_word_to_int_label\asked(state region from named_loop "redo") = 0)
                    return: 0
''')
w.swap(r'''                if: Walk\state_list_at_kind_to_int_restart\held(state body 0U 2) != 0
''', r'''                named_block :@KernelLmx Walk\state_region_to_ref_lmx_label\of(state body)
                if: Walk\state_list_at_kind_to_int_restart\held(state body 0U 2) != 0 || (named_block != 0 && Walk\state_list_at_label_word_to_int_label\asked(state body 0U named_block "retry") != 0)
''')

# 4. the end of the body of each loop that a head can name: the label of a `continue: name`
w.swap(r'''                        outcome :int Walk\state_slot_indent_text_to_int_piece\statement(state inner + at indent + 4U text)
                        if: outcome != 0
                            return: outcome
                        at := at + 1U
                    return: 0
''', r'''                        outcome :int Walk\state_slot_indent_text_to_int_piece\statement(state inner + at indent + 4U text)
                        if: outcome != 0
                            return: outcome
                        at := at + 1U
                    if: said = Builder\cells\word_while
                        return: Walk\state_region_from_indent_text_to_int_label\ended(state body 1U indent + 4U text)
                    return: 0
''')
w.swap(r'''                        counted :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                        if: counted != 0
                            return: counted
                        at := at + 1U
                    return: 0
''', r'''                        counted :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                        if: counted != 0
                            return: counted
                        at := at + 1U
                    return: Walk\state_region_from_indent_text_to_int_label\ended(state body 3U depth + 4U text)
''')
w.swap(r'''                    written_line :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                    if: written_line != 0
                        return: written_line
                    at := at + 1U
                return: 0
''', r'''                    written_line :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                    if: written_line != 0
                        return: written_line
                    at := at + 1U
                return: Walk\state_region_from_indent_text_to_int_label\ended(state body 2U depth + 4U text)
''')

w.swap(r"""                        looped :int Walk\state_slot_indent_text_to_int\statement(state repeated_cells + at indent + 4U text)
                        state\looping := 0
                        if: looped != 0
                            return: looped
                        at := at + 1U
                    return: 0
""", r"""                        looped :int Walk\state_slot_indent_text_to_int\statement(state repeated_cells + at indent + 4U text)
                        state\looping := 0
                        if: looped != 0
                            return: looped
                        at := at + 1U
                    # a body whose head names its one field, a loop or a `retryable:` block: that region was written as a statement of the body, and the label after it stands here
                    if: whole = 0 && Walk\state_slot_to_ref_lmx_label\region(state siblings) != 0
                        left_inner :int Walk\state_region_from_indent_text_to_int_label\left(state Walk\state_slot_to_ref_lmx_label\region(state siblings) 0U indent + 4U text)
                        if: left_inner != 0
                            return: left_inner
                    nexted_until :int Walk\state_region_from_indent_text_to_int_label\ended(state repeated 0U indent + 4U text)
                    if: nexted_until != 0
                        return: nexted_until
                    return: Walk\state_region_from_indent_text_to_int_label\left(state repeated 0U indent text)
""")

# 5. a body handed to a method: `redo` in a loop of that body and `retry` in a `retryable:` block of it are the body's own
w.swap(r'''                    if: kind != Printer\field\atom || Walk\lmx_text_to_int\among(name "redo retry") != 0
''', r'''                    if: kind != Printer\field\atom || (Walk\lmx_text_to_int\among(name "redo") != 0 && state\piece_looped = 0U) || (Walk\lmx_text_to_int\among(name "retry") != 0 && state\piece_blocks = 0U)
''')
w.swap(r'''                    if: state\piece_looped = 0U
''', r'''                    if: state\piece_looped = 0U && Walk\lmx_text_to_int\among(name "break continue") != 0
''')
w.before(r'''                if: kind = Printer\field\frame && name != 0 && Walk\lmx_text_to_int\among(name "while for until each") != 0
''', r'''                if: kind = Printer\field\frame && name != 0 && Walk\lmx_text_to_int\among(name "retryable") != 0
                    state\piece_blocks := state\piece_blocks + 1U
                    blocked_holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    blocked_cells :@@ (cast: (@@) blocked_holder\storage)
                    blocked_at :size_t 0U
                    blocked_answer :int 0
                    while: blocked_at < length(blocked_holder) && blocked_answer = 0
                        blocked_answer := Walk\state_slot_to_int_piece\names(state blocked_cells + blocked_at depth + 1U declared_name)
                        blocked_at := blocked_at + 1U
                    state\piece_blocks := state\piece_blocks - 1U
                    return: blocked_answer
''')

# 6. the writers of the labels
w.before('''        state_whole_to_int:
''', r'''        # LABELS OF REGIONS (LMX_semantics #transfer-labels): «In CODE a head that names nothing, whose only field is a loop or a `retryable` block, gives that region its name;
        # `break`, `continue`, `redo` and `retry` with that name select it.» The label is told by the build of the record alone. A transfer with a name is a jump to a label of
        # the region: `redo` and `retry` to the one at its head (state_slot_region_from_indent_text_to_int_restart headed, state_slot_indent_text_to_int_restart block), `continue`
        # to one at the end of the body of the loop, `break` to one after the region. Each label is written only where a transfer selects it: a region with none is written as before
        state_slot_to_ref_lmx_label:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the region that the Frame at slot names (the list of its only field), 0 where the Frame is no label: its head names nothing, and its only field is a `while:`, a `for:`,
            # an `each:` or a `retryable:`
            region:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) != Printer\field\frame
                    return: 0
                head :@KernelLmx Names\arena_slot\lookup(arena slot)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: head = 0 || Printer\arena_name\composite(arena head) != 0 || holder = 0 || length(holder) != 1U
                    return: 0
                only :@@ (cast: (@@) holder\storage)
                if: Printer\arena_place\field(arena only) != Printer\field\frame || only@ = 0
                    return: 0
                kind :@KernelLmx Names\arena_slot\lookup(arena only)
                if: kind = 0 || Walk\lmx_text_to_int\among(kind "while for each retryable") = 0
                    return: 0
                if: Walk\state_slot_to_ref_lmx_label\nameless(state slot) = 0
                    return: 0
                return: (cast: (@KernelLmx) only@)
            # the head of the Frame at slot, where it names nothing: no word of the language, no Structure that the program declares, and no place that is
            # seen where the record stands; 0 where it names something
            nameless:
                arena :@KernelArena state\arena
                head :@KernelLmx Names\arena_slot\lookup(arena slot)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: Printer\arena_place\field(arena slot) != Printer\field\frame || head = 0 || Printer\arena_name\composite(arena head) != 0 || holder = 0 || holder\parent = 0
                    return: 0
                if: Operations\list_name_to_ref_sign\row(state\ops head) != 0 || Walk\lmx_text_to_int\among(head "if else while for until return break continue := throw catch L2 retryable") != 0
                    return: 0
                # a Structure that the program declares under this name makes the record its call («A declared name keeps its meaning», LMX_semantics #transfer-labels)
                if: Walk\state_from_code_slot_name_to_int_label\declared(state state\method 1 slot head) != 0
                    return: 0
                above :@KernelLmx holder\parent
                kept_list :@KernelLmx state\list
                kept_index :size_t state\index
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                kept_rule :@char state\rule
                met :c.NameHit sys.c\zero(c.NameHit)
                state\list := above
                state\index := Records\arena_list_child_to_size_t\position(arena above holder)
                state\wanted := head
                hit :int Walk\state_into_to_int\find(state @met)
                state\list := kept_list
                state\index := kept_index
                state\wanted := kept_wanted
                state\found := kept_found
                state\rule := kept_rule
                if: hit != 0
                    return: 0
                return: head
            # the body of a loop with a postcondition, where the Frame at slot is the block that the `until:` after it takes (the author, 7 December: «семантически никто не
            # мешает прицепить к нему предыдущий блок», LMX_blog/2026-12-07-until-like-end.md): the list of the Frame; 0 where it is no such block
            until_body:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: Printer\arena_place\field(arena slot) != Printer\field\frame || holder = 0 || holder\parent = 0
                    return: 0
                above :@KernelLmx holder\parent
                at :size_t Records\arena_list_child_to_size_t\position(arena above holder)
                cells :@@ (cast: (@@) above\storage)
                if: at + 1U >= length(above) || cells + at != slot
                    return: 0
                if: Printer\arena_place\field(arena cells + at + 1U) != Printer\field\frame || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cells + at + 1U) "until") = 0 || Walk\state_closed_to_int\block(state slot) = 0
                    return: 0
                return: holder
        ---
        state_from_code_slot_name_to_int_label:
            state :@WalkState
            from :@KernelLmx
            code :int
            slot :@@
            name :@KernelLmx
            return: int
            # 1 where a level from `from` up to the root declares the name: a Frame of that name among its cells (the root's own cells past the kernel's), other than the record at
            # slot and the records that have the build of a label, whatever its body holds; or a Structure that a level of DATA below the root holds or an `import` of it exposes
            # (state_holder_name_to_ref_lmx level, which the call of a bare name asks). `code` is 1 where `from` is a level of CODE, whose records are statements
            declared:
                arena :@KernelArena state\arena
                level :@KernelLmx from
                while: level != 0
                    cells :@@ (cast: (@@) level\storage)
                    at :size_t 0U
                    if: level\parent = 0
                        at := state\arena\system_end
                    while: at < length(level)
                        if: cells + at != slot && Printer\arena_place\field(arena cells + at) = Printer\field\frame && Names\arena_slot\lookup(arena cells + at) = name && Walk\state_list_at_to_int_label\built(state level at) = 0
                            return: 1
                        at := at + 1U
                    level := level\parent
                kept_named :int state\named
                kept_twice :int state\twice
                answer :int 0
                level := from
                if: code != 0 && level != 0
                    level := level\parent
                while: answer = 0 && level != 0 && level\parent != 0
                    Walk\state_holder_name_to_ref_lmx\level(state level name)
                    if: state\named != 0
                        answer := 1
                    level := level\parent
                state\named := kept_named
                state\twice := kept_twice
                return: answer
        ---
        state_list_at_to_int_label:
            state :@WalkState
            list :@KernelLmx
            at :size_t
            return: int
            # 1 where the cell numbered at of the list has the build of a label, whatever its head names: a Frame whose only field is a loop or a `retryable:` block, or a Frame
            # that stands before an `until:`
            built:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                if: Printer\arena_place\field(arena cells + at) != Printer\field\frame || cells[at] = 0
                    return: 0
                if: at + 1U < length(list) && Printer\arena_place\field(arena cells + at + 1U) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cells + at + 1U) "until") != 0
                    return: 1
                holder :@KernelLmx (cast: (@KernelLmx) cells[at])
                if: length(holder) != 1U || Printer\arena_place\field(arena (cast: (@@) holder\storage)) != Printer\field\frame
                    return: 0
                kind :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) holder\storage))
                if: kind = 0
                    return: 0
                return: Walk\lmx_text_to_int\among(kind "while for each retryable")
        ---
        state_region_to_ref_lmx_label:
            state :@WalkState
            region :@KernelLmx
            return: @KernelLmx
            # the name of the region, 0 where no head names it. A loop or a `retryable:` block is named by the head whose only field it is; the body of a loop with a postcondition
            # is named by its own head
            of:
                arena :@KernelArena state\arena
                if: region = 0 || region = state\method || region\parent = 0
                    return: 0
                holder :@KernelLmx region\parent
                own :@@ (cast: (@@) holder\storage) + Records\arena_list_child_to_size_t\position(arena holder region)
                if: Walk\state_slot_to_ref_lmx_label\until_body(state own) = region
                    # a body whose head has one field, a loop or a `retryable:` block: both regions bear the name, the inner one stands around every statement of the body, and a
                    # transfer takes the nearest (fable_pc, 26 December); the loop with the postcondition is then named by a head written over the body
                    if: Walk\state_slot_to_ref_lmx_label\region(state own) != 0
                        return: 0
                    return: Walk\state_slot_to_ref_lmx_label\nameless(state own)
                if: holder = state\method || holder\parent = 0 || length(holder) != 1U
                    return: 0
                above :@KernelLmx holder\parent
                cell :@@ (cast: (@@) above\storage) + Records\arena_list_child_to_size_t\position(arena above holder)
                if: Walk\state_slot_to_ref_lmx_label\region(state cell) != region
                    return: 0
                return: Names\arena_slot\lookup(arena cell)
        ---
        state_region_to_int_label:
            state :@WalkState
            region :@KernelLmx
            return: int
            # 1 where the region is a loop, 0 where it is a `retryable:` block
            loop:
                arena :@KernelArena state\arena
                if: region = 0 || region\parent = 0
                    return: 1
                own :@@ (cast: (@@) region\parent\storage) + Records\arena_list_child_to_size_t\position(arena region\parent region)
                head :@KernelLmx Names\arena_slot\lookup(arena own)
                if: head != 0 && Printer\arena_name_word\equals(arena head "retryable") != 0
                    return: 0
                return: 1
        ---
        state_label_to_ref_lmx_label:
            state :@WalkState
            label :@KernelLmx
            return: @KernelLmx
            # the region of that name around the statement being written, the nearest one («The label is visible from the text inside its region»); 0 where none stands there
            around:
                level :@KernelLmx state\list
                while: level != 0 && state\method != 0 && level != state\method
                    if: (cast: (@byte) Walk\state_region_to_ref_lmx_label\of(state level)) = (cast: (@byte) label)
                        return: level
                    level := level\parent
                return: 0
        ---
        state_list_at_label_word_to_int_label:
            state :@WalkState
            list :@KernelLmx
            at :size_t
            label :@KernelLmx
            word :@char
            return: int
            # 1 where the cells of the list, from the one numbered at, hold the transfer `word: label` that selects the region of that name around them: a region of the same name
            # inside takes those that stand in it
            asked:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                number :size_t at
                while: number < length(list)
                    field :int Printer\arena_place\field(arena cells + number)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + number)
                    if: field = Printer\field\frame && name != 0 && cells[number] != 0 && Printer\arena_name_word\equals(arena name word) != 0
                        inside :@KernelLmx (cast: (@KernelLmx) cells[number])
                        if: length(inside) = 1U && Printer\arena_place\field(arena (cast: (@@) inside\storage)) = Printer\field\atom && (cast: (@byte) Names\arena_slot\lookup(arena (cast: (@@) inside\storage))) = (cast: (@byte) label)
                            return: 1
                    if: (field = Printer\field\frame || field = Printer\field\group) && cells[number] != 0
                        if: (cast: (@byte) name) != (cast: (@byte) label) || Walk\state_slot_to_ref_lmx_label\region(state cells + number) = 0
                            if: Walk\state_list_at_label_word_to_int_label\asked(state (cast: (@KernelLmx) cells[number]) 0U label word) != 0
                                return: 1
                    number := number + 1U
                return: 0
        ---
        state_region_from_indent_text_to_int_label:
            state :@WalkState
            region :@KernelLmx
            from :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the end of the body of a loop: where a `continue: name` selects the loop, the label it jumps to. «After `continue` the loop proceeds as if execution had reached the end
            # of the body»
            ended:
                label :@KernelLmx Walk\state_region_to_ref_lmx_label\of(state region)
                if: label = 0 || Walk\state_list_at_label_word_to_int_label\asked(state region from label "continue") = 0
                    return: 0
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "l1_label(lm_next") != 0 || Walk\state_region_kind_text_to_int_restart\way(state region 0 text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
            # after a region: where a `break: name` selects it, the label that the transfer jumps to
            left:
                label :@KernelLmx Walk\state_region_to_ref_lmx_label\of(state region)
                if: label = 0 || Walk\state_list_at_label_word_to_int_label\asked(state region from label "break") = 0
                    return: 0
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "l1_label(lm_done") != 0 || Walk\state_region_kind_text_to_int_restart\way(state region 0 text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
        ---
        state_slot_indent_text_to_int_label:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # the statement `name: <region>`: the region is written as it stands; where a `break: name` selects it, the label that the transfer jumps to stands after it
            headed:
                arena :@KernelArena state\arena
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                inner :@@ (cast: (@@) body\storage)
                region :@KernelLmx (cast: (@KernelLmx) inner@)
                kept_list :@KernelLmx state\list
                kept_index :size_t state\index
                state\list := body
                state\index := 0U
                outcome :int Walk\state_slot_indent_text_to_int\statement(state inner indent text)
                state\list := kept_list
                state\index := kept_index
                if: outcome != 0
                    return: outcome
                return: Walk\state_region_from_indent_text_to_int_label\left(state region 0U indent text)
            # the statement `break: name`, `continue: name`, `redo: name` or `retry: name`: the jump to the label of the region of that name. «Both `continue` and `redo` require a
            # loop, and `retry` requires a `retryable` block … A transfer with no valid target is an error»
            jumped:
                arena :@KernelArena state\arena
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                inner :@@ (cast: (@@) body\storage)
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                label :@KernelLmx Names\arena_slot\lookup(arena inner)
                region :@KernelLmx 0
                if: label != 0 && state\list != 0 && (cast: (@@) state\list\storage) + state\index = slot
                    region := Walk\state_label_to_ref_lmx_label\around(state label)
                state\wanted := label
                if: region = 0
                    return: Walk\state_rule_to_int\refuse(state "the transfer has no valid target: no loop and no retryable block of this name stands around it (LMX_semantics #transfer-labels)")
                looped :int Walk\state_region_to_int_label\loop(state region)
                if: looped = 0 && Walk\lmx_text_to_int\among(word "continue redo") != 0
                    return: Walk\state_rule_to_int\refuse(state "the transfer has no valid target: continue and redo require a loop, and the region of this name is a retryable block (LMX_semantics #transfer-labels)")
                if: looped != 0 && Walk\lmx_text_to_int\among(word "retry") != 0
                    return: Walk\state_rule_to_int\refuse(state "the transfer has no valid target: retry requires a retryable block, and the region of this name is a loop (LMX_semantics #transfer-labels)")
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "l1_jump(")
                if: Walk\lmx_text_to_int\among(word "redo") != 0
                    LowerOut\text_word_to_int\add(text "lm_redo")
                if: Walk\lmx_text_to_int\among(word "retry") != 0
                    LowerOut\text_word_to_int\add(text "lm_retry")
                if: Walk\lmx_text_to_int\among(word "continue") != 0
                    LowerOut\text_word_to_int\add(text "lm_next")
                if: Walk\lmx_text_to_int\among(word "break") != 0
                    LowerOut\text_word_to_int\add(text "lm_done")
                if: Walk\state_region_kind_text_to_int_restart\way(state region 0 text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
        ---
''')
w.write()
print('applied labels: layout.lm2 walk.lm2')

# ---------------------------------------------------------------- the interpreter
i = File(K/'interpreter.lm2')

# 1. the four transfers with a name
i.after('''            redone :int 11
            retried :int 12
''', '''            # the same four with a label, on their way out to the region of that name (state flow_label): a region of another name, or of none, passes them on
            broken_to :int 13
            continued_to :int 14
            redone_to :int 15
            retried_to :int 16
''')

# 2. what a region does with a transfer that bears its name
i.before('''        state_frame_to_int:
''', r'''        # A TRANSFER WITH A LABEL AT A REGION (LMX_semantics #transfer-labels): the one that bears the name of the region is the transfer itself there. «Both `continue` and `redo`
        # require a loop, and `retry` requires a `retryable` block … A transfer with no valid target is an error.» mine: the name of the region, 0 where it has none; loop: 1 a
        # loop, 0 a `retryable:` block, which a `break` with its name leaves (what follows the block runs next)
        state_flow_mine_loop_to_int:
            state :@InterpreterState
            flow :int
            mine :@KernelLmx
            loop :int
            return: int
            taken:
                if: flow < Interpreter\flows\broken_to || flow > Interpreter\flows\retried_to || mine = 0 || state\flow_label != mine
                    return: flow
                state\flow_label := 0
                if: loop != 0
                    if: flow = Interpreter\flows\broken_to
                        return: Interpreter\flows\broken
                    if: flow = Interpreter\flows\continued_to
                        return: Interpreter\flows\continued
                    if: flow = Interpreter\flows\redone_to
                        return: Interpreter\flows\redone
                    return: Interpreter\state_rule_to_int\refuse(state "the transfer has no valid target: retry requires a retryable block, and the region of this name is a loop (LMX_semantics #transfer-labels)")
                if: flow = Interpreter\flows\broken_to
                    return: Interpreter\flows\next
                if: flow = Interpreter\flows\retried_to
                    return: Interpreter\flows\retried
                return: Interpreter\state_rule_to_int\refuse(state "the transfer has no valid target: continue and redo require a loop, and the region of this name is a retryable block (LMX_semantics #transfer-labels)")
        ---
''')

# 3. the statements: a transfer with a name, and the head that names a region
i.before(r'''                if: word != 0 && Printer\arena_place\field(arena slot) = Printer\field\atom && Printer\arena_name_word\equals(arena word "redo") != 0
''', r'''                if: word != 0 && Printer\arena_place\field(arena slot) = Printer\field\frame && Walk\lmx_text_to_int\among(word "break continue redo retry") != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    aimed_cell :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                    if: Printer\arena_place\field(arena aimed_cell) = Printer\field\atom && Names\arena_slot\lookup(arena aimed_cell) != 0
                        state\flow_label := Names\arena_slot\lookup(arena aimed_cell)
                        if: Printer\arena_name_word\equals(arena word "break") != 0
                            return: Interpreter\flows\broken_to
                        if: Printer\arena_name_word\equals(arena word "continue") != 0
                            return: Interpreter\flows\continued_to
                        if: Printer\arena_name_word\equals(arena word "redo") != 0
                            return: Interpreter\flows\redone_to
                        return: Interpreter\flows\retried_to
                # a head that names nothing, whose only field is a loop or a `retryable` block, gives that region its name (LMX_semantics #transfer-labels): the region reads the name
                # at its entry
                if: word != 0 && Printer\arena_place\field(arena slot) = Printer\field\frame && Printer\arena_name\composite(arena word) = 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    named_cell :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                    named_kind :@KernelLmx Names\arena_slot\lookup(arena named_cell)
                    labelling :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    if: Printer\arena_place\field(arena named_cell) = Printer\field\frame && named_kind != 0 && Walk\lmx_text_to_int\among(named_kind "while for each retryable") != 0 && labelling != 0 && Operations\list_name_to_ref_sign\row(labelling\ops word) = 0 && Walk\lmx_text_to_int\among(word "if else while for until return break continue := throw catch L2 retryable") = 0 && Walk\state_from_code_slot_name_to_int_label\declared(labelling labelling\method 0 slot word) = 0 && Interpreter\state_name_to_ref_ref\visible(state word) = 0
                        state\region_label := word
                        named_flow :int Interpreter\state_slot_to_int\statement(state named_cell)
                        state\region_label := 0
                        return: named_flow
''')

# 4. the regions: each reads its name at its entry, and takes the transfers that bear it
i.swap(r'''                    again :int Interpreter\flows\retried
                    while: again = Interpreter\flows\retried
                        again := Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) slot@))
                    return: again
''', r'''                    named_block :@KernelLmx state\region_label
                    state\region_label := 0
                    again :int Interpreter\flows\retried
                    while: again = Interpreter\flows\retried
                        again := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) slot@)) named_block 0)
                    return: again
''')
i.swap(r'''            looped:
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 2U
''', r'''            looped:
                named_loop :@KernelLmx state\region_label
                state\region_label := 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 2U
''')
i.swap(r'''                    flow := Interpreter\state_slot_to_int\bodied(state cells + 1U)
                    while: flow = Interpreter\flows\redone
                        flow := Interpreter\state_slot_to_int\bodied(state cells + 1U)
''', r'''                    flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 1U) named_loop 1)
                    while: flow = Interpreter\flows\redone
                        flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 1U) named_loop 1)
''')
i.swap(r'''            stepped_through:
                arena :@KernelArena state\arena
''', r'''            stepped_through:
                named_loop :@KernelLmx state\region_label
                state\region_label := 0
                arena :@KernelArena state\arena
''')
i.swap(r'''                    flow := Interpreter\state_slot_to_int\bodied(state cells + 3U)
                    while: flow = Interpreter\flows\redone
                        flow := Interpreter\state_slot_to_int\bodied(state cells + 3U)
''', r'''                    flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 3U) named_loop 1)
                    while: flow = Interpreter\flows\redone
                        flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 3U) named_loop 1)
''')
i.swap(r'''            eached:
                arena :@KernelArena state\arena
''', r'''            eached:
                named_loop :@KernelLmx state\region_label
                state\region_label := 0
                arena :@KernelArena state\arena
''')
i.swap(r'''                        flow := Interpreter\state_slot_to_int\statement(state cells + part)
                        part := part + 1U
                        if: flow = Interpreter\flows\redone
''', r'''                        flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\statement(state cells + part) named_loop 1)
                        part := part + 1U
                        if: flow = Interpreter\flows\redone
''')

i.before(r"""                        met :int 0
                        while: met = 0
""", r"""                        # the head of the body names the loop; where its one field is a loop or a `retryable:` block, the name is that region's (the nearest one around every
                        # statement of the body), which reads it at its entry
                        until_label :@KernelLmx 0
                        until_inner :@KernelLmx 0
                        if: closed != 0 && Printer\arena_place\field(state\arena cells + at - 1U) = Printer\field\frame
                            until_head :@KernelLmx Names\arena_slot\lookup(state\arena cells + at - 1U)
                            until_asking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                            if: until_head != 0 && Printer\arena_name\composite(state\arena until_head) = 0 && until_asking != 0 && Walk\state_from_code_slot_name_to_int_label\declared(until_asking until_asking\method 0 cells + at - 1U until_head) = 0 && Interpreter\state_name_to_ref_ref\visible(state until_head) = 0
                                until_label := until_head
                                until_body :@KernelLmx (cast: (@KernelLmx) cells[at - 1U])
                                if: length(until_body) = 1U && Printer\arena_place\field(state\arena (cast: (@@) until_body\storage)) = Printer\field\frame && Names\arena_slot\lookup(state\arena (cast: (@@) until_body\storage)) != 0 && Walk\lmx_text_to_int\among(Names\arena_slot\lookup(state\arena (cast: (@@) until_body\storage)) "while for each retryable") != 0
                                    until_inner := until_head
                                    until_label := 0
""")
i.swap(r"""                                round :int Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) cells[at - 1U]))
                                while: round = Interpreter\flows\redone
                                    round := Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) cells[at - 1U]))
""", r"""                                state\region_label := until_inner
                                round :int Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) cells[at - 1U])) until_label 1)
                                while: round = Interpreter\flows\redone
                                    state\region_label := until_inner
                                    round := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) cells[at - 1U])) until_label 1)
                                state\region_label := 0
""")

# 5. a transfer that leaves a body handed to a method: the words of the translator
i.swap(r'''                            state\frame := caller_frame
                            if: ran = Interpreter\flows\leaving
''', r'''                            state\frame := caller_frame
                            if: ran >= Interpreter\flows\redone && ran <= Interpreter\flows\retried_to
                                state\flow_label := 0
                                return: Interpreter\state_rule_to_int\refuse(state "a labelled transfer, redo and retry in a piece are not written in this slice")
                            if: ran = Interpreter\flows\leaving
''')

# 6. a transfer with a name that reaches the end of its call met no region of that name
i.before(r'''                        if: flow = Interpreter\flows\redone
                            flow := Interpreter\state_rule_to_int\refuse(state "redo requires a loop around it (LMX_semantics :1744)")
''', r'''                        if: flow >= Interpreter\flows\broken_to && flow <= Interpreter\flows\retried_to
                            state\flow_label := 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the transfer has no valid target: no loop and no retryable block of this name stands around it (LMX_semantics #transfer-labels)")
''')
i.write()
print('applied labels: interpreter.lm2')

# ---------------------------------------------------------------- the programs of the checks and their rows
HERE = pathlib.Path(__file__).resolve().parent
PROGRAMS = TREE/'lmx-dev/kernel-3/programs'
rows = [r for r in (HERE/'label-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1].split('/')[-1]
    # in a checkout of tools/k3_work.sh the programs of this folder lie in the tree already
    if (HERE/'kernel-3/programs'/f).is_file():
        (PROGRAMS/f).write_bytes((HERE/'kernel-3/programs'/f).read_bytes().replace(b'\r\n', b'\n'))
    assert (PROGRAMS/f).is_file(), f
p = TREE/'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {l.split('\t')[0] for l in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('label rows written:', len(rows))
