#!/usr/bin/env python3
# `yield` in the translator, the first slice (html/LMX_semantics.en.md 10.4 :1903-1905; dev/k3-actors/fable/SUSPENSION-20261226.md). After apply_restart.py:
#     python3 -I apply_restart.py TREE && python3 -I apply_yield.py TREE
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

    def write(self):
        self.path.write_bytes(self.s.replace('\n', self.nl).encode('utf-8'))


# ---------------------------------------------------------------- the arena of a Thread holds its suspended activations
# The list hangs on the record of the arena, not on a cell of the Thread: it is frame, not graph, and `sys.toLmx`, `length` and a comparison of the Thread do not see it
# (FROM-OPUS, 26 December 12:51, condition 5)
f = File(K/'layout.lm2')
f.after('''            waits :@
            wait_last :ulonglong
''', '''            # the suspended activations of the Thread of this arena (kernel/turn.lm2 occurrence_to_ref_lmx): the first link of their list, 0 where there is none. The
            # collector takes it for a root (kernel/collection.lm2 state_arena waiting)
            suspended :@
''')
f.write()

f = File(K/'arena.lm2')
f.after(r'''                arena\collected := 0U
''', r'''                arena\suspended := 0
''')
f.write()

f = File(K/'collection.lm2')
f.before(r'''                        return: 0
                    ---
                state_box:
''', r'''                        # the suspended activations (kernel/turn.lm2): the links of their list, each with its occurrence and its Array of words
                        if: arena\suspended != 0 && state_value_ref_to_int\push(state (cast: (@) arena\suspended)) != 0
                            return: 1
''')
f.write()

