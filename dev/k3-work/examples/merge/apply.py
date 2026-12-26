#!/usr/bin/env python3
# merge of several sources in CODE (examples, 26 December 2026; opus, for 223), over kernel 221 (18faae8e54). «The first source of one merge supplies the model layout. A later compatible
# named field replaces its matching model slot; unmatched fields append in source order … replacement preserves the field position» (LMX_semantics 14.3.2); «One shared map covers all
# sources and fields» (14.3.3). An empty group supplies nothing: `merge(@M ())` is the model alone, as before. Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new, count=1):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == count, (name, old, text.count(old))
    texts[name] = text.replace(old, new)


# the copy of several sources by one map
lay("graph_transfer.lm2", """        source_destination_graph_eternal_roots:
            @KernelArena: source destination
            @KernelLmx: graph eternal_roots
            return: @KernelLmx
            copy:
""", """        context_merge:
            context :@KernelLmx
            sources :@KernelLmx
            why :@int
            return: @KernelLmx
            # THE MERGE OF SEVERAL SOURCES (LMX_semantics 14.3.2, 14.3.3): the first is the model, a later named field replaces the model's of that name, the others append in the order of the
            # sources, and one map covers all of them: the result is the copy of the model and every source is mapped to it before a cell is copied, so that a reference to any of them is one
            # to the result. 0 where it cannot be made: why 1 a later source gives a name another TYPE, 2 a later source carries code, 3 a source is no Structure, 0 the copy failed
            named_at:
                context :@KernelLmx
                owner :@KernelArena
                from :@@
                return: @KernelLmx
                name:
                    if: owner = 0
                        return: 0
                    fields :@TransferFields (cast: (@TransferFields) context\\storage)
                    if: owner = (cast: (@KernelArena) (fields\\source)@) && (fields\\external)@ = 0
                        return: Names\\arena_slot\\lookup(owner from)
                    return: Names\\arena_slot\\held(owner from)
            ---
            merged:
                fields :@TransferFields (cast: (@TransferFields) context\\storage)
                source_arena :@KernelArena (cast: (@KernelArena) (fields\\source)@)
                destination :@KernelArena (cast: (@KernelArena) (fields\\destination)@)
                list :@@ (cast: (@@) sources\\storage)
                model :@KernelLmx (cast: (@KernelLmx) list[0U])
                room :size_t 0U
                at :size_t 0U
                while: at < length(sources)
                    each :@KernelLmx (cast: (@KernelLmx) list[at])
                    # a Structure by the family of its TYPE, as the copy of a graph takes it (context_value)
                    of_each :@KernelLmx 0
                    held_by :@KernelArena GraphTransfer\\arena_address\\find(source_arena (cast: (@byte) each))
                    if: held_by != 0
                        of_each := GraphTransfer\\owner_value\\description(held_by (cast: (@byte) each))
                    if: of_each = 0 || ((cast: (@KernelTypeFields) of_each\\storage))\\family != Types\\arena_to_ref_lmx\\structure(source_arena)
                        why@ := 3
                        return: 0
                    room := room + length(each)
                    at := at + 1U
                values :@@ (cast: (@@) Memory\\count_size\\allocate(room + 1U sizeof(@)))
                slots :@@ (cast: (@@) Memory\\count_size\\allocate(room + 1U sizeof(@)))
                owners :@@ (cast: (@@) Memory\\count_size\\allocate(room + 1U sizeof(@)))
                names :@@ (cast: (@@) Memory\\count_size\\allocate(room + 1U sizeof(@)))
                # the source that replaced a model slot last, by its number plus one: a second field of one name in one source has no rule yet
                taken_by :@size_t (cast: (@size_t) Memory\\count_size\\allocate(room + 1U sizeof(size_t)))
                if: values = 0 || slots = 0 || owners = 0 || names = 0 || taken_by = 0
                    (fields\\error)@ := 1
                    return: 0
                count :size_t 0U
                of_model :size_t 0U
                at := 0U
                while: at < length(sources)
                    source :@KernelLmx (cast: (@KernelLmx) list[at])
                    owner :@KernelArena GraphTransfer\\arena_address\\find(source_arena (cast: (@byte) source))
                    cells :@@ (cast: (@@) source\\storage)
                    if: at != 0U
                        carried_code :@ 0
                        if: owner != 0 && Tables\\arena_key_body\\read(owner source @carried_code) != 0
                            (fields\\error)@ := 3
                            return: 0
                        if: carried_code != 0
                            why@ := 2
                    k :size_t 0U
                    while: k < length(source)
                        name :@KernelLmx GraphTransfer\\context_merge\\named_at\\name(context owner (cells + k))
                        taken :int 0
                        if: at != 0U && name != 0
                            j :size_t 0U
                            while: j < of_model && taken = 0
                                held :@KernelLmx (cast: (@KernelLmx) names[j])
                                if: held != 0 && length(held) = length(name) && Memory\\left_right_count\\compare((cast: (@char) held\\storage) (cast: (@char) name\\storage) length(name)) = 0
                                    # which of two same-named model slots a field replaces, or two fields of one source, is not said (14.3.2)
                                    if: taken_by[j] = at + 1U
                                        why@ := 4
                                    other :size_t j + 1U
                                    while: other < of_model
                                        twin :@KernelLmx (cast: (@KernelLmx) names[other])
                                        if: twin != 0 && length(twin) = length(name) && Memory\\left_right_count\\compare((cast: (@char) twin\\storage) (cast: (@char) name\\storage) length(name)) = 0
                                            why@ := 4
                                        other := other + 1U
                                    taken_by[j] := at + 1U
                                    if: values[j] != 0 && cells[k] != 0 && Records\\value\\type_of((cast: (@byte) values[j])) != Records\\value\\type_of((cast: (@byte) cells[k]))
                                        why@ := 1
                                    values[j] := cells[k]
                                    slots[j] := (cast: (@) (cells + k))
                                    owners[j] := (cast: (@) owner)
                                    taken := 1
                                j := j + 1U
                        if: taken = 0
                            values[count] := cells[k]
                            slots[count] := (cast: (@) (cells + k))
                            owners[count] := (cast: (@) owner)
                            names[count] := (cast: (@) name)
                            count := count + 1U
                        k := k + 1U
                    if: at = 0U
                        of_model := count
                    at := at + 1U
                made :@KernelLmx 0
                model_owner :@KernelArena GraphTransfer\\arena_address\\find(source_arena (cast: (@byte) model))
                if: why@ = 0
                    description :@KernelLmx GraphTransfer\\owner_value\\description(model_owner (cast: (@byte) model))
                    carried_type :@KernelLmx 0
                    if: description != 0
                        carried_type := GraphTransfer\\context_description\\localize(context description)
                    if: carried_type != 0
                        made := Records\\arena_description_parent_count\\create(destination carried_type model\\parent count)
                    if: made = 0 || GraphTransfer\\context_value\\context_source_value_description_bytes\\append(context (cast: (@byte) model) (cast: (@byte) made) description sizeof(KernelLmx)) != 0
                        (fields\\error)@ := 1
                        made := 0
                if: made != 0
                    made\\length := count
                    at := 1U
                    while: at < length(sources) && made != 0
                        if: GraphTransfer\\context_value\\context_source_value_description_bytes\\append(context (cast: (@byte) list[at]) (cast: (@byte) made) 0 0U) != 0
                            (fields\\error)@ := 1
                            made := 0
                        at := at + 1U
                if: made != 0 && count != 0U && GraphTransfer\\context_value\\context_source_value_description_bytes\\append(context (cast: (@byte) model\\storage) (cast: (@byte) made\\storage) 0 length(model) * sizeof(@)) != 0
                    (fields\\error)@ := 1
                    made := 0
                if: made != 0 && model\\parent != 0
                    above :@byte GraphTransfer\\context_value\\copy(context (cast: (@byte) model\\parent) 1)
                    if: above = 0
                        (fields\\error)@ := 1
                        made := 0
                    else:
                        sys.changeParent(made, (cast: (@KernelLmx) above))
                if: made != 0
                    into :@@ (cast: (@@) made\\storage)
                    at := 0U
                    while: at < count && made != 0
                        child :@byte GraphTransfer\\context_value\\copy(context (cast: (@byte) values[at]) 0)
                        if: child = 0 && values[at] != 0
                            (fields\\error)@ := 1
                            made := 0
                        else:
                            into[at] := child
                            if: owners[at] != 0 && GraphTransfer\\context_cell\\named(context (cast: (@KernelArena) owners[at]) (cast: (@@) slots[at]) (into + at)) != 0
                                made := 0
                        at := at + 1U
                if: made != 0 && model_owner != 0
                    body :@ 0
                    if: Tables\\arena_key_body\\read(model_owner model @body) != 0 || (body != 0 && GraphTransfer\\context_copied_body\\carry(context made body) != 0) || NativeRows\\source_destination_from_to_to_int\\carried(model_owner destination model made) != 0
                        (fields\\error)@ := 3
                        made := 0
                Memory\\address\\free(taken_by)
                Memory\\address\\free(names)
                Memory\\address\\free(owners)
                Memory\\address\\free(slots)
                Memory\\address\\free(values)
                return: made
        ---
        source_destination_graph_list:
            @KernelArena: source destination
            @KernelLmx: sources
            why :@int
            return: @KernelLmx
            merged:
                if: source = 0 || destination = 0 || sources = 0 || source\\ready = 0 || destination\\ready = 0
                    return: 0
                scratch :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(source) source\\chunk_size)
                if: scratch = 0
                    return: 0
                scratch_root :@KernelLmx
                scratch_root := Graph\\arena_parent_count\\create(scratch 0 0U)
                owner :@KernelLmx
                owner := Message\\arena_graph\\plain(scratch scratch_root)
                checkpoint :@KernelLmx
                checkpoint := Checkpoint\\scratch_arena\\mark(scratch destination)
                context :@KernelLmx
                context := scratch_source_destination_eternal_roots\\create(scratch source destination 0)
                result :@KernelLmx
                result := 0
                if: owner != 0 && checkpoint != 0 && context != 0
                    result := GraphTransfer\\context_merge\\merged(context sources why)
                    if: result != 0 && GraphTransfer\\env\\pointers(context) != 0
                        result := 0
                    ---
                if: result = 0 && checkpoint != 0
                    Checkpoint\\arena_point\\revert(destination checkpoint)
                GraphTransfer\\context_map\\close(context)
                Ownership\\arena\\release(scratch)
                return: result
        ---
        source_destination_graph_eternal_roots:
            @KernelArena: source destination
            @KernelLmx: graph eternal_roots
            return: @KernelLmx
            copy:
""")

