#!/usr/bin/env python3
"""make_places1.py (helper, 22 December 2026): step 4, first stage, of WALK-ONE-QUESTION (LIST-PLACES.md v2).

The list of the places of a container (PlaceList, PlaceEntry) is made by the builder `state_places_build\\build`, which
enumerates the places as `state_container_cell_size_to_int\\before` does, with the same tests in the same order, and
appends each place to the list. The rows of the lists live in a table of the state (`state_places_get\\get`, open
addressing by the address of the container, the table doubles when half full: `state_places_grow\\grow`); they are given
back with the other indexes of the state (`state_places_forget\\run`). No reader is moved in this stage: before, block,
open and the rest answer as they did.

The check build (environment LMX_PLACES_CHECK set; without it the product is the same, the hook does nothing):
`state_places_check\\run` makes the list of every container that before is asked about (once), and asks before for each
position of the list in turn, comparing the answer field by field with the entry (cell, holder, name, head, the three
modifier flags, levels of a member) and the traces of the call (state named, rule, ambiguous) with their values before it.
Each difference is one line on the error output (`state_places_note\\note`): «places NAME at K: FIELD». Not yet: the
comparison of the list with the names of the ScopeIndex of the container (LIST-PLACES, the check build's other half).

usage: make_places1.py TAKERS_WALK PRISTINE_LAYOUT OUT_DIR
  TAKERS_WALK      kernel-3/kernel/walk.lm2 of the takers tree (steps/takers)
  PRISTINE_LAYOUT  kernel-3/kernel/layout.lm2 of main (run/takers/pristine/layout.lm2)
  OUT_DIR          the step folder to write: OUT_DIR/kernel-3/kernel/{walk,layout}.lm2
"""
import os
import re
import sys