f = File(K/'turn.lm2')
f.before('''        item_now_body_status:
''', r'''        # SUSPENDED ACTIVATIONS (html/LMX_semantics 10.4, #suspension: «`yield` returns a produced value while suspending its activation. The activation retains its inputs,
        # namespace, and working values for resumption. They are neither published into the graph nor reloaded from source on resumption»). What an activation retains is an
        # Array of words of the arena of the Thread that runs it. It hangs on the occurrence of its method (the node of the method in the graph of that Thread) by a link of the
        # list that the field `suspended` of the arena of the Thread holds: a Structure of four cells, the occurrence, the Array, the next link, and the lexical reference that the activation
        # began with. The collector takes the list for a root of that arena, so the Array lives over the end of a turn («A suspended continuation retains its references»),
        # also while its activation runs. It is frame, not graph: nothing of the graph names it.
        # Word 0 of the Array is the number of the `yield` the activation stands at, 0 while it runs and after it has ended; word 1 is the number it went on from, word 2 the
        # lexical reference given back with it; the places follow, two words each. The link stays with its occurrence: a later activation of the occurrence takes the record of one that has ended. The compiled method writes
        # the words and reads them back (walk.lm2 state_slot_indent_text_to_int_yield)
        occurrence_to_ref_lmx:
            occurrence :@KernelLmx
            return: @KernelLmx
            # the link of the occurrence in the list of the Thread that runs, 0 where it has none
            linked:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: arena = 0 || occurrence = 0
                    return: 0
                link :@KernelLmx (cast: (@KernelLmx) arena\suspended)
                while: link != 0
                    cells :@@ (cast: (@@) link\storage)
                    if: (cast: (@byte) cells[0]) = (cast: (@byte) occurrence)
                        return: link
                    link := (cast: (@KernelLmx) cells[2])
                return: 0
            # the suspended activation of the occurrence goes on: its Array, where the number of its `yield` has gone from word 0 into word 1, so that a call of the method made
            # while it runs begins another activation. 0 where the occurrence has no suspended activation
            resumed:
                link :@KernelLmx Turn\occurrence_to_ref_lmx\linked(occurrence)
                if: link = 0
                    return: 0
                kept :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) link\storage))[1])
                words :@size_t (cast: (@size_t) kept\storage)
                if: words[0] = 0U
                    return: 0
                words[1] := words[0]
                words[0] := 0U
                # the lexical reference that the activation began with, which the link keeps («A suspended producer retains its bindings; a later caller of `next` does not
                # replace them», LMX_semantics 17.3)
                words[2] := (cast: (size_t) (cast: (uintptr_t) ((cast: (@@) link\storage))[3]))
                return: kept
        ---
        occurrence_words_lexical_to_ref_lmx:
            occurrence :@KernelLmx
            words :size_t
            lexical :@KernelLmx
            return: @KernelLmx
            # the activation that runs is suspended: the Array of `words` words of the occurrence, made here where it has none, with the lexical reference of the activation in
            # its link. The record of an activation that runs or has ended is taken: what it retained went back to its places when it went on. 0 where memory is short, or
            # where another activation of the occurrence stands suspended: two at once are not written yet
            suspended:
                link :@KernelLmx Turn\occurrence_to_ref_lmx\linked(occurrence)
                if: link != 0
                    held :@@ (cast: (@@) link\storage)
                    standing :@KernelLmx (cast: (@KernelLmx) held[1])
                    if: ((cast: (@size_t) standing\storage))[0] != 0U
                        return: 0
                    if: length(standing) = words
                        held[3] := (cast: (@) lexical)
                        return: standing
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: arena = 0 || occurrence = 0
                    return: 0
                axes :@KernelLmx Arrays\rank_to_ref_lmx\axes(1U)
                if: axes = 0
                    return: 0
                extents :@@ (cast: (@@) axes\storage)
                extents[0] := (cast: (@) Arrays\to_ref_byte\open())
                description :@KernelLmx Types\arena_element_axes\intern(arena Types\arena_to_ref_lmx\size(arena) axes)
                if: description = 0
                    return: 0
                made :@KernelLmx Arrays\arena_description_parent_count_source\create(arena description 0 words 0)
                if: made = 0
                    return: 0
                Memory\destination_value_count\fill(made\storage, 0, words * sizeof(size_t))
                if: link != 0
                    taken :@@ (cast: (@@) link\storage)
                    taken[1] := (cast: (@) made)
                    taken[3] := (cast: (@) lexical)
                    return: made
                hung :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena, arena\root, 4U)
                if: hung = 0
                    return: 0
                hung_cells :@@ (cast: (@@) hung\storage)
                hung_cells[0] := (cast: (@) occurrence)
                hung_cells[1] := (cast: (@) made)
                hung_cells[2] := arena\suspended
                hung_cells[3] := (cast: (@) lexical)
                arena\suspended := (cast: (@) hung)
                return: made
        ---
''')
f.write()
print('applied yield: layout.lm2 arena.lm2 collection.lm2 turn.lm2')

# ---------------------------------------------------------------- the translator's walk
w = File(K/'walk.lm2')

# 1. the statement `yield: value`
w.before(r'''                if: said = Builder\cells\word_l2
                    LowerOut\text_count_to_int\spaces(text indent)
''', r'''                if: name != 0 && Printer\arena_name_word\equals(arena name "yield") != 0
                    return: Walk\state_slot_indent_text_to_int_yield\written(state slot indent text)
''')