# a later source is mapped to the result for the references alone: an ancestor's cell that holds it stays absent, the result bears the model's name there already (a name is of the value)
lay("graph_transfer.lm2", """                        known :@KernelLmx GraphTransfer\\context_row\\exact(context (cast: (@byte) from[index]))
                        if: known != 0
                            held :@TransferPairFields (cast: (@TransferPairFields) known\\storage)
                            into[index] := (held\\value)@
""", """                        known :@KernelLmx GraphTransfer\\context_row\\exact(context (cast: (@byte) from[index]))
                        if: known != 0
                            aliased :@TransferPairFields (cast: (@TransferPairFields) known\\storage)
                            if: (aliased\\description)@ = 0
                                known := 0
                        if: known != 0
                            held :@TransferPairFields (cast: (@TransferPairFields) known\\storage)
                            into[index] := (held\\value)@
""")

# the sources gathered, merged
lay("arrays.lm2", """        duplicate_fields_owner_to_ref_lmx:
            source :@KernelLmx
            owner :@KernelLmx
""", """        # the sources of one merge of several, gathered in their order into a list of the Thread's own
        merge_sources_count_to_ref_lmx:
            count :size_t
            return: @KernelLmx
            open:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                list :@KernelLmx 0
                if: arena != 0
                    list := Graph\\arena_parent_count\\create(arena 0 count)
                if: list = 0
                    Platform\\text\\abort("lmx: merge: there is no memory for its sources\\n")
                return: list
        ---
        merge_sources_at_to_ref_lmx:
            list :@KernelLmx
            at :size_t
            source :@KernelLmx
            return: @KernelLmx
            set:
                if: source = 0
                    Platform\\text\\abort("lmx: merge: there is nothing to copy from\\n")
                cells :@@ (cast: (@@) list\\storage)
                cells[at] := (cast: (@) source)
                return: list
        ---
        merged_list_why_to_ref_lmx:
            list :@KernelLmx
            why :@int
            return: @KernelLmx
            made:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: arena = 0
                    return: 0
                return: GraphTransfer\\source_destination_graph_list\\merged(arena arena list why)
        ---
        merged_list_to_ref_lmx:
            list :@KernelLmx
            return: @KernelLmx
            made:
                why :int 0
                made :@KernelLmx Arrays\\merged_list_why_to_ref_lmx\\made(list @why)
                if: made = 0
                    if: why = 1
                        Platform\\text\\abort("lmx: merge: a later source gives a name another TYPE\\n")
                    if: why = 2
                        Platform\\text\\abort("lmx: merge: a later source that carries code is not written yet\\n")
                    if: why = 4
                        Platform\\text\\abort("lmx: merge: a name that two fields of the model or of one source bear is not written yet\\n")
                    Platform\\text\\abort("lmx: merge: the copy could not be made\\n")
                return: made
        ---
        duplicate_fields_owner_to_ref_lmx:
            source :@KernelLmx
            owner :@KernelLmx
""")

