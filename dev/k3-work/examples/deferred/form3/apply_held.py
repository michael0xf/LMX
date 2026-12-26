#!/usr/bin/env python3
# form 3, the translator, step 2 (examples, 26 December 2026; way A of fable_pc): a receiver that reads the name its call declares is written once for each such name and TYPE; the place
# stands in the caller and its address is the last actual. Over 220 (700447ced0), which holds step 1. Usage: apply_held.py KERNELFOLDER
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


lay("layout.lm2", """            piece_receiver :@KernelLmx
""", """            piece_receiver :@KernelLmx
            # THE VARIANT OF A RECEIVER THAT READS WHAT ITS CALL DECLARES (LMX_semantics 7.7): the key of the last call step, the key and group of the call being named, and, while the text of a
            # variant is written, its method, the declared name, its TYPE and the word of the TYPE
            call_held :@KernelLmx
            call_held_callee :@KernelLmx
            held_key :@KernelLmx
            held_group :@KernelLmx
            held_method :@KernelLmx
            held_name :@KernelLmx
            held_type :@KernelLmx
            held_word :@KernelLmx
            # the calls that hand a declaration their method does not read: the method, the declared name, the caller. A name the method does not declare is then told at the call
            foreign_callees :@@
            foreign_names :@@
            foreign_callers :@@
            foreign_count :size_t, foreign_room :size_t
            foreign_said :@char
            foreign_said_name :@KernelLmx
            foreign_said_caller :@KernelLmx
""")

