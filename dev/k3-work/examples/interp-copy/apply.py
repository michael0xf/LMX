# apply.py KERNELFOLDER: `copy(@A)` and `merge(@A @B …)` of a Structure's body in the interpreter: its method has the sources' fields in its frame. With copy a name is the
# source's own record; with merge the activation takes a copy of it at the entry. interpreter.lm2 and layout.lm2; over the files of 203 (509167264) after texts' lent, own-count,
# forms, told, sys-arena (dev/k3-work/examples/COPY-MERGE-FRAME.md)
import sys, os

folder = sys.argv[1]
count = 0


def edit(name, old, new, times=1):
    global count
    path = os.path.join(folder, name)
    text = open(path, encoding='utf-8').read()
    assert text.count(old) == times, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8').write(text.replace(old, new))
    count += 1


edit('layout.lm2', '''            opens :@@
            open_count :size_t
''', '''            opens :@@
            open_count :size_t
            # for each name how a `copy` or `merge` of an outer level gives it: 0 not by one, 1 the source's record, 2 a copy of it for the activation, 3 given twice, 4 not interpreted
            kinds :@int
''')

# what the operators of one level give a name
edit('interpreter.lm2', '''        state_group_method_code_head_to_int:
            state :@InterpreterState
''', '''        arena_holder_label_kind_to_ref_ref:
            arena :@KernelArena
            holder :@KernelLmx
            label :@KernelLmx
            kind :@int
            return: @@
            # the source's cell that `copy(@A)` or `merge(@A @B …)` of holder's body gives the name from, the last source of a merge that has it; kind 0 nothing gives it, 1 copy, 2 merge, 3 two
            # operators give it, 4 a source names it otherwise than as one record, or two TYPEs
            sourced:
                kind@ := 0
                cells :@@ (cast: (@@) holder\\storage)
                found :@@ 0
                at :size_t 0U
                while: at < length(holder)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) != Printer\\field\\frame || word = 0 || Printer\\arena_name\\composite(arena word) != 0
                        at := at + 1U
                        continue
                    copying :int (cast: (int) (Printer\\arena_name_word\\equals(arena word "copy") != 0))
                    merging :int (cast: (int) (Printer\\arena_name_word\\equals(arena word "merge") != 0))
                    call :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: (copying = 0 || length(call) != 1U) && (merging = 0 || length(call) < 2U)
                        at := at + 1U
                        continue
                    given :@@ (cast: (@@) call\\storage)
                    chosen :@@ 0
                    model :@KernelLmx 0
                    k :size_t 0U
                    while: k < length(call)
                        if: Records\\value\\type_of((cast: (@byte) given[k])) != Types\\arena_to_ref_lmx\\structure(arena)
                            break
                        mark :@KernelLmx Names\\arena_slot\\lookup(arena given + k)
                        written :@KernelLmx (cast: (@KernelLmx) given[k])
                        if: mark = 0 || Printer\\arena_name_word\\equals(arena mark "@") = 0 || length(written) != 1U || Printer\\arena_place\\field(arena (cast: (@@) written\\storage)) != Printer\\field\\atom
                            break
                        source :@KernelLmx Builder\\arena_level_name_to_ref_lmx\\upward(arena holder\\parent Names\\arena_slot\\lookup(arena (cast: (@@) written\\storage)))
                        if: source = 0
                            break
                        items :@@ (cast: (@@) source\\storage)
                        j :size_t 0U
                        while: j < length(source)
                            if: Names\\arena_slot\\lookup(arena items + j) = label
                                if: Printer\\arena_place\\field(arena items + j) != Printer\\field\\record
                                    kind@ := 4
                                    return: 0
                                of :@KernelLmx Records\\value\\type_of((cast: (@byte) items[j]))
                                if: model != 0 && of != model
                                    kind@ := 4
                                    return: 0
                                model := of
                                chosen := items + j
                            j := j + 1U
                        k := k + 1U
                    if: chosen != 0 && k = length(call)
                        if: found != 0
                            kind@ := 3
                            return: 0
                        found := chosen
                        if: copying != 0
                            kind@ := 1
                        else:
                            kind@ := 2
                    at := at + 1U
                return: found
        ---
        state_group_method_code_head_to_int:
            state :@InterpreterState
''')