# the translator: every cell that is no empty group is a source
lay("walk.lm2", """                    # the sources: one for copy; for merge one model and an empty group (more sources make a new layout: not written yet)
                    if: merging = 0 && length(holder) != 1U
                        return: Walk\\state_rule_to_int\\refuse(state "copy takes one source")
                    if: merging != 0
                        if: length(holder) != 2U || Records\\value\\type_of((cast: (@byte) operands[1])) != Types\\arena_to_ref_lmx\\structure(state\\arena) || length((cast: (@KernelLmx) operands[1])) != 0U
                            return: Walk\\state_form_to_int\\note(state "a merge of two sources in code" 0)
""", """                    # the sources: one for copy, at least two for merge (14.3); an empty group supplies nothing
                    if: merging = 0 && length(holder) != 1U
                        return: Walk\\state_rule_to_int\\refuse(state "copy takes one source")
                    if: merging != 0 && length(holder) < 2U
                        return: Walk\\state_rule_to_int\\refuse(state "merge takes at least two sources")
                    supplying :size_t 0U
                    if: merging != 0
                        over :size_t 0U
                        while: over < length(holder)
                            if: Records\\value\\type_of((cast: (@byte) operands[over])) != Types\\arena_to_ref_lmx\\structure(state\\arena) || length((cast: (@KernelLmx) operands[over])) != 0U
                                if: supplying = 0U
                                    source_frame := operands + over
                                supplying := supplying + 1U
                            over := over + 1U
                    if: supplying > 1U
                        opened :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "merge_sources_count_to_ref_lmx")
                        put_in :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "merge_sources_at_to_ref_lmx")
                        merged_of :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "merged_list_to_ref_lmx")
                        if: opened = 0 || put_in = 0 || merged_of = 0
                            return: Walk\\state_form_to_int\\note(state "merge: the tree has no Arrays\\\\merged_list_to_ref_lmx" 0)
                        kept_merging :@KernelLmx state\\callee
                        state\\callee := merged_of
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                            return: 2
                        each_at :size_t 0U
                        while: each_at < supplying
                            state\\callee := put_in
                            if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                                return: 2
                            each_at := each_at + 1U
                        state\\callee := opened
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_number_to_int\\write(text supplying) != 0 || LowerOut\\text_word_to_int\\add(text "U)") != 0
                            return: 2
                        state\\callee := kept_merging
                        numbered :size_t 0U
                        from :size_t 0U
                        while: from < length(holder)
                            if: Records\\value\\type_of((cast: (@byte) operands[from])) != Types\\arena_to_ref_lmx\\structure(state\\arena) || length((cast: (@KernelLmx) operands[from])) != 0U
                                if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text numbered) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0
                                    return: 2
                                one_of :int Walk\\state_slot_text_to_int\\node(state operands + from text)
                                if: one_of != 0
                                    return: one_of
                                if: LowerOut\\text_char_to_int\\put(text ')') != 0
                                    return: 2
                                numbered := numbered + 1U
                            from := from + 1U
                        if: LowerOut\\text_char_to_int\\put(text ')') != 0
                            return: 2
                        return: 0
""")

