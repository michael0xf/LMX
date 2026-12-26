#!/usr/bin/env python3
# `retryable`, `retry` and `redo` with no label (html/LMX_semantics.en.md 10.1 :1732-1744 and 10.4 :1888-1901), both roads: the translator's walk and the interpreter.
# usage: python3 -I apply_restart.py TREE        TREE holds lmx-dev/kernel-3 and tools/lmx_dev (a checkout of tools/k3_work.sh)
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

    def swap(self, old, new):
        self.once(old)
        self.s = self.s.replace(old, new)

    def write(self):
        self.path.write_bytes(self.s.replace('\n', self.nl).encode('utf-8'))


# ---------------------------------------------------------------- the translator's walk
w = File(K/'walk.lm2')

# 1. the bare words `redo` and `retry` as statements
w.before(r'''                    if: name != 0 && Walk\lmx_text_to_int\among(word "break continue return") != 0
''', r'''                    if: name != 0 && Walk\lmx_text_to_int\among(word "redo retry") != 0
                        return: Walk\state_slot_indent_text_to_int_restart\jumped(state slot indent text)
''')

# 2. `retryable:` and its body
w.before(r'''                if: said = Builder\cells\word_l2
                    LowerOut\text_count_to_int\spaces(text indent)
''', r'''                if: name != 0 && Printer\arena_name_word\equals(arena name "retryable") != 0
                    return: Walk\state_slot_indent_text_to_int_restart\block(state slot indent text)
''')

# 3. the head of the body of each loop: the label of a `redo` that selects it
w.before(r'''                        polled :int Walk\state_slot_indent_text_to_int\polled(state slot indent + 4U text)
''', r'''                        redone :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state 0 body 1U indent + 4U text)
                        if: redone != 0
                            return: redone
''')
w.before(r'''                    at :size_t 3U
                    while: at < length(body)
''', r'''                    redone_for :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state slot body 3U depth + 4U text)
                    if: redone_for != 0
                        return: redone_for
''')
w.before(r'''                    at :size_t 0U
                    while: at < ends
''', r'''                    redone_until :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state slot repeated 0U indent + 4U text)
                    if: redone_until != 0
                        return: redone_until
''')
w.before(r'''                at :size_t 2U
                while: at < length(body)
                    state\list := body
                    state\index := at
                    written_line :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
''', r'''                redone_each :int Walk\state_slot_region_from_indent_text_to_int_restart\headed(state slot body 2U depth + 4U text)
                if: redone_each != 0
                    return: redone_each
''')

# 4. a `retryable:` block is a word of the language, not a block that an `until:` after it takes
w.swap('among(head "if else while for until return break continue := throw catch L2")',
       'among(head "if else while for until return break continue := throw catch L2 retryable")')