lay("walk.lm2", """        state_slot_to_ref_ref_piece:
            state :@WalkState
""", """        state_held_to_ref_lmx:
            state :@WalkState
            callee :@KernelLmx
            cell :@@
            return: @KernelLmx
            # the name that the declaration at cell, or at `label := declaration`, declares where callee reads it and declares none of that name; the word of its TYPE into state held_word. 0
            # where the cell is no such declaration
            named:
                arena :@KernelArena state\\arena
                if: callee = 0 || cell = 0
                    return: 0
                written :@@ cell
                if: Printer\\arena_place\\field(arena written) = Printer\\field\\frame
                    label :@KernelLmx Names\\arena_slot\\lookup(arena written)
                    if: label = 0 || Printer\\arena_name_word\\equals(arena label ":=") = 0
                        return: 0
                    outer :@KernelLmx (cast: (@KernelLmx) written@)
                    if: length(outer) != 2U
                        return: 0
                    written := (cast: (@@) outer\\storage) + 1U
                decl :@@ Walk\\state_slot_to_ref_ref_piece\\declaration(state written)
                if: decl = 0
                    return: 0
                name :@KernelLmx Names\\arena_slot\\lookup(arena decl)
                if: name = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) decl@)
                if: length(holder) != 3U
                    return: 0
                members :@@ (cast: (@@) holder\\storage)
                if: Printer\\arena_place\\field(arena members + 1) != Printer\\field\\atom
                    return: 0
                if: Walk\\state_method_reads_to_int\\method(state callee name) = 0
                    return: 0
                # the name must be none that the receiver sees: an input of its own, a place of its owners, a method or a Structure are not the call's to declare
                kept :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                kept_list :@KernelLmx state\\list
                kept_index :size_t state\\index
                kept_method :@KernelLmx state\\method
                kept_group :@KernelLmx state\\group
                own :c.NameHit sys.c\\zero(c.NameHit)
                state\\wanted := name
                state\\list := callee
                state\\index := (cast: (size_t) -1)
                state\\method := callee
                state\\group := callee\\parent
                seen :int Walk\\state_into_to_int\\find(state @own)
                if: seen = 0 && Walk\\state_name_to_ref_lmx\\structure(state name) != 0
                    seen := 1
                state\\wanted := kept
                state\\found := kept_found
                state\\list := kept_list
                state\\index := kept_index
                state\\method := kept_method
                state\\group := kept_group
                if: seen != 0
                    return: 0
                state\\held_word := Names\\arena_slot\\lookup(arena members + 1)
                return: name
        ---
        state_held_call_to_ref_lmx:
            state :@WalkState
            callee :@KernelLmx
            call :@KernelLmx
            return: @KernelLmx
            # the key of the variant that the call asks of callee: the byte 1, the word of the TYPE, the byte 1, the declared name; 0 for the method as it is
            key:
                arena :@KernelArena state\\arena
                if: callee = 0 || call = 0
                    return: 0
                cells :@@ (cast: (@@) call\\storage)
                at :size_t 0U
                while: at < length(call)
                    kept_word :@KernelLmx state\\held_word
                    name :@KernelLmx Walk\\state_held_to_ref_lmx\\named(state callee cells + at)
                    if: name != 0
                        text :@LowerText LowerOut\\to_ref_text\\new()
                        if: text = 0
                            return: 0
                        if: LowerOut\\text_char_to_int\\put(text '\\001') != 0 || LowerOut\\text_lmx_to_int\\add(text state\\held_word) != 0 || LowerOut\\text_char_to_int\\put(text '\\001') != 0 || LowerOut\\text_lmx_to_int\\add(text name) != 0
                            return: 0
                        made :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) text\\bytes) text\\used)
                        LowerOut\\text_to_int\\release(text)
                        state\\held_word := kept_word
                        return: made
                    state\\held_word := kept_word
                    at := at + 1U
                return: 0
        ---
        state_foreign_call_to_int:
            state :@WalkState
            callee :@KernelLmx
            call :@KernelLmx
            return: int
            # remember the call where it hands a declaration that callee does not read; 1 where memory is short
            noted:
                arena :@KernelArena state\\arena
                if: callee = 0 || call = 0 || state\\method = 0
                    return: 0
                cells :@@ (cast: (@@) call\\storage)
                at :size_t 0U
                while: at < length(call)
                    written :@@ cells + at
                    if: Printer\\arena_place\\field(arena written) = Printer\\field\\frame
                        label :@KernelLmx Names\\arena_slot\\lookup(arena written)
                        outer :@KernelLmx (cast: (@KernelLmx) written@)
                        if: label != 0 && Printer\\arena_name_word\\equals(arena label ":=") != 0 && length(outer) = 2U
                            written := (cast: (@@) outer\\storage) + 1U
                    decl :@@ Walk\\state_slot_to_ref_ref_piece\\declaration(state written)
                    if: decl != 0 && Names\\arena_slot\\lookup(arena decl) != 0
                        if: state\\foreign_count >= state\\foreign_room
                            wide :size_t state\\foreign_room * 2U + 8U
                            more0 :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\foreign_callees) state\\foreign_count * sizeof(@) wide * sizeof(@))
                            more1 :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\foreign_names) state\\foreign_count * sizeof(@) wide * sizeof(@))
                            more2 :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\foreign_callers) state\\foreign_count * sizeof(@) wide * sizeof(@))
                            if: more0 = 0 || more1 = 0 || more2 = 0
                                return: 1
                            state\\foreign_callees := (cast: (@@) more0)
                            state\\foreign_names := (cast: (@@) more1)
                            state\\foreign_callers := (cast: (@@) more2)
                            state\\foreign_room := wide
                        state\\foreign_callees[state\\foreign_count] := (cast: (@) callee)
                        state\\foreign_names[state\\foreign_count] := (cast: (@) Names\\arena_slot\\lookup(arena decl))
                        state\\foreign_callers[state\\foreign_count] := (cast: (@) state\\method)
                        state\\foreign_count := state\\foreign_count + 1U
                        return: 0
                    at := at + 1U
                return: 0
        ---
        state_foreign_name_to_int:
            state :@WalkState
            name :@KernelLmx
            return: int
            # 1 where the name that the method being written does not declare is refused at a call that hands it a declaration of another name
            said:
                arena :@KernelArena state\\arena
                at :size_t 0U
                while: at < state\\foreign_count
                    if: state\\foreign_callees[at] = (cast: (@) state\\method) && state\\foreign_names[at] != (cast: (@) name)
                        text :@LowerText LowerOut\\to_ref_text\\new()
                        if: text = 0
                            return: 0
                        if: LowerOut\\text_word_to_int\\add(text "The call of ") != 0 || LowerOut\\text_lmx_to_int\\add(text Names\\arena_address\\lookup(arena (cast: (@) state\\method))) != 0 || LowerOut\\text_word_to_int\\add(text " hands a declaration of ") != 0 || LowerOut\\text_lmx_to_int\\add(text (cast: (@KernelLmx) state\\foreign_names[at])) != 0 || LowerOut\\text_word_to_int\\add(text ", and the method reads a name that is declared nowhere:") != 0 || LowerOut\\text_char_to_int\\put(text '\\0') != 0
                            return: 0
                        # the walk tries a method again after a refusal: the words are kept and take the place of the note where the method is given up
                        state\\foreign_said := (cast: (@char) text\\bytes)
                        state\\foreign_said_name := name
                        state\\foreign_said_caller := (cast: (@KernelLmx) state\\foreign_callers[at])
                        return: 0
                    at := at + 1U
                return: 0
        ---
        state_held_key_to_int:
            state :@WalkState
            key :@KernelLmx
            node :@KernelLmx
            return: int
            # 1 where key is that of a variant of a receiver: the text of node is written with the name and TYPE it gives
            entered:
                arena :@KernelArena state\\arena
                if: key = 0 || length(key) < 3U
                    return: 0
                chars :@char (cast: (@char) key\\storage)
                if: chars[0U] != '\\001'
                    return: 0
                at :size_t 1U
                while: at < length(key) && chars[at] != '\\001'
                    at := at + 1U
                word :@KernelLmx Names\\arena_bytes_count\\intern(arena chars + 1U at - 1U)
                state\\held_name := Names\\arena_bytes_count\\intern(arena chars + at + 1U length(key) - at - 1U)
                status :int 0
                read :@KernelLmx Walk\\state_view_to_ref_lmx\\classify(state word @status 0 0 Walk\\state_head_to_ref_lmx\\base(state word))
                if: read = 0
                    read := Walk\\state_head_to_ref_lmx\\pointed(state word)
                state\\held_type := read
                state\\held_word := word
                state\\held_method := node
                state\\held_key := key
                state\\held_group := node\\parent
                return: 1
        ---
        state_slot_to_ref_ref_piece:
            state :@WalkState
""")