# 2. its writers
w.before('''        state_whole_to_int:
''', r'''        # `yield` (LMX_semantics 10.4 :1903-1905; dev/k3-actors/fable/SUSPENSION-20261226.md): «`yield` returns a produced value while suspending its activation. The activation retains
        # its inputs, namespace, and working values for resumption … Producer inputs are fixed when that activation begins.» A method whose own text holds a `yield` stays one C function.
        # At a `yield` the value is computed, the places of the method that are seen there (its inputs and its locals, found as the walk finds any name) are copied into the words that
        # the Thread keeps for the occurrence of the method (Turn occurrence_kept_words_to_ref_lmx), with the number of the `yield`, and the method returns the value. The next call of
        # the occurrence finds the words at its head (state_body_text_to_int_yield headed), jumps to the label after that `yield` and copies the places back. No other method is written
        # otherwise, and no caller is.
        # THE FIRST SLICE writes a `yield` at the level of the body, in `if:`/`else:`, `while:` and `retryable:`, where every place seen is a scalar of a system TYPE. The other forms
        # are refused by their words: in `for:`, `each:` and `until:` (their counters are locals of a block that the slice does not keep); in a method that holds a `catch:`; in a body
        # handed to another method; outside a method; where a place seen holds a reference (it would have to be kept from the collector); where the method takes the address of
        # one of its places (after the `yield` the place stands elsewhere); where it names a place of an owner above its group (that place may end before the activation goes
        # on) or has to do with a `context:` place
        state_list_slot_count_to_int_yield:
            state :@WalkState
            list :@KernelLmx
            slot :@@
            count :@size_t
            return: int
            # the `yield:` statements of the list, and of the lists inside it, are counted in the order they are written, down to the one at slot: 1 where that one is met
            numbered:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                at :size_t 0U
                while: at < length(list)
                    field :int Printer\arena_place\field(arena cells + at)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: field = Printer\field\frame && name != 0 && Printer\arena_name_word\equals(arena name "yield") != 0
                        count@ := count@ + 1U
                        if: cells + at = slot
                            return: 1
                    if: (field = Printer\field\frame || field = Printer\field\group) && cells[at] != 0
                        if: Walk\state_list_slot_count_to_int_yield\numbered(state (cast: (@KernelLmx) cells[at]) slot count) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_list_word_to_int_yield:
            state :@WalkState
            list :@KernelLmx
            word :@char
            return: int
            # 1 where a cell of the list, or of a list inside it, is a Frame headed by the word
            holds:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                at :size_t 0U
                while: at < length(list)
                    field :int Printer\arena_place\field(arena cells + at)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: field = Printer\field\frame && name != 0 && Printer\arena_name_word\equals(arena name word) != 0
                        return: 1
                    if: (field = Printer\field\frame || field = Printer\field\group) && cells[at] != 0
                        if: Walk\state_list_word_to_int_yield\holds(state (cast: (@KernelLmx) cells[at]) word) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_list_found_room_count_to_int_yield:
            state :@WalkState
            list :@KernelLmx
            found :@@
            room :size_t
            count :@size_t
            return: int
            # the cells of the list and of the lists inside it that may name a place, in the order they are written: a word (each one once), a Frame headed `name[`, a Frame `@`.
            # Every place that the code of a method reads, writes or takes the address of is named by one of them (state_slot_shape_to_ref_lmx_yield named). 1 where there are
            # more than room
            gathered:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) list\storage)
                at :size_t 0U
                while: at < length(list)
                    field :int Printer\arena_place\field(arena cells + at)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    take :int 0
                    if: name != 0 && length(name) != 0U && Printer\arena_name\composite(arena name) = 0
                        letters :@char (cast: (@char) name\storage)
                        if: field = Printer\field\atom
                            take := 1
                        if: (field = Printer\field\frame || field = Printer\field\square) && (letters[length(name) - 1U] = '[' || name = state\ops\address)
                            take := 1
                    known :size_t 0U
                    while: take != 0 && known < count@
                        if: name != state\ops\address && Names\arena_slot\lookup(arena (cast: (@@) found[known])) = name && Printer\arena_place\field(arena (cast: (@@) found[known])) = field
                            take := 0
                        known := known + 1U
                    if: take != 0
                        if: count@ >= room
                            return: 1
                        found[count@] := (cast: (@) (cells + at))
                        count@ := count@ + 1U
                    if: (field = Printer\field\frame || field = Printer\field\group || field = Printer\field\declaration || field = Printer\field\square) && cells[at] != 0
                        if: Walk\state_list_found_room_count_to_int_yield\gathered(state (cast: (@KernelLmx) cells[at]) found room count) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_slot_shape_to_ref_lmx_yield:
            state :@WalkState
            slot :@@
            shape :@int
            return: @KernelLmx
            # the name of the place that the cell at slot may name, 0 where it names none; shape says how: 0 by the bare word, 1 by its address (`@x`, `@(x)`), 2 by a step from
            # it (`p@`, `s\field`, `a[i]`)
            named:
                arena :@KernelArena state\arena
                shape@ := 0
                field :int Printer\arena_place\field(arena slot)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                held :@KernelLmx (cast: (@KernelLmx) slot@)
                if: field = Printer\field\group && held != 0 && length(held) = 1U
                    return: Walk\state_slot_shape_to_ref_lmx_yield\named(state (cast: (@@) held\storage) shape)
                if: name = 0 || length(name) = 0U
                    return: 0
                if: field = Printer\field\frame && name = state\ops\address
                    if: held = 0 || length(held) != 1U
                        return: 0
                    inner_shape :int 0
                    inner :@KernelLmx Walk\state_slot_shape_to_ref_lmx_yield\named(state (cast: (@@) held\storage) @inner_shape)
                    shape@ := 1
                    return: inner
                letters :@char (cast: (@char) name\storage)
                from :size_t 0U
                while: from < length(name) && letters[from] = '@'
                    from := from + 1U
                till :size_t from
                while: till < length(name) && letters[till] != '@' && letters[till] != '\\' && letters[till] != '['
                    till := till + 1U
                if: till = from
                    return: 0
                if: from = 0U && till = length(name)
                    return: name
                if: from != 0U
                    shape@ := 1
                else:
                    shape@ := 2
                return: Names\arena_bytes_count\intern(arena letters + from till - from)
        ---
        state_slot_indent_text_to_int_yield:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # the statement `yield: value`
            written:
                arena :@KernelArena state\arena
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                inner :@@ (cast: (@@) body\storage)
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                state\wanted := word
                if: state\method = 0 || state\group = 0 || Walk\method_group_to_ref_lmx\of(state state\method) != state\group || (state\r0 != 0 && state\method = state\code_root)
                    return: Walk\state_form_to_int\note(state "yield_outside" "A `yield` outside the code of a method is not written yet.")
                if: state\piece_catches != 0
                    return: Walk\state_form_to_int\note(state "yield_piece" "A `yield` in a body handed to another method is not written yet.")
                if: state\list = 0 || (cast: (@@) state\list\storage) + state\index != slot || Walk\arena_list_to_size_t\operands(arena body) != 1U
                    return: Walk\state_form_to_int\note(state "yield_form" "A `yield` of this form is not written yet.")
                if: Walk\state_list_word_to_int_yield\holds(state state\method "catch") != 0
                    return: Walk\state_form_to_int\note(state "yield_catch" "A `yield` in a method that holds a `catch:` is not written yet.")
                # a `context:` place is reached by its address: one of the method's own is offered to what it calls, one of its group or of an owner is taken from the caller
                if: Walk\state_list_word_to_int_yield\holds(state state\method "context") != 0
                    return: Walk\state_form_to_int\note(state "yield_context" "A `yield` in a method that has to do with a `context:` place is not written yet.")
                owning :@KernelLmx state\group
                while: owning != 0
                    owned :@@ (cast: (@@) owning\storage)
                    owned_at :size_t 0U
                    if: owning\parent = 0
                        owned_at := state\arena\system_end
                    while: owned_at < length(owning)
                        if: Printer\arena_place\field(arena owned + owned_at) = Printer\field\frame && Names\arena_slot\lookup(arena owned + owned_at) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena owned + owned_at) "context") != 0
                            return: Walk\state_form_to_int\note(state "yield_context" "A `yield` in a method that has to do with a `context:` place is not written yet.")
                        owned_at := owned_at + 1U
                    owning := owning\parent
                # the regions around the statement
                level :@KernelLmx state\list
                while: level != state\method
                    above :@KernelLmx level\parent
                    if: above = 0
                        return: Walk\state_form_to_int\note(state "yield_form" "A `yield` of this form is not written yet.")
                    cells :@@ (cast: (@@) above\storage)
                    at :size_t 0U
                    while: at < length(above) && (cast: (@byte) cells[at]) != (cast: (@byte) level)
                        at := at + 1U
                    if: at = length(above)
                        return: Walk\state_form_to_int\note(state "yield_form" "A `yield` of this form is not written yet.")
                    head :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && (head = 0 || Printer\arena_name_word\equals(arena head "while") = 0)
                        return: Walk\state_form_to_int\note(state "yield_loop" "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                    level := above
                kept_list :@KernelLmx state\list
                state\list := state\method
                whole :int Walk\state_whole_to_int\loop(state)
                state\list := kept_list
                if: whole != 0
                    return: Walk\state_form_to_int\note(state "yield_loop" "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                # the TYPE of the value is that of the result of the method
                stepped :int state\stepped
                receiving :@KernelLmx Walk\state_group_to_ref_lmx\result(state state\group)
                state\stepped := stepped
                if: receiving = 0
                    return: Walk\state_rule_to_int\refuse(state "yield: value in a method whose group describes no result")
                if: Types\arena_type_to_int\scalar(arena receiving) = 0
                    return: Walk\state_form_to_int\note(state "yield_result" "A `yield` of a value that is no scalar of a system TYPE is not written yet.")
                suspended :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Turn" "occurrence_words_lexical_to_ref_lmx" "suspended")
                if: suspended = 0
                    return: Walk\state_form_to_int\note(state "yield: the tree has no Turn\\occurrence_words_lexical_to_ref_lmx" 0)
                number :size_t 0U
                if: Walk\state_list_slot_count_to_int_yield\numbered(state state\method slot @number) = 0
                    return: Walk\state_form_to_int\note(state "yield_form" "A `yield` of this form is not written yet.")
                # the bare words of the method: the places seen here are among them
                room :size_t 256U
                found :@@ (cast: (@@) Memory\count_size\allocate(room sizeof(@)))
                if: found = 0
                    return: 2
                count :size_t 0U
                if: Walk\state_list_found_room_count_to_int_yield\gathered(state state\method found room @count) != 0
                    Memory\address\free(found)
                    return: Walk\state_form_to_int\note(state "yield_places" "A `yield` in a method of so many names is not written yet.")
                # the value, in a place of its own: what its expression changes is kept with the rest
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_yv") != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text " :") != 0 || WalkText\arena_type_text_to_int\spelled(arena receiving text) != 0 || LowerOut\text_char_to_int\put(text ' ') != 0
                    Memory\address\free(found)
                    return: 2
                closes :int Walk\state_into_value_text_to_int\opening(state receiving inner text word 0U)
                if: closes < 0
                    Memory\address\free(found)
                    return: 2
                state\fault_value := inner
                valued :int Walk\state_slot_indent_text_to_int\expression(state inner indent text)
                state\fault_value := 0
                if: valued != 0
                    Memory\address\free(found)
                    return: valued
                while: closes > 0
                    LowerOut\text_char_to_int\put(text ')')
                    closes := closes - 1
                LowerOut\text_char_to_int\put(text '\n')
                # the words of the occurrence: made at its first `yield`, taken again at a later one
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "lm_y := ")
                state\callee := suspended
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    Memory\address\free(found)
                    return: 2
                state\callee := 0
                if: LowerOut\text_word_to_int\add(text "lm_yn, ") != 0 || LowerOut\text_number_to_int\write(text 3U + 2U * count) != 0 || LowerOut\text_word_to_int\add(text "U, lm0_graph)\n") != 0
                    Memory\address\free(found)
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "if: lm_y = 0\n")
                failing :int Walk\state_failing_text_to_int\opened(state indent + 4U text)
                if: failing = 0 && LowerOut\text_word_to_int\add(text "\"yield: the activation is not suspended: memory is short, or another activation of the same method is suspended already\\n\"") != 0
                    failing := 2
                if: failing = 0
                    failing := Walk\state_failing_text_to_int\closed(state indent + 4U text)
                if: failing != 0
                    Memory\address\free(found)
                    return: failing
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "lm_yw := (cast: (@size_t) lm_y\\storage)\n")
                # the places seen here, each into its two words; then the same back, after the label
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                kept_rule :@char state\rule
                back :@LowerText LowerOut\to_ref_text\new()
                if: back = 0
                    Memory\address\free(found)
                    return: 2
                outcome :int 0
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
                        if: shape = 1
                            outcome := Walk\state_form_to_int\note(state "yield_address" "A `yield` in a method that takes the address of one of its places is not written yet.")
                            break
                        if: shape != 0 || hit != 1 || met\unknown != 0 || met\type = 0 || Types\arena_type_to_int\scalar(arena met\type) = 0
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
                        # lm_y<the yield>_<the place> :@T (cast: (@T) (lm_yw + <its word>U)), and the value through it
                        LowerOut\text_count_to_int\spaces(text indent)
                        LowerOut\text_word_to_int\add(text "lm_y")
                        LowerOut\text_number_to_int\write(text number)
                        LowerOut\text_char_to_int\put(text '_')
                        LowerOut\text_number_to_int\write(text each)
                        LowerOut\text_word_to_int\add(text " :@")
                        WalkText\arena_type_text_to_int\spelled(arena met\type text)
                        LowerOut\text_word_to_int\add(text " (cast: (@")
                        WalkText\arena_type_text_to_int\spelled(arena met\type text)
                        LowerOut\text_word_to_int\add(text ") (lm_yw + ")
                        LowerOut\text_number_to_int\write(text 3U + 2U * each)
                        LowerOut\text_word_to_int\add(text "U))\n")
                        LowerOut\text_count_to_int\spaces(text indent)
                        LowerOut\text_word_to_int\add(text "lm_y")
                        LowerOut\text_number_to_int\write(text number)
                        LowerOut\text_char_to_int\put(text '_')
                        LowerOut\text_number_to_int\write(text each)
                        LowerOut\text_word_to_int\add(text "@ := ")
                        state\fault_value := 0
                        outcome := Walk\state_slot_indent_text_to_int\expression(state cell indent text)
                        LowerOut\text_char_to_int\put(text '\n')
                        if: outcome != 0
                            break
                        LowerOut\text_count_to_int\spaces(back indent)
                        LowerOut\text_word_to_int\add(back "lm_z")
                        LowerOut\text_number_to_int\write(back number)
                        LowerOut\text_char_to_int\put(back '_')
                        LowerOut\text_number_to_int\write(back each)
                        LowerOut\text_word_to_int\add(back " :@")
                        WalkText\arena_type_text_to_int\spelled(arena met\type back)
                        LowerOut\text_word_to_int\add(back " (cast: (@")
                        WalkText\arena_type_text_to_int\spelled(arena met\type back)
                        LowerOut\text_word_to_int\add(back ") (lm_yw + ")
                        LowerOut\text_number_to_int\write(back 3U + 2U * each)
                        LowerOut\text_word_to_int\add(back "U))\n")
                        LowerOut\text_count_to_int\spaces(back indent)
                        outcome := Walk\state_slot_indent_text_to_int\expression(state cell indent back)
                        LowerOut\text_word_to_int\add(back " := lm_z")
                        LowerOut\text_number_to_int\write(back number)
                        LowerOut\text_char_to_int\put(back '_')
                        LowerOut\text_number_to_int\write(back each)
                        LowerOut\text_word_to_int\add(back "@\n")
                    each := each + 1U
                Memory\address\free(found)
                state\wanted := kept_wanted
                state\found := kept_found
                state\rule := kept_rule
                if: outcome != 0
                    LowerOut\text_to_int\release(back)
                    return: outcome
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "lm_yw[0] := ")
                LowerOut\text_number_to_int\write(text number)
                LowerOut\text_word_to_int\add(text "U\n")
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "return: lm_yv")
                LowerOut\text_number_to_int\write(text number)
                LowerOut\text_char_to_int\put(text '\n')
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "l1_label(lm_yield_")
                LowerOut\text_number_to_int\write(text number)
                LowerOut\text_word_to_int\add(text ")\n")
                if: LowerOut\text_bytes_count_to_int\add(text back\bytes back\used) != 0
                    return: 2
                LowerOut\text_to_int\release(back)
                state\ret_done := 1
                return: 0
        ---
        state_body_text_to_int_yield:
            state :@WalkState
            body :@LowerText
            text :@LowerText
            return: int
            # the head of a method whose body holds the label of a `yield` (the body is written first): the suspended activation of the occurrence is taken, and where there is one the
            # method goes on after the `yield` whose number its second word holds, with the lexical reference it began with. A body with no such label gets nothing: its method
            # is written as before
            headed:
                line :@char "l1_label(lm_yield_"
                size :size_t Memory\text\measure(line)
                at :size_t 0U
                met :int 0
                while: at + size <= body\used
                    # a label of a `yield` is a line of its own: the same letters inside a line (a text that a method of the walk writes) are none
                    first :size_t at
                    while: first > 0U && body\bytes[first - 1U] = ' '
                        first := first - 1U
                    after :size_t at + size
                    while: after < body\used && body\bytes[after] >= '0' && body\bytes[after] <= '9'
                        after := after + 1U
                    if: Memory\left_right_count\compare(body\bytes + at line size) = 0 && (first = 0U || body\bytes[first - 1U] = '\n') && after != at + size && after < body\used && body\bytes[after] = ')'
                        if: met = 0
                            resumed :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Turn" "occurrence_to_ref_lmx" "resumed")
                            if: resumed = 0
                                return: Walk\state_form_to_int\note(state "yield: the tree has no Turn\\occurrence_to_ref_lmx" 0)
                            # the node of the method in the graph of the Thread, found once: lm_yn
                            if: LowerOut\text_word_to_int\add(text "    lm_yn :@KernelLmx ") != 0
                                return: 2
                            occurrence :int Walk\state_owner_text_to_int\graph_node(state state\method text)
                            if: occurrence != 0
                                return: occurrence
                            if: LowerOut\text_word_to_int\add(text "\n    lm_y :@KernelLmx ") != 0
                                return: 2
                            state\callee := resumed
                            if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0
                                return: 2
                            state\callee := 0
                            if: LowerOut\text_word_to_int\add(text "(lm_yn)\n    lm_yw :@size_t 0\n    if: lm_y != 0\n        lm_yw := (cast: (@size_t) lm_y\\storage)\n        lm0_graph := (cast: (@KernelLmx) lm_yw[2])\n") != 0
                                return: 2
                            met := 1
                        digits :size_t at + size
                        ends :size_t digits
                        while: ends < body\used && body\bytes[ends] >= '0' && body\bytes[ends] <= '9'
                            ends := ends + 1U
                        if: LowerOut\text_word_to_int\add(text "        if: lm_yw[1] = ") != 0 || LowerOut\text_bytes_count_to_int\add(text body\bytes + digits ends - digits) != 0 || LowerOut\text_word_to_int\add(text "U\n            l1_jump(lm_yield_") != 0 || LowerOut\text_bytes_count_to_int\add(text body\bytes + digits ends - digits) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                            return: 2
                    at := at + 1U
                return: 0
        ---
''')
w.write()
print('applied yield: walk.lm2')