def load(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8').replace('\r\n', '\n')


def insert_once(text, anchor, block, before, label):
    """Insert `block` before the one occurrence of `anchor` (before=True) or after it (before=False)."""
    found = text.count(anchor)
    if found != 1:
        sys.exit('%s: expected one anchor, found %d: %r' % (label, found, anchor[:80]))
    at = text.index(anchor)
    if before:
        return text[:at] + block + text[at:]
    return text[:at + len(anchor)] + block + text[at + len(anchor):]


def replace_once(text, old, new, label):
    found = text.count(old)
    if found != 1:
        sys.exit('%s: expected one match, found %d: %r' % (label, found, old[:80]))
    return text.replace(old, new)


# ---------------------------------------------------------------- layout
LAYOUT_RECORDS = r'''    PlaceEntry:
        name :@KernelLmx
        cell :@@
        holder :@KernelLmx
        head :@KernelLmx
        flag_required :int
        flag_const :int
        flag_context :int
        levels :size_t
        member_flag :int
    # one list of the places of a container (step 4 of the one-question walk): the entries in the order of declaration, and
    # the number of the table row (checked: the check build has asked the calls of before about it)
    PlaceList:
        container :@KernelLmx
        entries :@PlaceEntry
        count :size_t
        room :size_t
        ready :int
        checked :int
        built :int
'''

LAYOUT_STATE_FIELDS = r'''        # the lists of the places of the containers, one row for each container asked about (PlaceList), found by the address
        # of the container in a table of row addresses (open addressing; the rows never move; the table doubles when half full)
        places :@@
        places_room :size_t
        places_count :size_t
        # 1 once a list of the places could not be made for want of memory: reached answers 1 from then on, as it does where memory
        # is short, and the unit stops with 2 (the translation is not written); the line on the error output names the container
        places_short :int
'''

# the fields that only the check build has (the product, shared for main, has none of them)
LAYOUT_CHECK_FIELDS = r'''        # 0 not asked yet, 1 the environment does not ask for the check, 2 the check build of the places (LMX_PLACES_CHECK)
        places_mode :int
        # the counts of the check build, one summary line per translation (state_places_summary\print): the asks compared, the
        # containers whose names were compared with the local index and those skipped, the differences of answers, of names
        # and the traces the calls left
        places_asks :size_t
        places_compared :size_t
        places_skipped :size_t
        places_answer_diffs :size_t
        places_name_diffs :size_t
        places_traces :size_t
'''

# ---------------------------------------------------------------- walk: the groups
GROUPS = r'''    state_places_get:
        state :@WalkState
        container :@KernelLmx
        return: @PlaceList
        # the row of the places of container: found in the table of the state by the address of the container, or made and kept
        # as long as the state lives; 0 where memory is short. The address is hashed by its 16-byte units; the probe is linear
        get:
            if: container = 0
                return: 0
            if: state\places = 0
                state\places_room := 64U
                state\places := (cast: (@@) Memory\count_size\allocate(state\places_room sizeof(@)))
                if: state\places = 0
                    return: 0
            if: (state\places_count + 1U) * 2U > state\places_room
                if: Walk\state_places_grow\grow(state) != 0
                    return: 0
            at :size_t (cast: (size_t) (cast: (uintptr_t) container)) / 16U % state\places_room
            while: state\places[at] != 0
                found :@PlaceList (cast: (@PlaceList) state\places[at])
                if: found\container = container
                    return: found
                at := (at + 1U) % state\places_room
            row :@PlaceList (cast: (@PlaceList) Memory\count_size\allocate(1U sizeof(PlaceList)))
            if: row = 0
                return: 0
            row\container := container
            row\entries := 0
            row\count := 0U
            row\room := 0U
            row\ready := 1
            row\checked := 0
            state\places[at] := (cast: (@) row)
            state\places_count := state\places_count + 1U
            return: row
    state_places_grow:
        state :@WalkState
        return: int
        # the table doubles when it is half full: the row addresses move to the new table, the rows stay where they are
        grow:
            room :size_t state\places_room * 2U
            table :@@ (cast: (@@) Memory\count_size\allocate(room sizeof(@)))
            if: table = 0
                return: 1
            at :size_t 0U
            while: at < state\places_room
                if: state\places[at] != 0
                    row :@PlaceList (cast: (@PlaceList) state\places[at])
                    slot :size_t (cast: (size_t) (cast: (uintptr_t) row\container)) / 16U % room
                    while: table[slot] != 0
                        slot := (slot + 1U) % room
                    table[slot] := state\places[at]
                at := at + 1U
            Memory\address\free(state\places)
            state\places := table
            state\places_room := room
            return: 0
    state_places_add:
        list :@PlaceList
        name :@KernelLmx
        cell :@@
        holder :@KernelLmx
        head :@KernelLmx
        flag_required :int
        flag_const :int
        flag_context :int
        levels :size_t
        member_flag :int
        return: int
        # one entry at the end of the list, in the order the builder meets the places; the list grows by doubling
        add:
            if: list\count >= list\room
                room :size_t list\room * 2U + 8U
                grown :@PlaceEntry (cast: (@PlaceEntry) Memory\count_size\allocate(room sizeof(PlaceEntry)))
                if: grown = 0
                    return: 1
                at :size_t 0U
                while: at < list\count
                    source :@PlaceEntry (list\entries + at)
                    target :@PlaceEntry (grown + at)
                    target\name := source\name
                    target\cell := source\cell
                    target\holder := source\holder
                    target\head := source\head
                    target\flag_required := source\flag_required
                    target\flag_const := source\flag_const
                    target\flag_context := source\flag_context
                    target\levels := source\levels
                    target\member_flag := source\member_flag
                    at := at + 1U
                Memory\address\free(list\entries)
                list\entries := grown
                list\room := room
            slot :@PlaceEntry (list\entries + list\count)
            slot\name := name
            slot\cell := cell
            slot\holder := holder
            slot\head := head
            slot\flag_required := flag_required
            slot\flag_const := flag_const
            slot\flag_context := flag_context
            slot\levels := levels
            slot\member_flag := member_flag
            list\count := list\count + 1U
            return: 0
    state_places_build:
        state :@WalkState
        container :@KernelLmx
        list :@PlaceList
        flag_required :int
        flag_const :int
        flag_context :int
        return: int
        # the places of container in their order, appended to list: the enumeration of before, with the same tests in the same
        # order. The members of a modifier's block above a frame are appended here too (the flags of a modifier are its own
        # arguments; the top call starts with 0). The traces the calls leave are put back by the caller, not here
        build:
            arena :@KernelArena state\arena
            if: container = 0
                return: 0
            slots :@@ (cast: (@@) container\storage)
            i :size_t 0U
            while: i < length(container)
                here :@@ (slots + i)
                asked :c.CellAsked sys.c\zero(c.CellAsked)
                Graph\cell_asked\fill(arena here @asked)
                if: Walk\state_asked_to_int\disabled(state @asked) != 0
                    i := i + 1U
                    continue
                field :int asked\kind
                if: field = Printer\field\record || field = Printer\field\declaration
                    status :int Walk\state_places_add\add(list asked\name here container 0 flag_required flag_const flag_context 0U 0)
                    if: status != 0
                        return: status
                if: field = Printer\field\frame
                    above :@@ here
                    levels :size_t 0U
                    block :@KernelLmx (cast: (@KernelLmx) above@)
                    while: asked\kind = Printer\field\frame && asked\name = state\ops\address && length(block) = 1U
                        levels := levels + 1U
                        above := (cast: (@@) block\storage)
                        block := (cast: (@KernelLmx) above@)
                        Graph\cell_asked\fill(arena above @asked)
                    head :@KernelLmx 0
                    if: asked\kind = Printer\field\frame
                        head := asked\name
                    if: head != 0 && levels = 0U && Modifiers\arena_name_to_int\modifier(arena head) != 0
                        inner_required :int flag_required
                        inner_const :int flag_const
                        inner_context :int flag_context
                        if: Printer\arena_name_word\equals(arena head "required") != 0
                            inner_required := 1
                        if: Printer\arena_name_word\equals(arena head "const") != 0
                            inner_const := 1
                        if: Printer\arena_name_word\equals(arena head "context") != 0
                            inner_context := 1
                        inside :int Walk\state_places_build\build(state block list inner_required inner_const inner_context)
                        if: inside != 0
                            return: inside
                    if: head != 0 && (levels != 0U || Modifiers\arena_name_to_int\modifier(arena head) = 0)
                        head_status :int 0
                        type :@KernelLmx Walk\state_view_to_ref_lmx\classify(state head @head_status 0 0 Walk\state_head_to_ref_lmx\base(state head))
                        if: type = 0 && head_status = 0
                            if: levels != 0U
                                type := Walk\state_head_to_ref_lmx\structure(state head)
                            else:
                                type := Walk\state_head_to_ref_lmx\pointed(state head)
                        if: (type != 0 && head_status = 0) || levels != 0U
                            inner :@@ (cast: (@@) block\storage)
                            at :size_t 0U
                            while: at < length(block)
                                cell_at :@@ (inner + at)
                                named :@KernelLmx Walk\state_member_to_ref_lmx\declared(state cell_at)
                                if: named != 0
                                    status_member :int Walk\state_places_add\add(list named cell_at block head flag_required flag_const flag_context levels 1)
                                    if: status_member != 0
                                        return: status_member
                                at := at + 1U
                i := i + 1U
            return: 0
    state_places_ensure:
        state :@WalkState
        container :@KernelLmx
        return: @PlaceList
        # the list of the places of container, built where it is first read (by the builder, which sets the traces of the walk:
        # they are put back here, so that a reader leaves them as the calls of before did not give them) ; 0 where memory is short
        ensure:
            list :@PlaceList Walk\state_places_get\get(state container)
            if: list = 0
                Walk\state_places_memory\note(state container)
                return: 0
            if: list\built != 0
                return: list
            saved_named :int state\named
            saved_rule :@char state\rule
            saved_ambiguous :int state\ambiguous
            status_built :int Walk\state_places_build\build(state container list 0 0 0)
            state\named := saved_named
            state\rule := saved_rule
            state\ambiguous := saved_ambiguous
            if: status_built != 0
                Walk\state_places_memory\note(state container)
                return: 0
            list\built := 1
            return: list
    state_places_restore:
        state :@WalkState
        list :@PlaceList
        index :size_t
        return: int
        # the state of the want fields as the call of before for the place at index left it: the entry of that place (a record or
        # a declaration leaves the levels as they were: its entry has no levels, the member branch writes them)
        restore:
            entry :@PlaceEntry (list\entries + index)
            state\want_cell := entry\cell
            state\want_holder := entry\holder
            state\want_name := entry\name
            state\want_required := entry\flag_required
            state\want_const := entry\flag_const
            state\want_context := entry\flag_context
            state\want_head := entry\head
            if: entry\member_flag != 0
                state\want_levels := entry\levels
            state\want_on := 0
            return: 0
    state_places_check:
        state :@WalkState
        container :@KernelLmx
        return: int
        # the check build (LMX_PLACES_CHECK): the list of container by the builder, then each position asked of before, field by
        # field against its entry, and the traces of each call against their values before it. The saved fields of the caller
        # are put back at the end, so the check leaves the translation as it found it
        run:
            list :@PlaceList Walk\state_places_ensure\ensure(state container)
            if: list = 0 || list\checked != 0
                return: 0
            list\checked := 1
            saved_on :int state\want_on
            saved_at :size_t state\want_at
            saved_cell :@@ state\want_cell
            saved_holder :@KernelLmx state\want_holder
            saved_name :@KernelLmx state\want_name
            saved_required :int state\want_required
            saved_const :int state\want_const
            saved_context :int state\want_context
            saved_head :@KernelLmx state\want_head
            saved_levels :size_t state\want_levels
            saved_mod_required :int state\mod_required
            saved_mod_const :int state\mod_const
            saved_mod_context :int state\mod_context
            # the calls of before that the check asks are top calls: they start with the modifier flags at 0 (LIST-PLACES, point 2),
            # whatever flags the walk stands in when it asks (the check may be called from inside a modifier's recursion)
            state\mod_required := 0
            state\mod_const := 0
            state\mod_context := 0
            at :size_t 0U
            while: at <= list\count
                state\want_cell := 0
                state\want_holder := 0
                state\want_name := 0
                state\want_required := 0
                state\want_const := 0
                state\want_context := 0
                state\want_head := 0
                state\want_at := at
                state\want_on := 1
                state\places_asks := state\places_asks + 1U
                was_named :int state\named
                was_rule :@char state\rule
                was_ambiguous :int state\ambiguous
                total :size_t 0U
                Walk\state_container_cell_size_to_int\before(state container 0 @total)
                state\want_on := 0
                rule_same :int Walk\state_places_rule\same(state\rule was_rule)
                if: state\named != was_named || state\ambiguous != was_ambiguous || rule_same = 0
                    state\places_traces := state\places_traces + 1U
                    Walk\state_places_trace\note(state container at was_named state\named was_ambiguous state\ambiguous was_rule state\rule)
                matched :int 0
                if: state\want_cell != 0
                    matched := 1
                if: at < list\count
                    if: matched = 0
                        Walk\state_places_answer\note(state container at "no answer where the list has a place" 0 0 0 0)
                    else:
                        entry :@PlaceEntry (list\entries + at)
                        if: state\want_cell != entry\cell
                            Walk\state_places_answer\note(state container at "cell" 0 0 (cast: (size_t) (state\want_cell - (cast: (@@) container\storage))) (cast: (size_t) (entry\cell - (cast: (@@) container\storage))))
                        if: state\want_holder != entry\holder
                            Walk\state_places_answer\note(state container at "holder" state\want_holder entry\holder 0 0)
                        if: state\want_name != entry\name
                            Walk\state_places_answer\note(state container at "name" state\want_name entry\name 0 0)
                        if: state\want_head != entry\head
                            Walk\state_places_answer\note(state container at "head" state\want_head entry\head 0 0)
                        if: state\want_required != entry\flag_required
                            Walk\state_places_answer\note(state container at "required flag" 0 0 (cast: (size_t) state\want_required) (cast: (size_t) entry\flag_required))
                        if: state\want_const != entry\flag_const
                            Walk\state_places_answer\note(state container at "const flag" 0 0 (cast: (size_t) state\want_const) (cast: (size_t) entry\flag_const))
                        if: state\want_context != entry\flag_context
                            Walk\state_places_answer\note(state container at "context flag" 0 0 (cast: (size_t) state\want_context) (cast: (size_t) entry\flag_context))
                        if: entry\member_flag != 0 && state\want_levels != entry\levels
                            Walk\state_places_answer\note(state container at "levels" 0 0 state\want_levels entry\levels)
                else:
                    if: matched != 0
                        Walk\state_places_answer\note(state container at "an answer past the end of the list" 0 0 0 0)
                at := at + 1U
            Walk\state_places_names\compare(state container list)
            state\want_on := saved_on
            state\want_at := saved_at
            state\want_cell := saved_cell
            state\want_holder := saved_holder
            state\want_name := saved_name
            state\want_required := saved_required
            state\want_const := saved_const
            state\want_context := saved_context
            state\want_head := saved_head
            state\want_levels := saved_levels
            state\mod_required := saved_mod_required
            state\mod_const := saved_mod_const
            state\mod_context := saved_mod_context
            return: 0
    state_places_note:
        state :@WalkState
        container :@KernelLmx
        at :size_t
        field :@char
        return: int
        # one line on the error output: the container, the position, and the field that differs (the check build only)
        note:
            arena :@KernelArena state\arena
            text :@LowerText LowerOut\to_ref_text\new()
            if: text = 0
                return: 0
            LowerOut\text_word_to_int\add(text "places ")
            name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) container))
            if: name != 0
                LowerOut\text_lmx_to_int\add(text name)
            LowerOut\text_word_to_int\add(text " at ")
            LowerOut\text_number_to_int\write(text at)
            LowerOut\text_word_to_int\add(text ": ")
            LowerOut\text_word_to_int\add(text field)
            LowerOut\text_char_to_int\put(text '\n')
            Platform\stream_bytes_count\write(c.stderr text\bytes text\used)
            LowerOut\text_to_int\release(text)
            return: 0
    state_places_rule:
        a :@char
        b :@char
        return: int
        # two rules of the walk by their text (the check build): the same text is the same trace, whatever the address of the literal
        same:
            if: a = b
                return: 1
            if: a = 0 || b = 0
                return: 0
            at :size_t 0U
            while: a[at] != 0 && b[at] != 0
                if: a[at] != b[at]
                    return: 0
                at := at + 1U
            return: (cast: (int) (a[at] = 0 && b[at] = 0))
    state_places_trace:
        state :@WalkState
        container :@KernelLmx
        at :size_t
        was_named :int
        now_named :int
        was_ambiguous :int
        now_ambiguous :int
        was_rule :@char
        now_rule :@char
        return: int
        # the traces that one call of before left on the state, against their values before it (the check build only): the
        # asker is the method the walk stands in; the container and the position are those of the call
        note:
            arena :@KernelArena state\arena
            text :@LowerText LowerOut\to_ref_text\new()
            if: text = 0
                return: 0
            LowerOut\text_word_to_int\add(text "places ")
            name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) container))
            if: name != 0
                LowerOut\text_lmx_to_int\add(text name)
            LowerOut\text_word_to_int\add(text " at ")
            LowerOut\text_number_to_int\write(text at)
            LowerOut\text_word_to_int\add(text ": a call leaves a trace; asker ")
            asker :@KernelLmx Names\arena_address\lookup(arena (cast: (@) state\method))
            if: asker != 0
                LowerOut\text_lmx_to_int\add(text asker)
            LowerOut\text_word_to_int\add(text "; named ")
            LowerOut\text_number_to_int\write(text (cast: (size_t) was_named))
            LowerOut\text_word_to_int\add(text " to ")
            LowerOut\text_number_to_int\write(text (cast: (size_t) now_named))
            LowerOut\text_word_to_int\add(text "; ambiguous ")
            LowerOut\text_number_to_int\write(text (cast: (size_t) was_ambiguous))
            LowerOut\text_word_to_int\add(text " to ")
            LowerOut\text_number_to_int\write(text (cast: (size_t) now_ambiguous))
            LowerOut\text_word_to_int\add(text "; rule ")
            if: was_rule != 0
                LowerOut\text_word_to_int\add(text was_rule)
            LowerOut\text_word_to_int\add(text " to ")
            if: now_rule != 0
                LowerOut\text_word_to_int\add(text now_rule)
            LowerOut\text_char_to_int\put(text '\n')
            Platform\stream_bytes_count\write(c.stderr text\bytes text\used)
            LowerOut\text_to_int\release(text)
            return: 0
    state_places_names:
        state :@WalkState
        container :@KernelLmx
        list :@PlaceList
        return: int
        # the names of the list of container against the names of its ScopeIndex, both ways (the check build only): a name of
        # the list that the index lacks, and a name of the index that the list lacks, are printed by state_places_name_note
        compare:
            arena :@KernelArena state\arena
            # a LOCAL names index of the container, made by the same fill as the walk's own (not through get, which answers 0 for a
            # short container or with no wanted name): every container is compared, and the check gives the index back at the end
            index :@ScopeIndex (cast: (@ScopeIndex) Memory\count_size\allocate(1U sizeof(ScopeIndex)))
            if: index = 0
                return: 1
            index\container := container
            index\kind := 0
            index\keys := 0
            index\cells := 0
            index\next := 0
            index\heads := 0
            index\os_cells := 0
            index\import_cells := 0
            index\os_count := 0U
            index\import_count := 0U
            index\count := 0U
            index\room := 0U
            index\buckets := 0U
            index\ready := 0
            if: Walk\state_index_to_int\fill(state index 0U) != 0
                state\places_skipped := state\places_skipped + 1U
                Walk\state_places_name_note\note(state container 0 "names not compared: the names index of the container could not be made")
                Walk\state_places_local\release(index)
                return: 0
            index\ready := 1
            state\places_compared := state\places_compared + 1U
            Walk\state_places_note\note(state container index\count "names compared: the index has this many names")
            Walk\state_places_note\note(state container list\count "names compared: the list has this many places")
            at :size_t 0U
            while: at < list\count
                entry :@PlaceEntry (list\entries + at)
                if: entry\name != 0
                    found :int 0
                    bucket :size_t ((cast: (size_t) (cast: (uintptr_t) entry\name)) >> 4U) & (index\buckets - 1U)
                    link :size_t index\heads[bucket]
                    while: link != 0U
                        if: index\keys[link - 1U] = (cast: (@) entry\name)
                            found := 1
                            break
                        link := index\next[link - 1U]
                    if: found = 0
                        state\places_name_diffs := state\places_name_diffs + 1U
                        Walk\state_places_name_note\note(state container entry\name "a name of the list is not in the names index: ")
                at := at + 1U
            k :size_t 0U
            while: k < index\count
                key :@KernelLmx (cast: (@KernelLmx) index\keys[k])
                listed :int 0
                at := 0U
                while: at < list\count
                    probe :@PlaceEntry (list\entries + at)
                    if: probe\name = key
                        listed := 1
                        break
                    at := at + 1U
                if: listed = 0
                    state\places_name_diffs := state\places_name_diffs + 1U
                    Walk\state_places_name_note\note(state container key "a name of the names index is not in the list: ")
                k := k + 1U
            Walk\state_places_local\release(index)
            return: 0
    state_places_local:
        index :@ScopeIndex
        return: int
        # the arrays of a local names index, and the record itself, given back (the names check only)
        release:
            Memory\address\free(index\keys)
            Memory\address\free(index\cells)
            Memory\address\free(index\next)
            Memory\address\free(index\heads)
            Memory\address\free(index\os_cells)
            Memory\address\free(index\import_cells)
            Memory\address\free((cast: (@) index))
            return: 0
    state_places_name_note:
        state :@WalkState
        container :@KernelLmx
        name :@KernelLmx
        side :@char
        return: int
        # one line on the error output: the container, the side of the difference, and the name (check build only)
        note:
            arena :@KernelArena state\arena
            text :@LowerText LowerOut\to_ref_text\new()
            if: text = 0
                return: 0
            LowerOut\text_word_to_int\add(text "places ")
            container_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) container))
            if: container_name != 0
                LowerOut\text_lmx_to_int\add(text container_name)
            LowerOut\text_word_to_int\add(text ": ")
            LowerOut\text_word_to_int\add(text side)
            if: name != 0
                LowerOut\text_lmx_to_int\add(text name)
            LowerOut\text_word_to_int\add(text "; asker ")
            asker_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) state\method))
            if: asker_name != 0
                LowerOut\text_lmx_to_int\add(text asker_name)
            LowerOut\text_char_to_int\put(text '\n')
            Platform\stream_bytes_count\write(c.stderr text\bytes text\used)
            LowerOut\text_to_int\release(text)
            return: 0
    state_places_answer:
        state :@WalkState
        container :@KernelLmx
        at :size_t
        field :@char
        old_word :@KernelLmx
        new_word :@KernelLmx
        old_number :size_t
        new_number :size_t
        return: int
        # one difference of an answer, whole: the container, the position, the field, the asker, both answers (a name as its text,
        # a number as itself); counted in places_answer_diffs (the check build only)
        note:
            state\places_answer_diffs := state\places_answer_diffs + 1U
            arena :@KernelArena state\arena
            text :@LowerText LowerOut\to_ref_text\new()
            if: text = 0
                return: 0
            LowerOut\text_word_to_int\add(text "places ")
            container_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) container))
            if: container_name != 0
                LowerOut\text_lmx_to_int\add(text container_name)
            LowerOut\text_word_to_int\add(text " at ")
            LowerOut\text_number_to_int\write(text at)
            LowerOut\text_word_to_int\add(text ": ")
            LowerOut\text_word_to_int\add(text field)
            LowerOut\text_word_to_int\add(text "; asker ")
            asker_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) state\method))
            if: asker_name != 0
                LowerOut\text_lmx_to_int\add(text asker_name)
            LowerOut\text_word_to_int\add(text "; the old answer ")
            if: old_word != 0
                LowerOut\text_lmx_to_int\add(text old_word)
            else:
                LowerOut\text_number_to_int\write(text old_number)
            LowerOut\text_word_to_int\add(text "; the list says ")
            if: new_word != 0
                LowerOut\text_lmx_to_int\add(text new_word)
            else:
                LowerOut\text_number_to_int\write(text new_number)
            LowerOut\text_char_to_int\put(text '\n')
            Platform\stream_bytes_count\write(c.stderr text\bytes text\used)
            LowerOut\text_to_int\release(text)
            return: 0
    state_places_summary:
        state :@WalkState
        return: int
        # one line on the error output for each translation, always (the check build only): the asks compared, the containers
        # compared with the local index and those skipped, the differences of answers and of names, the traces. The release of the
        # walk state reaches it at the end and at a refusal, so a refused translation counts what was asked up to its refusal
        print:
            if: state\places_mode = 0
                state\places_mode := 1
                if: Platform\name\environment("LMX_PLACES_CHECK") != 0
                    state\places_mode := 2
            if: state\places_mode != 2
                return: 0
            entries_total :size_t 0U
            bytes_total :size_t state\places_room * sizeof(@)
            at :size_t 0U
            while: at < state\places_room
                if: state\places[at] != 0
                    listed :@PlaceList (cast: (@PlaceList) state\places[at])
                    entries_total := entries_total + listed\count
                    bytes_total := bytes_total + listed\room * sizeof(PlaceEntry) + sizeof(PlaceList)
                at := at + 1U
            text :@LowerText LowerOut\to_ref_text\new()
            if: text = 0
                return: 0
            LowerOut\text_word_to_int\add(text "places summary: asks ")
            LowerOut\text_number_to_int\write(text state\places_asks)
            LowerOut\text_word_to_int\add(text ", containers compared ")
            LowerOut\text_number_to_int\write(text state\places_compared)
            LowerOut\text_word_to_int\add(text ", skipped ")
            LowerOut\text_number_to_int\write(text state\places_skipped)
            LowerOut\text_word_to_int\add(text ", answer differences ")
            LowerOut\text_number_to_int\write(text state\places_answer_diffs)
            LowerOut\text_word_to_int\add(text ", name differences ")
            LowerOut\text_number_to_int\write(text state\places_name_diffs)
            LowerOut\text_word_to_int\add(text ", traces ")
            LowerOut\text_number_to_int\write(text state\places_traces)
            LowerOut\text_word_to_int\add(text "; rows ")
            LowerOut\text_number_to_int\write(text state\places_count)
            LowerOut\text_word_to_int\add(text ", entries ")
            LowerOut\text_number_to_int\write(text entries_total)
            LowerOut\text_word_to_int\add(text ", bytes ")
            LowerOut\text_number_to_int\write(text bytes_total)
            LowerOut\text_word_to_int\add(text " (counted to the end of the walk)")
            LowerOut\text_char_to_int\put(text '\n')
            Platform\stream_bytes_count\write(c.stderr text\bytes text\used)
            LowerOut\text_to_int\release(text)
            return: 0
    state_places_memory:
        state :@WalkState
        container :@KernelLmx
        return: int
        # one line on the error output when the list of the places of a container cannot be made for want of memory: the product
        # too, so that a refusal of memory of the walk is told from every other one (fable_pc, 22 December). It also sets places_short
        note:
            state\places_short := 1
            arena :@KernelArena state\arena
            text :@LowerText LowerOut\to_ref_text\new()
            if: text = 0
                return: 0
            LowerOut\text_word_to_int\add(text "places ")
            name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) container))
            if: name != 0
                LowerOut\text_lmx_to_int\add(text name)
            LowerOut\text_word_to_int\add(text ": no memory for the list of places")
            LowerOut\text_char_to_int\put(text '\n')
            Platform\stream_bytes_count\write(c.stderr text\bytes text\used)
            LowerOut\text_to_int\release(text)
            return: 0
    state_places_forget:
        state :@WalkState
        return: int
        # the rows and the table of the lists are given back with the indexes of the names (forget_scopes)
        run:
            status_summary :int Walk\state_places_summary\print(state)
            if: state\places = 0
                return: 0
            at :size_t 0U
            while: at < state\places_room
                if: state\places[at] != 0
                    row :@PlaceList (cast: (@PlaceList) state\places[at])
                    Memory\address\free(row\entries)
                    Memory\address\free((cast: (@) row))
                at := at + 1U
            Memory\address\free(state\places)
            state\places := 0
            state\places_room := 0U
            state\places_count := 0U
            return: 0
'''

# ---------------------------------------------------------------- walk: the hooks in the existing methods
RELEASE_OLD = "            Walk\\state_to_int\\forget_scopes(state)\n"
RELEASE_NEW = RELEASE_OLD + "            Walk\\state_places_forget\\run(state)\n"

BEFORE_HEAD_OLD = ("        before:\n"
                   "            arena :@KernelArena state\\arena\n"
                   "            if: container = 0\n"
                   "                return: 0\n")
BEFORE_HEAD_NEW = BEFORE_HEAD_OLD + (
    "            if: state\\places_mode = 0\n"
    "                state\\places_mode := 1\n"
    "                if: Platform\\name\\environment(\"LMX_PLACES_CHECK\") != 0\n"
    "                    state\\places_mode := 2\n"
    "            if: state\\places_mode = 2\n"
    "                Walk\\state_places_check\\run(state container)\n")

GROUP_ANCHOR = "    state_container_to_ref_index:\n"
ENTRY_ANCHOR = "        os_count :size_t, import_count :size_t\n"
STATE_ANCHOR = "        scope_age :size_t\n"


# the groups and the calls that only the check build has: the product (what is shared for main) leaves them out
CHECK_GROUPS = ['state_places_check', 'state_places_note', 'state_places_trace', 'state_places_rule', 'state_places_names',
                'state_places_name_note', 'state_places_answer', 'state_places_summary']
SUMMARY_CALL = '            status_summary :int Walk\\state_places_summary\\print(state)\n'


def drop_groups(text, names):
    """The text with the groups named in `names` removed (a group head is a line of four spaces, a name and a colon)."""
    out = []
    skipping = False
    for line in text.split('\n'):
        if re.match(r'^    [a-z_]+:$', line):
            skipping = line.strip()[:-1] in names
        if not skipping:
            out.append(line)
    return '\n'.join(out)


# the unit asks reached after each method: a list that could not be made (places_short) makes it answer 1, the memory answer of the walk
REACHED_OLD = ("        reached:\n"
               "            if: state\\flat = 0 || state\\callee = 0\n")
REACHED_NEW = ("        reached:\n"
               "            if: state\\places_short != 0\n"
               "                return: 1\n"
               "            if: state\\flat = 0 || state\\callee = 0\n")


def main():
    takers, layout_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    product = len(sys.argv) > 4 and sys.argv[4] == '--product'
    walk = load(takers)
    walk = replace_once(walk, RELEASE_OLD, RELEASE_NEW, 'release of the places')
    walk = replace_once(walk, REACHED_OLD, REACHED_NEW, 'reached answers 1 after a short list')
    groups = GROUPS
    if product:
        groups = replace_once(drop_groups(GROUPS, CHECK_GROUPS), SUMMARY_CALL, '', 'summary call of the check')
    else:
        walk = replace_once(walk, BEFORE_HEAD_OLD, BEFORE_HEAD_NEW, 'hook in before')
    walk = insert_once(walk, GROUP_ANCHOR, groups, True, 'groups of the places')
    layout = load(layout_path)
    layout = insert_once(layout, ENTRY_ANCHOR, LAYOUT_RECORDS, False, 'records of the places, after ScopeIndex')
    layout = insert_once(layout, STATE_ANCHOR, LAYOUT_STATE_FIELDS, False, 'state fields of the places')
    if not product:
        layout = insert_once(layout, STATE_ANCHOR, LAYOUT_CHECK_FIELDS, False, 'state fields of the check build')
    target = os.path.join(out, 'kernel-3', 'kernel')
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, 'walk.lm2'), 'wb') as f:
        f.write(walk.encode('utf-8'))
    with open(os.path.join(target, 'layout.lm2'), 'wb') as f:
        f.write(layout.encode('utf-8'))
    print('written: %s (walk %d lines, layout %d lines)' % (target, walk.count('\n'), layout.count('\n')))


if __name__ == '__main__':
    main()