# the call step fixes the variant before the name is written
lay("walk.lm2", """                state\\call_bound := bound
                if: through != 0
""", """                state\\call_bound := bound
                state\\call_held := 0
                if: through = 0
                    state\\call_held := Walk\\state_held_call_to_ref_lmx\\key(state callee invoked)
                    state\\call_held_callee := callee
                    if: state\\call_held = 0 && Walk\\state_foreign_call_to_int\\noted(state callee invoked) != 0
                        return: 2
                if: through != 0
""")

lay("walk.lm2", """                if: generic != 0
                    state\\auto_name := generic
                    state\\auto_type := state\\call_bound
                spelled_outcome :int path_name()
""", """                if: generic != 0
                    state\\auto_name := generic
                    state\\auto_type := state\\call_bound
                kept_held_key :@KernelLmx state\\held_key
                kept_held_group :@KernelLmx state\\held_group
                # the key is of the call whose step fixed it: the walk names calls of its own with no step of theirs
                state\\held_key := 0
                if: state\\callee != 0 && state\\call_held != 0 && state\\callee = state\\call_held_callee
                    state\\held_key := state\\call_held
                    state\\held_group := Walk\\method_group_to_ref_lmx\\of(state state\\callee)
                spelled_outcome :int path_name()
                state\\held_key := kept_held_key
                state\\held_group := kept_held_group
""")

# the list of the reached keys the variant
lay("walk.lm2", """                    bound := state\\auto_type
                # the table of the list: found by the address of the method""", """                    bound := state\\auto_type
                if: bound = 0 && state\\held_key != 0 && Walk\\method_group_to_ref_lmx\\of(state state\\callee) = state\\held_group
                    bound := state\\held_key
                # the table of the list: found by the address of the method""")