# 5. the writers of the restarts
w.before('''        state_whole_to_int:
''', r'''        # RESTARTS (LMX_semantics 10.4 and the table of the transfers, :1732-1736). `retry` restarts the nearest `retryable` block around it, `redo` the body of one turn of the nearest
        # loop: «A nested loop does not intercept `retry`, and a `retryable` block does not intercept loop transfers» (:1742). Both are jumps inside one call: «Both `redo` and `retry`
        # preserve the current working values in the same call» (:1899). A region that such a word selects has a label at its head (l1_label), and the word is the jump to it (l1_jump).
        # The label is named by the way from the method down to the region, the number of each cell on the way: the head of the region and every restart in it write the same name, and
        # the walk keeps no state for it. kind: 1 `redo` and a loop, 2 `retry` and a `retryable` block
        state_list_at_kind_to_int_restart:
            state :@WalkState
            list :@KernelLmx
            at :size_t
            kind :int
            return: int
            # 1 where the cell numbered at of the list is a region of the kind: a `retryable:` block; a `while:`, a `for:` or an `each:`; a block that the `until:` after it takes as its body
            region:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                field :int Printer\arena_place\field(arena cells + at)
                name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                if: kind = 2
                    return: (cast: (int) (field = Printer\field\frame && name != 0 && Printer\arena_name_word\equals(arena name "retryable") != 0))
                if: field = Printer\field\frame && name != 0 && Walk\lmx_text_to_int\among(name "while for each") != 0
                    return: 1
                if: at + 1U < length(list) && Printer\arena_place\field(arena cells + at + 1U) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cells + at + 1U) "until") != 0 && Walk\state_closed_to_int\block(state cells + at) != 0
                    return: 1
                return: 0
            # 1 where the cells of the list, from the one numbered at, hold the bare word that selects the region whose body they are: a region of the same kind inside takes its own
            held:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                number :size_t at
                while: number < length(list)
                    field :int Printer\arena_place\field(arena cells + number)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + number)
                    if: field = Printer\field\atom && name != 0
                        if: (kind = 1 && Printer\arena_name_word\equals(arena name "redo") != 0) || (kind = 2 && Printer\arena_name_word\equals(arena name "retry") != 0)
                            return: 1
                    if: (field = Printer\field\frame || field = Printer\field\group) && cells[number] != 0 && Walk\state_list_at_kind_to_int_restart\region(state list number kind) = 0
                        if: Walk\state_list_at_kind_to_int_restart\held(state (cast: (@KernelLmx) cells[number]) 0U kind) != 0
                            return: 1
                    number := number + 1U
                return: 0
        ---
        state_kind_to_ref_lmx_restart:
            state :@WalkState
            kind :int
            return: @KernelLmx
            # the region that a bare restart in the statement being written selects: the nearest one of its kind around the statement in the text of the method; 0 where none stands there
            around:
                level :@KernelLmx state\list
                while: level != 0 && state\method != 0
                    if: level = state\method
                        # the whole body of a method is the loop where an `until:` with no block before it closes it (state_whole_to_int loop)
                        if: kind = 1
                            kept :@KernelLmx state\list
                            state\list := state\method
                            whole :int Walk\state_whole_to_int\loop(state)
                            state\list := kept
                            if: whole = 1
                                return: level
                        return: 0
                    above :@KernelLmx level\parent
                    if: above = 0
                        return: 0
                    cells :@@ (cast: (@@) above\storage)
                    at :size_t 0U
                    while: at < length(above) && (cast: (@byte) cells[at]) != (cast: (@byte) level)
                        at := at + 1U
                    if: at = length(above)
                        return: 0
                    if: Walk\state_list_at_kind_to_int_restart\region(state above at kind) != 0
                        return: level
                    level := above
                return: 0
        ---
        state_region_kind_text_to_int_restart:
            state :@WalkState
            region :@KernelLmx
            kind :int
            text :@LowerText
            return: int
            # the numbers of the cells on the way from the method down to the region, each after `_`; 0, or 2 where memory is short or the region does not stand in the method
            way:
                if: region = state\method
                    return: 0
                above :@KernelLmx region\parent
                if: above = 0
                    return: 2
                if: Walk\state_region_kind_text_to_int_restart\way(state above kind text) != 0
                    return: 2
                cells :@@ (cast: (@@) above\storage)
                at :size_t 0U
                while: at < length(above) && (cast: (@byte) cells[at]) != (cast: (@byte) region)
                    at := at + 1U
                if: at = length(above) || LowerOut\text_char_to_int\put(text '_') != 0 || LowerOut\text_number_to_int\write(text at) != 0
                    return: 2
                return: 0
            # the name of the label of the region
            named:
                if: kind = 1 && LowerOut\text_word_to_int\add(text "lm_redo") != 0
                    return: 2
                if: kind = 2 && LowerOut\text_word_to_int\add(text "lm_retry") != 0
                    return: 2
                return: Walk\state_region_kind_text_to_int_restart\way(state region kind text)
        ---
        state_slot_region_from_indent_text_to_int_restart:
            state :@WalkState
            slot :@@
            region :@KernelLmx
            from :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the head of the body of a loop, whose cells are those of the region from the one numbered `from`: where a `redo` selects the loop, the label it jumps to. «With `redo`, execution
            # returns to the start of the same body. The step, element retrieval and condition test all lie outside it» (:1740). slot: the statement of the loop, whose weight the count of the
            # work of the Thread takes after the label, as at the head of the body of a `while:` (a body that is done again every time is a loop); 0 where the writer of the loop counts itself
            headed:
                if: Walk\state_list_at_kind_to_int_restart\held(state region from 1) = 0
                    return: 0
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "l1_label(") != 0 || Walk\state_region_kind_text_to_int_restart\named(state region 1 text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                if: slot = 0
                    return: 0
                return: Walk\state_slot_indent_text_to_int\polled(state slot indent text)
        ---
        state_slot_indent_text_to_int_restart:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # `retryable:` and its body: «On reaching the end of the block, execution proceeds normally» (:1891), a plain block. Where a `retry` selects it, its head has the label that the
            # restart jumps to, and the work of the Thread is counted there as at the head of the body of a `while:`
            block:
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "if: 1\n") != 0
                    return: 2
                if: Walk\state_list_at_kind_to_int_restart\held(state body 0U 2) != 0
                    LowerOut\text_count_to_int\spaces(text indent + 4U)
                    if: LowerOut\text_word_to_int\add(text "l1_label(") != 0 || Walk\state_region_kind_text_to_int_restart\named(state body 2 text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                        return: 2
                    polled :int Walk\state_slot_indent_text_to_int\polled(state slot indent + 4U text)
                    if: polled != 0
                        return: polled
                return: Walk\state_slot_indent_text_to_int\cells(state slot indent + 4U text)
            # the bare word `redo` or `retry`: the jump to the label of the region it selects. «Both `continue` and `redo` require a loop, and `retry` requires a `retryable` block … A transfer
            # with no valid target is an error» (:1744)
            jumped:
                arena :@KernelArena state\arena
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                kind :int 1
                if: Printer\arena_name_word\equals(arena name "retry") != 0
                    kind := 2
                region :@KernelLmx 0
                if: state\list != 0 && (cast: (@@) state\list\storage) + state\index = slot
                    region := Walk\state_kind_to_ref_lmx_restart\around(state kind)
                if: region = 0
                    state\wanted := name
                    if: kind = 2
                        return: Walk\state_rule_to_int\refuse(state "retry requires a retryable block around it (LMX_semantics :1744)")
                    return: Walk\state_rule_to_int\refuse(state "redo requires a loop around it (LMX_semantics :1744)")
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "l1_jump(") != 0 || Walk\state_region_kind_text_to_int_restart\named(state region kind text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
        ---
''')
w.write()
print('applied restart: walk.lm2')