# the list: a name that a level above the method takes from a copy or merge
edit('interpreter.lm2', '''                                here := here\\parent
                            if: label != 0
                                if: head\\count = head\\room''', '''                                here := here\\parent
                            # the level of the group and those above it may take the name from a `copy` or `merge`: the nearest level that declares or gives it decides
                            given_kind :int 0
                            if: Interpreter\\arena_code_name_to_int\\declared(arena method label) = 0
                                level :@KernelLmx group
                                while: level != 0 && level\\parent != 0 && given_kind = 0
                                    given_cell :@@ Interpreter\\arena_holder_label_kind_to_ref_ref\\sourced(arena level label @given_kind)
                                    own_cells :@@ (cast: (@@) level\\storage)
                                    own_at :size_t 0U
                                    declares :int 0
                                    while: own_at < length(level)
                                        own_field :int Printer\\arena_place\\field(arena own_cells + own_at)
                                        if: (own_field = Printer\\field\\record || own_field = Printer\\field\\declaration) && Names\\arena_slot\\lookup(arena own_cells + own_at) = label
                                            declares := 1
                                        own_at := own_at + 1U
                                    if: declares != 0
                                        if: given_kind != 0
                                            given_kind := 3
                                        break
                                    if: given_kind = 1 || given_kind = 2
                                        record := given_cell
                                        open := 0
                                    level := level\\parent
                            if: label != 0
                                if: head\\count = head\\room''')

edit('interpreter.lm2', '''                                    if: slots = 0 || labels = 0 || opens = 0
                                        Memory\\address\\free(opens)''', '''                                    kinds :@int (cast: (@int) Memory\\count_size\\allocate(more sizeof(int)))
                                    if: slots = 0 || labels = 0 || opens = 0 || kinds = 0
                                        Memory\\address\\free(kinds)
                                        Memory\\address\\free(opens)''')
edit('interpreter.lm2', '''                                        Memory\\destination_source_count\\copy(opens head\\opens head\\count * sizeof(@))
''', '''                                        Memory\\destination_source_count\\copy(opens head\\opens head\\count * sizeof(@))
                                        Memory\\destination_source_count\\copy(kinds head\\kinds head\\count * sizeof(int))
                                    Memory\\address\\free(head\\kinds)
                                    head\\kinds := kinds
''')
edit('interpreter.lm2', '''                                head\\opens[head\\count] := (cast: (@) open)
''', '''                                head\\opens[head\\count] := (cast: (@) open)
                                head\\kinds[head\\count] := given_kind
''')
edit('interpreter.lm2', '''                    Memory\\address\\free(head\\opens)
                    head\\opens := 0
''', '''                    Memory\\address\\free(head\\opens)
                    head\\opens := 0
                    Memory\\address\\free(head\\kinds)
                    head\\kinds := 0
''')

# the entry of a method
edit('interpreter.lm2', '''                    if: head\\slots[at] = 0
                        at := at + 1U
                        continue
''', '''                    if: head\\kinds[at] = 3
                        return: Interpreter\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                    if: head\\kinds[at] = 4
                        return: Interpreter\\state_rule_to_int\\refuse(state "a name that a copy or merge gives otherwise than as one value is not interpreted yet")
                    if: head\\slots[at] = 0
                        at := at + 1U
                        continue
                    if: head\\kinds[at] != 0
                        sourced_slot :@@ (cast: (@@) head\\slots[at])
                        sourced_held :@byte (cast: (@byte) sourced_slot@)
                        sourced_type :@KernelLmx Records\\value\\type_of(sourced_held)
                        if: Interpreter\\state_type_to_ref_lmx\\element(state sourced_type) != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "an Array that a copy or merge gives is not interpreted yet")
                        if: Interpreter\\state_name_to_ref_ref\\visible(state label) = 0
                            # copy: the frame's name is the source's record itself; merge: a record of the activation's own, as the graph holds the source now
                            frame_record :@byte sourced_held
                            if: head\\kinds[at] = 2
                                frame_record := Records\\arena_description_source\\write(arena sourced_type (cast: (@) sourced_held))
                                if: frame_record = 0
                                    return: Interpreter\\flows\\memory
                            bound :int Interpreter\\state_slot_name_record_to_int\\declare(state sourced_slot label frame_record)
                            if: bound != Interpreter\\flows\\next
                                return: bound
                        at := at + 1U
                        continue
''')
print('interp-copy', count)
