# apply.py KERNELFOLDER, for 230, over import-code: `(1)read()`, a call of the occurrence i of a bare name (LMX_semantics.en.md:377, :1184): among the members of the nearest level that
# has the name, or among what the `import:` lines of that level expose, in the order written. The translator writes it as the path `Owner\(i)read()`, the interpreter calls the method found
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c,n in prs:
        assert s.count(a)==n,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''        state_holder_to_ref_lmx_call:
''','''        state_slot_into_to_ref_lmx_numbered:
            state :@WalkState
            slot :@@
            owner :@@KernelLmx
            place :@size_t
            return: @KernelLmx
            # the called Frame of the word `(i)name(...)` in the cell at slot, 0 where the cell holds no such word
            framed:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\composite
                    return: 0
                composite :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: composite = 0 || length(composite) != 2U
                    return: 0
                parts :@@ (cast: (@@) composite\\storage)
                name :@KernelLmx Names\\arena_slot\\lookup(arena parts + 1U)
                if: Printer\\arena_place\\field(arena parts + 1U) != Printer\\field\\frame || name = 0 || Printer\\arena_name\\composite(arena name) != 0
                    return: 0
                return: (cast: (@KernelLmx) parts[1])
            # the method that the word calls, the Structure that holds it into owner and its number there into place; 0 where there is none
            method:
                arena :@KernelArena state\\arena
                called :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\framed(state slot owner place)
                owner[0] := 0
                if: called = 0
                    return: 0
                name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) called))
                number :int Walk\\state_step_out_to_int\\counted_number(state slot 0)
                if: number < 0 || name = 0
                    return: 0
                level :@KernelLmx state\\group
                if: state\\method != 0 && state\\method\\parent = state\\group
                    level := state\\method
                while: level != 0
                    total :size_t 0U
                    # the calls of a name are cells of the method too: of the method only the imports are asked
                    if: level != state\\method
                        total := Walk\\state_holder_name_to_size_t\\occurrence(state level name (cast: (size_t) -1) 0 0 0 0)
                    if: total != 0U
                        if: (cast: (size_t) number) >= total
                            return: 0
                        return: Walk\\state_slot_into_to_ref_lmx_numbered_picked\\picked(state level name (cast: (size_t) number) owner place)
                    seen :size_t 0U
                    index :@ScopeIndex Walk\\state_container_to_ref_index\\get(state level 1)
                    left :size_t 0U
                    if: index != 0
                        left := index\\import_count
                    before :@KernelLmx 0
                    while: left != 0U
                        left := left - 1U
                        # asked again each time: the index of a source may have taken the slot of this level's
                        index := Walk\\state_container_to_ref_index\\get(state level 1)
                        if: index = 0 || left >= index\\import_count
                            break
                        cells :@@ (cast: (@@) level\\storage)
                        operands :@KernelLmx (cast: (@KernelLmx) cells[index\\import_cells[left]])
                        given :@@ (cast: (@@) operands\\storage)
                        k :size_t 0U
                        while: k < length(operands)
                            if: state\\levels = 0
                                state\\levels := Builder\\arena_to_ref_levels\\open(state\\arena)
                            told :int 0
                            source :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena level given + k state\\levels @told)
                            k := k + 1U
                            if: source = 0 || source = before
                                continue
                            before := source
                            holds :size_t Walk\\state_holder_name_to_size_t\\occurrence(state source name (cast: (size_t) -1) 0 0 0 0)
                            if: (cast: (size_t) number) < seen + holds
                                return: Walk\\state_slot_into_to_ref_lmx_numbered_picked\\picked(state source name (cast: (size_t) number) - seen owner place)
                            seen := seen + holds
                    if: seen != 0U
                        return: 0
                    cut_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) level))
                    if: cut_name != 0 && Printer\\arena_name_word\\equals(arena cut_name "independent") != 0
                        return: 0
                    level := level\\parent
                return: 0
            # the word as the path to the method from the first group of its owner, with the Frame of the call as it was written; 0 where it has none
            unfolded:
                arena :@KernelArena state\\arena
                called :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\framed(state slot owner place)
                if: called = 0
                    return: 0
                holds :@KernelLmx 0
                number :size_t 0U
                if: Walk\\state_slot_into_to_ref_lmx_numbered\\method(state slot @holds @number) = 0 || holds = 0 || holds\\parent = 0
                    return: 0
                top :@KernelLmx holds
                depth :size_t 1U
                while: top\\parent != 0 && top\\parent\\parent != 0
                    top := top\\parent
                    depth := depth + 1U
                # the first name of the path has to mean that group where the call stands
                named :int state\\named
                first :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_address\\lookup(arena (cast: (@) top)))
                state\\named := named
                if: first != top
                    return: 0
                text :@LowerText LowerOut\\to_ref_text\\new()
                if: text = 0
                    return: 0
                while: depth != 0U
                    depth := depth - 1U
                    step :@KernelLmx holds
                    up :size_t depth
                    while: up != 0U
                        step := step\\parent
                        up := up - 1U
                    step_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) step))
                    if: step_name = 0
                        return: 0
                    # a modifier's block is no step of a path
                    if: Modifiers\\arena_name_to_int\\modifier(arena step_name) != 0
                        continue
                    if: LowerOut\\text_name_to_int\\add(text step_name) != 0 || LowerOut\\text_char_to_int\\put(text '\\\\') != 0
                        return: 0
                if: LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_number_to_int\\write(text number) != 0 || LowerOut\\text_char_to_int\\put(text ')') != 0
                    return: 0
                if: LowerOut\\text_name_to_int\\add(text Names\\arena_address\\lookup(arena (cast: (@) called))) != 0 || LowerOut\\text_word_to_int\\add(text "()\\n") != 0
                    return: 0
                root :@KernelLmx 0
                document :@P0Document Reader\\arena_source_count\\read(arena (cast: (@char) text\\bytes) text\\used)
                if: document != 0
                    if: document\\code = 0
                        root := document\\root
                    Document\\document\\close(document)
                LowerOut\\text_to_int\\release(text)
                if: root = 0 || Builder\\arena_root\\graph(arena root) != 0 || length(root) != 1U
                    return: 0
                path :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) root\\storage))[0])
                if: Printer\\arena_place\\field(arena (cast: (@@) root\\storage)) != Printer\\field\\frame || length(path) < 2U
                    return: 0
                last :@@ (cast: (@@) path\\storage) + (length(path) - 1U)
                if: Walk\\state_slot_into_to_ref_lmx_numbered\\framed(state last owner place) = 0
                    return: 0
                last_parts :@@ (cast: (@@) (Names\\arena_slot\\lookup(arena last))\\storage)
                last_parts[1] := (cast: (@) called)
                root\\parent := called
                return: root
        ---
        state_slot_into_to_ref_lmx_numbered_picked:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            number :size_t
            owner :@@KernelLmx
            place :@size_t
            return: @KernelLmx
            # the member number of holder that bears the name, where it is a method
            picked:
                stands :@KernelLmx 0
                at :size_t 0U
                Walk\\state_holder_name_to_size_t\\occurrence(state holder name number 0 0 @stands @at)
                if: stands = 0
                    return: 0
                cell :@@ (cast: (@@) stands\\storage) + at
                if: Printer\\arena_place\\field(state\\arena cell) != Printer\\field\\frame || Walk\\state_slot_to_int\\callable(state cell) = 0
                    return: 0
                owner[0] := holder
                place[0] := number
                return: (cast: (@KernelLmx) cell@)
        ---
        state_holder_to_ref_lmx_call:
