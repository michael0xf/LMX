# apply.py KERNEL: a group written in code as the source of `copy` and `merge` (fable_pc, 29 December 2026; README.md): computed at every run into a Structure of the frame with records of its own;
# the text in the graph does not change. Laid after import-inside and copy-empty (texts)
import sys,os
K=sys.argv[1]
def ed(f,prs):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,c,n in prs:
        if s.count(a)!=n: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s)
# the one question of both roads
s=open(os.path.join(K,'printer.lm2'),encoding='utf-8',newline='').read()
a='''            # 1 where the place holds a group in brackets with nothing in it, `()`; a call without inputs, `f()`, has a head and is none
'''
if s.count(a)!=1: sys.exit('printer.lm2: empty_group (copy-empty is laid first)')
s=s.replace(a,'''            # 1 where the place holds a group in brackets of written fields, `(value :int 2)`, `(4 5)`, `(x :int n + 1, 7)`: records, literals, declarations and such groups. One
            # field alone is a group where it is named: a bare value in brackets is that value (LMX_semantics, expression and array boundaries)
            written_group:
                if: field() != Printer\\field\\group
                    return: 0
                node :@KernelLmx (cast: (@KernelLmx) place@)
                while: length(node) = 1U && Printer\\arena_place\\field(arena (cast: (@@) node\\storage)) = Printer\\field\\group
                    node := (cast: (@KernelLmx) ((cast: (@@) node\\storage))[0])
                if: Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                fields :size_t 0U
                named :size_t 0U
                at :size_t 0U
                while: at < length(node)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    if: kind = Printer\\field\\comment || kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                        at := at + 1U
                        continue
                    if: kind = Printer\\field\\group
                        if: Printer\\arena_place\\written_group(arena cells + at) = 0
                            return: 0
                    else:
                        if: kind != Printer\\field\\record && kind != Printer\\field\\literal && kind != Printer\\field\\declaration
                            return: 0
                        if: kind != Printer\\field\\literal
                            named := named + 1U
                    fields := fields + 1U
                    at := at + 1U
                return: (cast: (int) (fields > 1U || named != 0U))
'''+a)
open(os.path.join(K,'printer.lm2'),'w',encoding='utf-8',newline='').write(s)
ed('arrays.lm2',[('''        empty_to_ref_lmx:
            return: @KernelLmx
''','''        # A GROUP WRITTEN IN CODE as the source of `copy` or `merge` (dev/k3-work/texts/group-literal/README.md): the Structure of this run, with a record of its own for each field; the
        # written one is not touched. A field whose value is computed keeps the cell of its declaration until `placed` puts the record of its value there
        group_source_to_ref_lmx:
            source :@KernelLmx
            return: @KernelLmx
            fresh:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                made :@KernelLmx 0
                if: arena != 0 && source != 0
                    made := Graph\\arena_parent_count\\create(arena 0 length(source))
                if: made = 0
                    Platform\\text\\abort("lmx: a written group: there is no memory for its Structure\\n")
                made\\length := length(source)
                from :@@ (cast: (@@) source\\storage)
                into :@@ (cast: (@@) made\\storage)
                at :size_t 0U
                while: at < length(source)
                    child :@byte (cast: (@byte) from[at])
                    into[at] := (cast: (@) child)
                    if: child != 0
                        name :@KernelLmx Names\\arena_slot\\lookup(arena from + at)
                        kind :@KernelLmx Records\\value\\type_of(child)
                        own :@byte 0
                        if: kind = Types\\arena_to_ref_lmx\\structure(arena)
                            # an inner group is made anew; the cell of a declaration, which its name tells, waits for its value
                            if: name = 0
                                own := (cast: (@byte) Arrays\\group_source_to_ref_lmx\\fresh((cast: (@KernelLmx) child)))
                        else:
                            if: Types\\item\\bytes(kind) = 0U
                                own := (cast: (@byte) Records\\arena_description\\fresh(arena kind))
                            else:
                                own := (cast: (@byte) Records\\arena_description_source\\write(arena kind child))
                            if: own = 0
                                Platform\\text\\abort("lmx: a written group: there is no memory for a field\\n")
                        if: own != 0
                            into[at] := (cast: (@) own)
                            if: name != 0 && Names\\arena_slot_record\\bind(arena into + at name) != 0
                                Platform\\text\\abort("lmx: a written group: there is no memory for a name\\n")
                    at := at + 1U
                return: made
        ---
        group_at_cell_to_int:
            group :@KernelLmx
            at :size_t
            cell :@
            return: int
            # the record of a computed field into its slot, under the name of the declaration that stood there
            placed:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                into :@@ (cast: (@@) group\\storage)
                name :@KernelLmx Names\\arena_slot\\lookup(arena into + at)
                into[at] := cell
                if: name != 0 && Names\\arena_slot_record\\bind(arena into + at name) != 0
                    Platform\\text\\abort("lmx: a written group: there is no memory for a name\\n")
                return: 0
        ---
        empty_to_ref_lmx:
            return: @KernelLmx
''',1)])
source=r"""        # A GROUP WRITTEN IN CODE AS A SOURCE of `copy` or `merge`: lines before the statement make the Structure of this run and store each computed value once, in the order written; the source is
        # then its local. Any other source is written as it stands
        state_slot_text_to_int_source:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            written:
                arena :@KernelArena state\arena
                if: Printer\arena_place\written_group(arena slot) = 0
                    return: Walk\state_slot_text_to_int\node(state slot text)
                if: state\literal_indent = 0U || Walk\state_slot_guarded_to_int\within(state state\statement_cell slot 0) != 0
                    return: Walk\state_form_to_int\note(state "a written group as a source where C decides whether it is computed: take it into a place of its own first" 0)
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                while: length(node) = 1U && Printer\arena_place\field(arena (cast: (@@) node\storage)) = Printer\field\group
                    node := (cast: (@KernelLmx) ((cast: (@@) node\storage))[0])
                state\array_serial := state\array_serial + 1U
                serial :size_t state\array_serial
                made :int Walk\state_node_serial_to_int_source\made(state node serial)
                if: made != 0
                    return: made
                if: LowerOut\text_word_to_int\add(text "lm_v") != 0 || LowerOut\text_number_to_int\write(text serial) != 0
                    return: 2
                return: 0
        ---
        state_node_serial_to_int_source:
            state :@WalkState
            node :@KernelLmx
            serial :size_t
            return: int
            # the lines of one written group, each composed apart: a value may itself put lines before the statement
            made:
                arena :@KernelArena state\arena
                indent :size_t state\literal_indent - 1U
                making :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "group_source_to_ref_lmx")
                placing :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "group_at_cell_to_int")
                celling :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "local_cell")
                if: making = 0 || placing = 0 || celling = 0
                    return: Walk\state_form_to_int\note(state "a written group as a source: the tree has no Arrays\\group_source_to_ref_lmx" 0)
                line :@LowerText LowerOut\to_ref_text\new()
                if: line = 0
                    return: 2
                kept :@KernelLmx state\callee
                state\callee := making
                failed :int 0
                if: LowerOut\text_count_to_int\spaces(line indent) != 0 || LowerOut\text_word_to_int\add(line "lm_v") != 0 || LowerOut\text_number_to_int\write(line serial) != 0 || LowerOut\text_word_to_int\add(line " :@KernelLmx ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 line) != 0 || LowerOut\text_char_to_int\put(line '(') != 0
                    failed := 2
                state\callee := 0
                if: failed = 0
                    failed := Walk\state_owner_text_to_int\graph_node(state node line)
                if: failed = 0 && LowerOut\text_word_to_int\add(line ")\n") != 0
                    failed := 2
                if: failed = 0
                    failed := Walk\state_text_to_int_source\before(state line)
                cells :@@ (cast: (@@) node\storage)
                at :size_t 0U
                while: at < length(node) && failed = 0
                    line\used := 0U
                    kind :int Printer\arena_place\field(arena cells + at)
                    if: kind = Printer\field\group
                        # an inner group with a computed field: its lines would have to reach into the outer one
                        if: Walk\state_node_to_int_source\computed(state (cast: (@KernelLmx) cells[at])) != 0
                            failed := Walk\state_form_to_int\note(state "a computed field of a group inside a written group" 0)
                    if: kind = Printer\field\declaration
                        holder :@KernelLmx (cast: (@KernelLmx) cells[at])
                        type :@KernelLmx Walk\state_formal_to_ref_lmx\declared(state cells + at)
                        spelled :@KernelLmx 0
                        if: type != 0
                            spelled := Walk\state_leaving_to_ref_lmx\system_name(state type)
                        name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                        if: spelled = 0 || length(holder) != 3U
                            state\wanted := name
                            failed := Walk\state_form_to_int\note(state "a field of a written group whose TYPE is no system TYPE or a pointer to one, or with no one value" 0)
                            break
                        value :@@ (cast: (@@) holder\storage) + 2U
                        if: Walk\state_route_into_to_int\routed_into(state type value) = 0
                            state\wanted := name
                            failed := Walk\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the initial value to the declared TYPE")
                            break
                        levels :size_t Walk\state_leaving_to_size_t\levels(state type)
                        state\array_serial := state\array_serial + 1U
                        joined :@LowerText LowerOut\to_ref_text\new()
                        if: joined = 0 || LowerOut\text_word_to_int\add(joined "lm_rc_src") != 0 || LowerOut\text_number_to_int\write(joined state\array_serial) != 0
                            failed := 2
                            break
                        cell_name :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) joined\bytes) joined\used)
                        LowerOut\text_to_int\release(joined)
                        if: cell_name = 0
                            failed := 2
                            break
                        state\callee := celling
                        if: LowerOut\text_count_to_int\spaces(line indent) != 0 || LowerOut\text_lmx_to_int\add(line cell_name) != 0 || LowerOut\text_word_to_int\add(line " :@") != 0 || WalkText\arena_type_text_to_int\spelled(arena type line) != 0 || LowerOut\text_word_to_int\add(line " (cast: (@") != 0 || WalkText\arena_type_text_to_int\spelled(arena type line) != 0 || LowerOut\text_word_to_int\add(line ") ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 line) != 0 || LowerOut\text_word_to_int\add(line "(\"") != 0 || LowerOut\text_lmx_to_int\add(line spelled) != 0 || LowerOut\text_word_to_int\add(line "\" ") != 0 || LowerOut\text_number_to_int\write(line levels) != 0 || LowerOut\text_word_to_int\add(line "U))\n") != 0
                            failed := 2
                            break
                        state\callee := 0
                        if: Walk\state_indent_size_name_to_int\no_memory(state indent line 0U cell_name) != 0 || LowerOut\text_count_to_int\spaces(line indent) != 0 || LowerOut\text_lmx_to_int\add(line cell_name) != 0 || LowerOut\text_word_to_int\add(line "@ := ") != 0
                            failed := 2
                            break
                        closes :int Walk\state_into_value_text_to_int\opening(state type value line name 0)
                        if: closes < 0
                            failed := 2
                            break
                        failed := Walk\state_slot_text_to_int\node(state value line)
                        if: failed != 0
                            break
                        while: closes > 0
                            LowerOut\text_char_to_int\put(line ')')
                            closes := closes - 1
                        state\callee := placing
                        if: LowerOut\text_char_to_int\put(line '\n') != 0 || LowerOut\text_count_to_int\spaces(line indent) != 0 || Walk\state_slot_text_to_int\named_path(state 0 line) != 0 || LowerOut\text_word_to_int\add(line "(lm_v") != 0 || LowerOut\text_number_to_int\write(line serial) != 0 || LowerOut\text_word_to_int\add(line ", ") != 0 || LowerOut\text_number_to_int\write(line at) != 0 || LowerOut\text_word_to_int\add(line "U, (cast: (@) ") != 0 || LowerOut\text_lmx_to_int\add(line cell_name) != 0 || LowerOut\text_word_to_int\add(line "))\n") != 0
                            failed := 2
                        state\callee := 0
                        if: failed = 0
                            failed := Walk\state_text_to_int_source\before(state line)
                    at := at + 1U
                state\callee := kept
                LowerOut\text_to_int\release(line)
                return: failed
        ---
        state_node_to_int_source:
            state :@WalkState
            node :@KernelLmx
            return: int
            # 1 where a field of the group, or of a group in it, is computed
            computed:
                cells :@@ (cast: (@@) node\storage)
                at :size_t 0U
                while: at < length(node)
                    kind :int Printer\arena_place\field(state\arena cells + at)
                    if: kind = Printer\field\declaration || (kind = Printer\field\group && Walk\state_node_to_int_source\computed(state (cast: (@KernelLmx) cells[at])) != 0)
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_text_to_int_source:
            state :@WalkState
            line :@LowerText
            return: int
            # the lines of line among those that stand before the statement. 0, or 2 where memory is short
            before:
                if: state\literal_text = 0
                    state\literal_text := LowerOut\to_ref_text\new()
                    if: state\literal_text = 0
                        return: 2
                if: LowerOut\text_bytes_count_to_int\add(state\literal_text line\bytes line\used) != 0
                    return: 2
                return: 0
        ---
"""
ed('walk.lm2',[('''        state_slot_serial_to_int:
            state :@WalkState
''',source+'''        state_slot_serial_to_int:
            state :@WalkState
''',1),
('''                                one_of :int Walk\\state_slot_text_to_int\\node(state operands + from text)
''','''                                one_of :int Walk\\state_slot_text_to_int_source\\written(state operands + from text)
''',1),
('''                    composed_of :int Walk\\state_slot_text_to_int\\node(state source_frame text)
''','''                    composed_of :int Walk\\state_slot_text_to_int_source\\written(state source_frame text)
''',1),
('''                    if: shaping_at < length((cast: (@KernelLmx) slot@))
''','''                    if: shaping_at < length((cast: (@KernelLmx) slot@)) && Printer\\arena_place\\written_group(arena shaping + shaping_at) = 0
''',1),
('''                    if: shaped = length(node)
                        return: 0
''','''                    if: shaped = length(node) || Printer\\arena_place\\written_group(arena cells + shaped) != 0
                        return: 0
''',1)])
ed('interpreter.lm2',[('''            # merge of several sources: each computed once in their order, one result of them all; the answer is of the TYPE of the first
''','''            # one source: a group written in code is the Structure of this run, each computed field once, in the order written; any other source is computed as it stands
            source_value:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\written_group(arena slot) = 0
                    return: Interpreter\\state_slot_to_int\\computed(state slot)
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                while: length(node) = 1U && Printer\\arena_place\\field(arena (cast: (@@) node\\storage)) = Printer\\field\\group
                    node := (cast: (@KernelLmx) ((cast: (@@) node\\storage))[0])
                made :@KernelLmx Arrays\\group_source_to_ref_lmx\\fresh(node)
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node)
                    # the translator refuses it by the same words: never the cell of the declaration in the place of its value
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\group && Walk\\state_node_to_int_source\\computed(Interpreter\\state_to_ref_WalkState\\asked(state) (cast: (@KernelLmx) cells[at])) != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a computed field of a group inside a written group")
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\declaration
                        holder :@KernelLmx (cast: (@KernelLmx) cells[at])
                        called :@KernelLmx 0
                        type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @called))
                        if: type = 0 || length(holder) != 3U
                            return: Interpreter\\state_rule_to_int\\refuse(state "a field of a written group of this TYPE is not interpreted yet")
                        came :int Interpreter\\state_type_slot_to_int_placed\\computed(state type (cast: (@@) holder\\storage) + 2U)
                        if: came != Interpreter\\flows\\next
                            return: came
                        zero :ldouble 0
                        record :@byte (cast: (@byte) Records\\arena_description_source\\write(arena type (cast: (@byte) @zero)))
                        if: record = 0
                            return: Interpreter\\flows\\memory
                        put :int Interpreter\\state_record_value_to_int\\stored(state record state\\answer)
                        if: put != Interpreter\\flows\\next
                            return: put
                        Arrays\\group_at_cell_to_int\\placed(made at (cast: (@) record))
                    at := at + 1U
                answered :@StaticValue state\\answer
                Memory\\destination_value_count\\fill(answered 0 sizeof(StaticValue))
                answered\\state := Static\\states\\known
                answered\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                answered\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                return: Interpreter\\flows\\next
            # merge of several sources: each computed once in their order, one result of them all; the answer is of the TYPE of the first
''',1),
('''                        came :int Interpreter\\state_slot_to_int\\computed(state cells + over)
                        if: came != Interpreter\\flows\\next
                            Memory\\address\\free(first)
''','''                        came :int Interpreter\\state_slot_to_int\\source_value(state cells + over)
                        if: came != Interpreter\\flows\\next
                            Memory\\address\\free(first)
''',1),
('''                    emptied\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) Arrays\\empty_to_ref_lmx\\made()))
                    return: Interpreter\\flows\\next
                came :int Interpreter\\state_slot_to_int\\computed(state cells)
''','''                    emptied\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) Arrays\\empty_to_ref_lmx\\made()))
                    return: Interpreter\\flows\\next
                came :int Interpreter\\state_slot_to_int\\source_value(state cells)
''',1)])
# a branch of `c ? x : y` is a place where C decides too: an Array literal with a call in a branch not taken was computed as well, in 231 already
ed('walk.lm2',[('''                        if: Walk\\lmx_text_to_int\\among(head "&& || choose") != 0 && at != 0U
                            deeper := 1
                        if: Walk\\lmx_text_to_int\\among(head "while until") != 0 && at = 0U
''','''                        if: Walk\\lmx_text_to_int\\among(head "&& || choose ?:") != 0 && at != 0U
                            deeper := 1
                        if: Walk\\lmx_text_to_int\\among(head "while until") != 0 && at = 0U
''',1),('''            # whether target, found under root, stands where C decides whether or how often it is computed: the right of `&&` and `||`, a branch of `choose`, the test or the step of a loop;
''','''            # whether target, found under root, stands where C decides whether or how often it is computed: the right of `&&` and `||`, a branch of `choose` and of `?:`, the test or the step of a loop;
''',1)])
print('group-literal lies')