# the C name of the variant
lay("walk.lm2", """            variant:
                arena :@KernelArena state\\arena
                if: state\\auto_type != 0""", """            variant:
                arena :@KernelArena state\\arena
                if: state\\held_key != 0 && node = state\\held_group
                    if: LowerOut\\text_word_to_int\\add(text "lmh") != 0
                        return: 1
                    key_chars :@char (cast: (@char) state\\held_key\\storage)
                    key_at :size_t 0U
                    while: key_at < length(state\\held_key)
                        if: key_chars[key_at] = '\\001'
                            if: LowerOut\\text_char_to_int\\put(text '_') != 0
                                return: 1
                        else:
                            if: key_chars[key_at] = '@'
                                if: LowerOut\\text_word_to_int\\add(text "ptr_") != 0
                                    return: 1
                            else:
                                if: LowerOut\\text_char_to_int\\put(text key_chars[key_at]) != 0
                                    return: 1
                        key_at := key_at + 1U
                    if: LowerOut\\text_char_to_int\\put(text '_') != 0
                        return: 1
                if: state\\auto_type != 0""")

# the declared name in the text of the variant: its TYPE, and its text
lay("walk.lm2", """                seen :int Walk\\state_into_to_int\\find(state @met)
                if: seen = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                # a variable declared by a TYPE of C""", """                seen :int Walk\\state_into_to_int\\find(state @met)
                if: seen = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                if: seen = 0 && state\\held_name != 0 && name = state\\held_name && state\\method = state\\held_method
                    out\\sort := Operations\\sorts\\value
                    out\\type := state\\held_type
                    state\\rule := "a name the call of this variant declares is of the TYPE it declares"
                    return: 0
                # a variable declared by a TYPE of C""")

lay("walk.lm2", """                seen :int Walk\\state_into_to_int\\find(state @met)
                if: seen = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                # a word that no declaration has""", """                seen :int Walk\\state_into_to_int\\find(state @met)
                if: seen = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                if: seen = 0 && state\\held_name != 0 && state\\wanted = state\\held_name && state\\method = state\\held_method
                    if: LowerOut\\text_word_to_int\\add(text "lm_h_") != 0 || LowerOut\\text_lmx_to_int\\add(text state\\held_name) != 0 || LowerOut\\text_char_to_int\\put(text '@') != 0
                        return: 2
                    return: 0
                # a word that no declaration has""")

# the address of the caller's place is the last actual
lay("walk.lm2", """                    if: values[at] != 0 && Walk\\state_group_name_to_int_piece\\handed(state group state\\bind_callee (cast: (@KernelLmx) names[at])) != 0
                        if: state\\piece_statement = 0
""", """                    if: values[at] != 0 && Walk\\state_group_name_to_int_piece\\handed(state group state\\bind_callee (cast: (@KernelLmx) names[at])) != 0
                        if: Walk\\state_held_to_ref_lmx\\named(state state\\bind_callee (cast: (@@) values[at])) != 0
                            held_number := state\\pieces_written + 1U
                        if: state\\piece_statement = 0
""")

lay("walk.lm2", """                outcome :int Walk\\state_slot_text_to_int\\hidden(state slot text)
                if: outcome != 0
                    return: outcome
                if: LowerOut\\text_char_to_int\\put(text ')') != 0
""", """                outcome :int Walk\\state_slot_text_to_int\\hidden(state slot text)
                if: outcome != 0
                    return: outcome
                if: held_number != 0U
                    if: LowerOut\\text_word_to_int\\add(text ", @lm_it") != 0 || LowerOut\\text_number_to_int\\write(text held_number) != 0
                        return: 2
                if: LowerOut\\text_char_to_int\\put(text ')') != 0
""")