''',1),('''            chosen_occurrence:
                met :c.NameHit sys.c\\zero(c.NameHit)
                asked :int Walk\\state_slot_into_to_int\\occurrence(state slot @met)
                if: asked = 0
                    return: Walk\\state_form_to_int\\note(state "operand_field" "A field named as an operand is not written yet in this position.")
                if: asked = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                if: asked != 1 && asked != 4 && asked != 5
                    return: Walk\\state_form_to_int\\note(state "occurrence_place" "An occurrence `(i)name` of a name that no local declares is not written yet in a method.")
                out\\type''','''            chosen_occurrence:
                numbered_call :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\framed(state slot 0 0)
                if: numbered_call != 0
                    numbered_path :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\unfolded(state slot 0 0)
                    if: numbered_path = 0
                        state\\wanted := Names\\arena_address\\lookup(state\\arena (cast: (@) numbered_call))
                        return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no method of that name")
                    return: Walk\\state_slot_out_to_int\\type(state (cast: (@@) numbered_path\\storage) out)
                met :c.NameHit sys.c\\zero(c.NameHit)
                asked :int Walk\\state_slot_into_to_int\\occurrence(state slot @met)
                if: asked = 0
                    return: Walk\\state_form_to_int\\note(state "operand_field" "A field named as an operand is not written yet in this position.")
                if: asked = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                if: asked != 1 && asked != 4 && asked != 5
                    return: Walk\\state_form_to_int\\note(state "occurrence_place" "An occurrence `(i)name` of a name that no local declares is not written yet in a method.")
                out\\type''',1),('''            chosen_occurrence:
                met :c.NameHit sys.c\\zero(c.NameHit)
                asked :int Walk\\state_slot_into_to_int\\occurrence(state slot @met)
                if: asked = 0
                    return: Walk\\state_form_to_int\\note(state "operand_field" "A field named as an operand is not written yet in this position.")
                if: asked = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                if: asked != 1 && asked != 4 && asked != 5
                    return: Walk\\state_form_to_int\\note(state "occurrence_place" "An occurrence `(i)name` of a name that no local declares is not written yet in a method.")
                if: asked = 5