# the interpreter
lay("interpreter.lm2", """                merging :int (cast: (int) (length(holder) = 2U))
                if: merging != 0 && (Records\\value\\type_of((cast: (@byte) cells[1])) != Types\\arena_to_ref_lmx\\structure(arena) || length((cast: (@KernelLmx) cells[1])) != 0U)
                    return: Interpreter\\state_rule_to_int\\refuse(state "a merge of two sources in code is not interpreted yet")
                came :int Interpreter\\state_slot_to_int\\computed(state cells)
""", """                merging :int (cast: (int) (length(holder) >= 2U))
                supplying :size_t 0U
                if: merging != 0
                    over :size_t 0U
                    while: over < length(holder)
                        if: Records\\value\\type_of((cast: (@byte) cells[over])) != Types\\arena_to_ref_lmx\\structure(arena) || length((cast: (@KernelLmx) cells[over])) != 0U
                            if: supplying = 0U
                                cells := cells + over
                            supplying := supplying + 1U
                        over := over + 1U
                if: supplying > 1U
                    return: Interpreter\\state_slot_to_int\\merged_anew(state slot)
                came :int Interpreter\\state_slot_to_int\\computed(state cells)
""")
lay("interpreter.lm2", """                made :@KernelLmx 0
                if: merging != 0
                    made := Arrays\\merged_source_to_ref_lmx\\made(source)
                else:
                    made := Arrays\\copied_source_to_ref_lmx\\made(source)
                given\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                return: Interpreter\\flows\\next
""", """                made :@KernelLmx 0
                if: merging != 0
                    made := Arrays\\merged_source_to_ref_lmx\\made(source)
                else:
                    made := Arrays\\copied_source_to_ref_lmx\\made(source)
                given\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                return: Interpreter\\flows\\next
            # merge of several sources: each computed once in their order, one result of them all; the answer is of the TYPE of the first
            merged_anew:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                supplying :size_t 0U
                over :size_t 0U
                while: over < length(holder)
                    if: Records\\value\\type_of((cast: (@byte) cells[over])) != Types\\arena_to_ref_lmx\\structure(arena) || length((cast: (@KernelLmx) cells[over])) != 0U
                        supplying := supplying + 1U
                    over := over + 1U
                list :@KernelLmx Arrays\\merge_sources_count_to_ref_lmx\\open(supplying)
                first :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                if: first = 0
                    return: Interpreter\\flows\\memory
                numbered :size_t 0U
                over := 0U
                while: over < length(holder)
                    if: Records\\value\\type_of((cast: (@byte) cells[over])) != Types\\arena_to_ref_lmx\\structure(arena) || length((cast: (@KernelLmx) cells[over])) != 0U
                        came :int Interpreter\\state_slot_to_int\\computed(state cells + over)
                        if: came != Interpreter\\flows\\next
                            Memory\\address\\free(first)
                            return: came
                        given :@StaticValue state\\answer
                        if: given\\magnitude = 0ULL
                            Memory\\address\\free(first)
                            return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                        source :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) given\\magnitude))
                        if: Arena\\arena_address\\held_value(arena (cast: (@byte) source)) = 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) = 0
                            Memory\\address\\free(first)
                            return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
                        if: numbered = 0U
                            Memory\\destination_source_count\\copy(first state\\answer sizeof(StaticValue))
                        list := Arrays\\merge_sources_at_to_ref_lmx\\set(list numbered source)
                        numbered := numbered + 1U
                    over := over + 1U
                why :int 0
                made :@KernelLmx Arrays\\merged_list_why_to_ref_lmx\\made(list @why)
                Memory\\destination_source_count\\copy(state\\answer first sizeof(StaticValue))
                Memory\\address\\free(first)
                if: made = 0
                    if: why = 1
                        return: Interpreter\\state_rule_to_int\\refuse(state "a later source of a merge gives a name another TYPE")
                    if: why = 2
                        return: Interpreter\\state_rule_to_int\\refuse(state "a merge of a later source that carries code is not interpreted yet")
                    if: why = 4
                        return: Interpreter\\state_rule_to_int\\refuse(state "a merge of a name that two fields of the model or of one source bear is not interpreted yet")
                    return: Interpreter\\flows\\memory
                state\\answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                return: Interpreter\\flows\\next
""")
lay("interpreter.lm2", """(Printer\\arena_name_word\\equals(arena word "merge") != 0 && length(holder) = 2U)""", """(Printer\\arena_name_word\\equals(arena word "merge") != 0 && length(holder) >= 2U)""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