# ---------------------------------------------------------------- the interpreter
i = File(K/'interpreter.lm2')

# 1. two flows beside `broken` and `continued`
i.swap('''            supplied :int 10
''', '''            supplied :int 10
            # `redo` and `retry` on their way out to the body of the loop, or to the `retryable:` block, that runs again (LMX_semantics :1732-1744); no call passes them on
            redone :int 11
            retried :int 12
''')

# 2. the words, and the block that a `retry` restarts
i.before(r'''                if: word != 0 && Printer\arena_name_word\equals(arena word "break") != 0
''', r'''                if: word != 0 && Printer\arena_place\field(arena slot) = Printer\field\atom && Printer\arena_name_word\equals(arena word "redo") != 0
                    return: Interpreter\flows\redone
                if: word != 0 && Printer\arena_place\field(arena slot) = Printer\field\atom && Printer\arena_name_word\equals(arena word "retry") != 0
                    return: Interpreter\flows\retried
                # `retryable:` (LMX_semantics 10.4): «On reaching the end of the block, execution proceeds normally … `retry` restarts the block». The block is left as any block is, its places
                # with it, and walked again; «a `retryable` block does not intercept loop transfers» (:1742), so every other flow goes on outward
                if: word != 0 && Printer\arena_place\field(arena slot) = Printer\field\frame && Printer\arena_name_word\equals(arena word "retryable") != 0
                    again :int Interpreter\flows\retried
                    while: again = Interpreter\flows\retried
                        again := Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) slot@))
                    return: again
''')

# 3. the loops: «With `redo`, execution returns to the start of the same body. The step, element retrieval and condition test all lie outside it» (:1740)
i.swap(r'''                    flow := Interpreter\state_slot_to_int\bodied(state cells + 1U)
                    if: flow = Interpreter\flows\broken
                        return: Interpreter\flows\next
''', r'''                    flow := Interpreter\state_slot_to_int\bodied(state cells + 1U)
                    while: flow = Interpreter\flows\redone
                        flow := Interpreter\state_slot_to_int\bodied(state cells + 1U)
                    if: flow = Interpreter\flows\broken
                        return: Interpreter\flows\next
''')
i.swap(r'''                    flow := Interpreter\state_slot_to_int\bodied(state cells + 3U)
''', r'''                    flow := Interpreter\state_slot_to_int\bodied(state cells + 3U)
                    while: flow = Interpreter\flows\redone
                        flow := Interpreter\state_slot_to_int\bodied(state cells + 3U)
''')
i.swap(r'''                    part :size_t 2U
                    while: flow = Interpreter\flows\next && part < length(holder)
                        flow := Interpreter\state_slot_to_int\statement(state cells + part)
                        part := part + 1U
''', r'''                    part :size_t 2U
                    while: flow = Interpreter\flows\next && part < length(holder)
                        flow := Interpreter\state_slot_to_int\statement(state cells + part)
                        part := part + 1U
                        if: flow = Interpreter\flows\redone
                            flow := Interpreter\flows\next
                            part := 2U
''')
i.swap(r'''                                round :int Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) cells[at - 1U]))
''', r'''                                round :int Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) cells[at - 1U]))
                                while: round = Interpreter\flows\redone
                                    round := Interpreter\state_structure_to_int\walked(state (cast: (@KernelLmx) cells[at - 1U]))
''')
i.before(r'''                    if: whole != 0 && flow = Interpreter\flows\continued
''', r'''                    if: whole != 0 && flow = Interpreter\flows\redone
                        at := 0U
                        taken := -1
                        continue
''')

# 4. «A transfer with no valid target is an error» (:1744): the flow that reaches the end of its call met no region of its kind
i.before(r'''                        if: flow != Interpreter\flows\returned && flow != Interpreter\flows\refused && flow != Interpreter\flows\memory && flow != Interpreter\flows\thrown && flow != Interpreter\flows\supplied && flow != Interpreter\flows\leaving && flow != Interpreter\flows\ended
''', r'''                        if: flow = Interpreter\flows\redone
                            flow := Interpreter\state_rule_to_int\refuse(state "redo requires a loop around it (LMX_semantics :1744)")
                        if: flow = Interpreter\flows\retried
                            flow := Interpreter\state_rule_to_int\refuse(state "retry requires a retryable block around it (LMX_semantics :1744)")
''')
i.write()
print('applied restart: interpreter.lm2')

# ---------------------------------------------------------------- the programs of the checks and their rows
HERE = pathlib.Path(__file__).resolve().parent
PROGRAMS = TREE/'lmx-dev/kernel-3/programs'
rows = [r for r in (HERE/'restart-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('restart rows written:', len(rows))
