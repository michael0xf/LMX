# apply_nested.py TREE (over refs/opus/232s): a step into a NESTED Structure through a reference loads from the cell just loaded, not from the Model's own address in the graph
# (opus, 29 December: `p :@Model @Other`, `p\detail\n` read Model). Cause: the scan of a member by name lists records and declarations, not a Structure written as a block
# (`detail:`), so the path behind a pointer was not recognised and fell to the static address of the graph. A type group (`int:`, `declaring`) is no such member: the scan lists its members.
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "walk.lm2")
s = io.open(path, "r", encoding="utf-8", newline="").read()
assert "\r" not in s


def swap(old, new, where):
    global s
    assert s.count(old) == 1, (where, s.count(old))
    s = s.replace(old, new)


# 1. the member that is a block, and the Model of a reference that begins a path
swap(r'''        ---
        state_model_path_to_ref_lmx:
''', r'''        ---
        state_nested_to_ref_lmx:
            state :@WalkState
            container :@KernelLmx
            name :@KernelLmx
            return: @@
            # the cell of the member `name` that is a Structure written as a block (`detail:`), which the scan of a member by name does not list (it lists records and declarations); 0 where there is
            # none, or more than one
            block:
                arena :@KernelArena state\arena
                if: container = 0 || name = 0
                    return: 0
                cells :@@ (cast: (@@) container\storage)
                found :@@ 0
                at :size_t 0U
                while: at < length(container)
                    if: Names\arena_slot\lookup(arena cells + at) = name && Printer\arena_place\field(arena cells + at) = Printer\field\frame && (cells + at)@ != 0 && Records\value\type_of((cast: (@byte) (cells + at)@)) = Types\arena_to_ref_lmx\structure(arena) && Walk\state_slot_kind_to_int\declaring(state cells + at) = 0
                        if: found != 0
                            return: 0
                        found := cells + at
                    at := at + 1U
                return: found
        ---
        state_reference_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            # the Model of the reference that the first operand of a path holds: a variable, an input, an element or an expression whose TYPE names a Structure; 0 where the path begins at a named
            # Structure of the program (its cells have their addresses in the graph) or at what is no reference
            model:
                arena :@KernelArena state\arena
                operands :@@ (cast: (@@) holder\storage)
                if: Printer\arena_place\field(arena operands) = Printer\field\atom
                    name :@KernelLmx Names\arena_slot\lookup(arena operands)
                    if: name = 0 || Walk\state_name_to_ref_lmx\structure(state name) != 0
                        return: 0
                    # the name of a Structure that holds the method is no variable: `Program\plain\fa` inside Program
                    above :@KernelLmx state\group
                    while: above != 0
                        if: Names\arena_address\lookup(arena (cast: (@) above)) = name
                            return: 0
                        above := above\parent
                    kept_wanted :@KernelLmx state\wanted
                    kept_found :@KernelLmx state\found
                    state\wanted := name
                    state\found := 0
                    named :@KernelLmx 0
                    if: Walk\state_to_int\find(state) = 1 && state\found != 0 && Walk\arena_type_to_int\pointer(arena state\found) != 0
                        named := Walk\state_model_to_ref_lmx\of_type(state state\found 0)
                    state\wanted := kept_wanted
                    state\found := kept_found
                    return: named
                # `@X\…` begins at the address of a place of the graph, not at a place that holds a reference
                if: Printer\arena_place\field(arena operands) = Printer\field\frame
                    head :@KernelLmx Names\arena_slot\lookup(arena operands)
                    if: head != 0 && Printer\arena_name_word\equals(arena head "@") != 0
                        return: 0
                cell :@WalkType Walk\state_to_ref_type\cell(state)
                if: cell = 0
                    return: 0
                kept_structures :int state\structures
                state\structures := Walk\state_slot_to_int\base(state operands)
                outcome :int Walk\state_slot_out_to_int\type(state operands cell)
                state\structures := kept_structures
                type :@KernelLmx cell\type
                state\top := state\top - 1U
                if: outcome != 0 || type = 0 || Walk\arena_type_to_int\pointer(arena type) = 0
                    return: 0
                return: Walk\state_model_to_ref_lmx\of_type(state type 0)
        ---
        state_model_path_to_ref_lmx:
''', "new groups")