# ---------------------------------------------------------------- the unit: the head of a producer stands before its body
u = File(K/'unit.lm2')
u.before(r'''                LowerOut\text_bytes_count_to_int\add(made body_text\bytes body_text\used)
                LowerOut\text_to_int\release(body_text)
''', r'''                if: outcome = 0
                    outcome := Walk\state_body_text_to_int_yield\headed(state body_text made)
''')
u.write()
print('applied yield: unit.lm2')

# ---------------------------------------------------------------- the programs of the checks and their rows
HERE = pathlib.Path(__file__).resolve().parent
PROGRAMS = TREE/'lmx-dev/kernel-3/programs'
rows = [r for r in (HERE/'yield-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1].split('/')[-1]
    # a row names a program (`../programs/x.lm2`) or a file of tests/ (`x.lm2`); in a checkout of tools/k3_work.sh the files of this folder lie in the tree already
    part = 'programs' if r.split('\t')[1].startswith('../programs/') else 'tests'
    if (HERE/'kernel-3'/part/f).is_file():
        (TREE/'lmx-dev/kernel-3'/part/f).write_bytes((HERE/'kernel-3'/part/f).read_bytes().replace(b'\r\n', b'\n'))
    assert (TREE/'lmx-dev/kernel-3'/part/f).is_file(), f
p = TREE/'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {l.split('\t')[0] for l in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('yield rows written:', len(rows))