# `parent` of what an input holds is not written: the C it gave was no C (`step->parent` of a `void *`)
lay("walk.lm2", """            queried:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 1U
                    return: Walk\\state_form_to_int\\note(state "call_parent" "A call whose lexical parent is needed here is not written yet.")
""", """            queried:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 1U
                    return: Walk\\state_form_to_int\\note(state "call_parent" "A call whose lexical parent is needed here is not written yet.")
                of_word :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))
                if: of_word != 0 && Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) = Printer\\field\\atom && Walk\\state_word_to_int_supplied\\supplied(state of_word) != 0
                    state\\wanted := of_word
                    return: Walk\\state_form_to_int\\note(state "call_parent" "The parent of what an input holds is not written yet.")
""")

lay("walk.lm2", """                    if: Walk\\state_word_to_int\\undeclared(state name) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
                    # the scope sign""", """                    if: seen = 0 && Walk\\state_foreign_name_to_int\\said(state name) != 0
                        return: 1
                    if: Walk\\state_word_to_int\\undeclared(state name) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
                    # the scope sign""")

lay("walk.lm2", """                            if: Walk\\state_word_to_int\\undeclared(state label) != 0
                                return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
""", """                            if: Walk\\state_foreign_name_to_int\\said(state label) != 0
                                return: 1
                            if: Walk\\state_word_to_int\\undeclared(state label) != 0
                                return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
""")

walk = texts["walk.lm2"]
start = walk.index("            bind_write:")
line = walk.index("\n", start) + 1
eol = "\r\n" if "\r\n" in walk else "\n"
texts["walk.lm2"] = walk[:line] + "                held_number :size_t 0U" + eol + walk[line:]

# the unit writes the variant: its names, its header
lay("unit.lm2", """                    if: bound != 0
                        state\\auto_name := Walk\\state_auto_to_ref_lmx\\of_group(state group)
                        state\\auto_type := bound
""", """                    if: bound != 0 && Walk\\state_held_key_to_int\\entered(state bound node) = 0
                        state\\auto_name := Walk\\state_auto_to_ref_lmx\\of_group(state group)
                        state\\auto_type := bound
""")
lay("unit.lm2", """                    state\\auto_name := 0
                    state\\auto_type := 0
                    if: outcome != 0
""", """                    state\\auto_name := 0
                    state\\auto_type := 0
                    state\\held_key := 0
                    state\\held_group := 0
                    state\\held_method := 0
                    state\\held_name := 0
                    if: outcome != 0
""")
# a statement refused for a name its call declares another of is told at the call, a rule's refusal
lay("unit.lm2", """                line :@LowerText LowerOut\\to_ref_text\\new()
                if: line = 0
                    return: 1
                if: outcome = 0
                    LowerOut\\text_word_to_int\\add(line "M|")
""", """                if: outcome != 0 && outcome != 2 && state\\foreign_said != 0 && state\\form_name = state\\foreign_said_name
                    state\\form := state\\foreign_said
                    state\\form_sentence := 0
                    state\\ruled := 1
                    state\\method := state\\foreign_said_caller
                line :@LowerText LowerOut\\to_ref_text\\new()
                if: line = 0
                    return: 1
                if: outcome = 0
                    LowerOut\\text_word_to_int\\add(line "M|")
""")
lay("unit.lm2", """                    if: Walk\\state_holder_size_text_size_to_int\\context_taken(state holder 0U state\\unit 8U) != 0
                        Unit\\arena_refused_word_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) state\\form state\\wanted)
                        return: 1
""", """                    if: Walk\\state_holder_size_text_size_to_int\\context_taken(state holder 0U state\\unit 8U) != 0
                        Unit\\arena_refused_word_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) state\\form state\\wanted)
                        return: 1
                    if: state\\held_name != 0
                        if: LowerOut\\text_word_to_int\\add(state\\unit "        lm_h_") != 0 || LowerOut\\text_lmx_to_int\\add(state\\unit state\\held_name) != 0 || LowerOut\\text_word_to_int\\add(state\\unit " :@") != 0 || LowerOut\\text_lmx_to_int\\add(state\\unit state\\held_word) != 0 || LowerOut\\text_word_to_int\\add(state\\unit "\\n") != 0
                            return: 1
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