# 2. the blocks of a path behind a pointer
swap(r'''                    Walk\state_container_limit_into_to_int\scan(state reached (cast: (size_t) -1) @met)
                    reached := 0
                    if: met\hits = 1 && met\unknown = 0 && met\cell != 0 && Printer\arena_place\field(arena met\cell) = Printer\field\frame && (met\cell)@ != 0 && Records\value\type_of((cast: (@byte) (met\cell)@)) = Types\arena_to_ref_lmx\structure(arena)
                        reached := (cast: (@KernelLmx) (met\cell)@)
                    step := step + 1U
''', r'''                    Walk\state_container_limit_into_to_int\scan(state reached (cast: (size_t) -1) @met)
                    inside :@KernelLmx reached
                    reached := 0
                    if: met\hits = 1 && met\unknown = 0 && met\cell != 0 && Printer\arena_place\field(arena met\cell) = Printer\field\frame && (met\cell)@ != 0 && Records\value\type_of((cast: (@byte) (met\cell)@)) = Types\arena_to_ref_lmx\structure(arena)
                        reached := (cast: (@KernelLmx) (met\cell)@)
                    if: met\hits = 0
                        nested :@@ Walk\state_nested_to_ref_lmx\block(state inside state\wanted)
                        if: nested != 0
                            reached := (cast: (@KernelLmx) nested@)
                    step := step + 1U
''', "blocks")

# 3. a block step of a path written by loads: after a pointer field, and as the last step
swap(r'''                # the last field of the path and the Model it stands in
                last_model :@KernelLmx 0
                last_cell :@@ 0
                while: step <= at
''', r'''                # the last field of the path and the Model it stands in
                last_model :@KernelLmx 0
                last_cell :@@ 0
                # the last step is a block: its value is the Structure the slot holds, and nothing is loaded behind it
                last_block :int 0
                while: step <= at
''', "last_block")
swap(r'''                            model := Walk\state_model_to_ref_lmx\of_type(state behind_field 0)
                            step := step + 1U
                            continue
                    if: met\hits = 1 && met\unknown = 0 && Printer\arena_place\field(arena met\cell) = Printer\field\declaration
''', r'''                            model := Walk\state_model_to_ref_lmx\of_type(state behind_field 0)
                            last_block := 0
                            step := step + 1U
                            continue
                    if: met\hits = 0
                        nested_cell :@@ Walk\state_nested_to_ref_lmx\block(state model state\wanted)
                        if: nested_cell != 0
                            last_model := model
                            last_cell := nested_cell
                            last_block := 1
                            model := (cast: (@KernelLmx) nested_cell@)
                            step := step + 1U
                            continue
                    if: met\hits = 1 && met\unknown = 0 && Printer\arena_place\field(arena met\cell) = Printer\field\declaration
''', "block step")
swap(r'''                    last_cell := met\cell
                    found_type := met\type
                    model := 0
''', r'''                    last_cell := met\cell
                    last_block := 0
                    found_type := met\type
                    model := 0
''', "plain step")
swap(r'''                if: last_cell = 0 || LowerOut\text_word_to_int\add(text "((cast: (@") != 0
                    return: 2
                if: Walk\state_model_text_to_int\spelled(state found_type text) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                opened_so :int Walk\state_model_cell_text_to_int\before_pointer(state last_model last_cell text)
''', r'''                if: last_cell = 0
                    return: 2
                if: last_block != 0
                    if: LowerOut\text_word_to_int\add(text "((cast: (@KernelLmx) ") != 0
                        return: 2
                    opened_block :int Walk\state_model_cell_text_to_int\before_pointer(state last_model last_cell text)
                    if: opened_block != 0
                        return: opened_block
                    before_block :int Walk\state_through_fields_text_to_int\written(state holder at - 1U from pointed owner cell cell_type text)
                    if: before_block != 0
                        return: before_block
                    closed_block :int Walk\state_model_cell_text_to_int\after_pointer(state last_model last_cell text)
                    if: closed_block != 0
                        return: closed_block
                    if: LowerOut\text_word_to_int\add(text "))") != 0
                        return: 2
                    return: 0
                if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0
                    return: 2
                if: Walk\state_model_text_to_int\spelled(state found_type text) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                opened_so :int Walk\state_model_cell_text_to_int\before_pointer(state last_model last_cell text)
''', "last block text")