''','''            chosen_occurrence:
                numbered_call :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\framed(state slot 0 0)
                if: numbered_call != 0
                    numbered_path :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\unfolded(state slot 0 0)
                    if: numbered_path = 0
                        state\\wanted := Names\\arena_address\\lookup(state\\arena (cast: (@) numbered_call))
                        return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no method of that name")
                    if: state\\fault_value = slot
                        state\\fault_value := (cast: (@@) numbered_path\\storage)
                    return: node(state (cast: (@@) numbered_path\\storage) text)
                met :c.NameHit sys.c\\zero(c.NameHit)
                asked :int Walk\\state_slot_into_to_int\\occurrence(state slot @met)
                if: asked = 0
                    return: Walk\\state_form_to_int\\note(state "operand_field" "A field named as an operand is not written yet in this position.")
                if: asked = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                if: asked != 1 && asked != 4 && asked != 5
                    return: Walk\\state_form_to_int\\note(state "occurrence_place" "An occurrence `(i)name` of a name that no local declares is not written yet in a method.")
                if: asked = 5
''',1))
ed('interpreter.lm2',('''                if: composed() != 0
                    met :int occurred()
                    if: met != Interpreter\\flows\\next
                        return: met
                    return: Interpreter\\state_record_value_to_int\\loaded(state state\\target state\\answer)
                what :int''','''                if: composed() != 0
                    met :int occurred()
                    if: met != Interpreter\\flows\\next
                        return: met
                    return: Interpreter\\state_record_value_to_int\\loaded(state state\\target state\\answer)
                # `(i)name(...)`: the method is found by the rule of the translator
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\composite && state\\frame != 0
                    numbering :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: numbering = 0
                        return: Interpreter\\flows\\memory
                    numbered_call :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\framed(numbering slot 0 0)
                    if: numbered_call != 0
                        @KernelLmx: numbering_group := numbering\\group, numbering_method := numbering\\method, numbered_owner := 0
                        numbered_place :size_t 0U
                        numbering\\group := state\\frame\\group
                        numbering\\method := state\\running_method
                        numbered_method :@KernelLmx Walk\\state_slot_into_to_ref_lmx_numbered\\method(numbering slot @numbered_owner @numbered_place)
                        numbering\\group := numbering_group
                        numbering\\method := numbering_method
                        if: numbered_method = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "the occurrence selects no method of that name")
                        numbered_flow :int Interpreter\\state_callee_actuals_labels_to_int\\handed(state numbered_method numbered_call 0)
                        if: numbered_flow = Interpreter\\flows\\next && state\\answer\\state = Static\\states\\none
                            return: Interpreter\\state_rule_to_int\\refuse(state "a call that gives no value is used as a value")
                        return: numbered_flow
                what :int''',1))
print('numbered-call lies')