# 4. an address of the graph is never taken for a path that begins at a reference
swap(r'''                    if: graph_outcome = 0 && graph_cell\path_cell != 0
''', r'''                    if: graph_outcome = 0 && graph_cell\path_cell != 0
                        # an address of the graph is for a path that begins at a named Structure: from a place that holds a reference every step loads from the cell loaded before it
                        referred :@KernelLmx Walk\state_reference_to_ref_lmx\model(state holder)
                        if: referred != 0
                            far :int Walk\state_through_fields_text_to_int\written(state holder length(holder) - 1U 0U referred 0 0 Types\arena_to_ref_lmx\pointer(arena) text)
                            if: far != -1
                                return: far
                            return: Walk\state_form_to_int\note(state "a step through a reference that no load writes yet" 0)
''', "graph guard")
# 5. an element of a written list goes through the admission of a Model place too: a step through an element reads by the Model's positions (examples and haiku, 29 December)
swap(r'''                        element_outcome :int 0
                        if: element_model != 0
''', r'''                        # a step through an element reads by the positions of the Model that the element TYPE names: a target of another layout is refused, as at a place (admits)
                        required_model :@KernelLmx 0
                        if: Walk\arena_type_to_int\pointer(arena element) != 0
                            required_model := Walk\state_model_to_ref_lmx\of_type(state element 0)
                        if: required_model != 0 && Walk\state_admission_to_int\admits(state required_model (cast: (@@) element_cells[stored])) = 0
                            LowerOut\text_to_int\release(element_text)
                            Memory\address\free(element_cells)
                            # what was noted on the way here (the square, as an expression) is not the reason
                            state\form := 0
                            state\form_sentence := 0
                            state\wanted := name
                            return: Walk\state_form_to_int\note(state "an element of an Array takes a target of its Model's own layout: this one is not told to be one" 0)
                        element_outcome :int 0
                        if: element_model != 0
''', "element admission")

# 6. a local declared with a Structure of another layout is read by that Structure's positions: nothing else is written into it
swap(r'''                        if: target_model != 0 && Walk\state_admission_to_int\admits(state target_model inner + 1U) = 0
''', r'''                        if: target_model != 0 && state\views_seen != 0
                            seen_as :c.NameHit sys.c\zero(c.NameHit)
                            seen_as\level := 2
                            state\wanted := target_name
                            state\found := 0
                            if: Walk\state_into_to_int\find(state @seen_as) = 1 && seen_as\cell != 0 && Walk\state_candidate_to_ref_lmx\typed(state seen_as\cell) != 0
                                state\wanted := target_name
                                return: Walk\state_form_to_int\note(state "a pointer declared with a Structure of another layout is read by it: a new target is not written yet" 0)
                        if: target_model != 0 && Walk\state_admission_to_int\admits(state target_model inner + 1U) = 0
''', "view kept")
# 7. only a place that holds a reference takes the road behind a pointer: a path that begins at a name of the program keeps its addresses in the graph
swap(r'''                        block_model :@KernelLmx Walk\state_model_to_ref_lmx\of_type(state state\found 0)
                        if: block_model != 0 && Walk\state_model_path_to_ref_lmx\blocks(state block_model holder) != 0
''', r'''                        block_model :@KernelLmx Walk\state_model_to_ref_lmx\of_type(state state\found 0)
                        if: block_model != 0 && Walk\state_reference_to_ref_lmx\model(state holder) != 0 && Walk\state_model_path_to_ref_lmx\blocks(state block_model holder) != 0
''', "reference only")
io.open(path, "w", encoding="utf-8", newline="").write(s)
print("ok a step through a reference loads")
