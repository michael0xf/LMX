# apply.py KERNELFOLDER, for 230: `merge` keeps the original of a branch qualified both `independent` and `immutable` (LMX_semantics.en.md:2606). Such a branch is one constructed value that nothing changes: the copy
# refers to it where it stands. Before that it is asked whether what it refers to is immutable too (9.3.2): «a failed qualification is rejected, not hidden by copying»
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''            error :@int, external :@int, materialize :@int
''','''            error :@int, external :@int, materialize :@int
            # 1 in a merge: a branch under both `independent` and `immutable` stays where it is (kernel/graph_transfer.lm2 arena_node_to_int_retained)
            keeps :@int
'''))
q=sys.argv[1]+'/graph_transfer.lm2'; s=open(q,encoding='utf-8').read()
i=s.index('        # 1 where a Structure the map has copied (not one mapped for its references alone) stands under both'); j=s.index('        # THE NAMES THE METHODS OF A COPIED STRUCTURE READ FROM ABOVE IT')
s=s[:i]+'''        arena_node_to_int_retained:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            # 1 where the Structure stands under both `independent` and `immutable`: each is a Structure above it, or an empty one beside it or beside a Structure above it
            qualified:
                above :@KernelLmx node
                has_independent :int 0
                has_immutable :int 0
                while: above != 0
                    label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) above))
                    if: label != 0 && Printer\\arena_name_word\\equals(arena label "independent") != 0
                        has_independent := 1
                    if: label != 0 && Printer\\arena_name_word\\equals(arena label "immutable") != 0
                        has_immutable := 1
                    holder :@KernelLmx above\\parent
                    if: holder != 0
                        cells :@@ (cast: (@@) holder\\storage)
                        at :size_t 0U
                        while: at < length(holder) && (has_independent = 0 || has_immutable = 0)
                            beside :@KernelLmx (cast: (@KernelLmx) cells[at])
                            if: beside != 0 && beside != above
                                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) beside))
                                if: word != 0 && Printer\\arena_name_word\\equals(arena word "independent") != 0 && length(beside) = 0U
                                    has_independent := 1
                                if: word != 0 && Printer\\arena_name_word\\equals(arena word "immutable") != 0 && length(beside) = 0U
                                    has_immutable := 1
                            at := at + 1U
                    if: has_independent != 0 && has_immutable != 0
                        return: 1
                    above := holder
                return: 0
        ---
        arena_node_branch_to_int_retained:
            arena :@KernelArena
            node :@KernelLmx
            branch :@KernelLmx
            return: int
            # THE PREFLIGHT of a branch that stays (LMX_semantics 9.3.2): 1 where every reference stored in the tree of node leads into the branch, to what is immutable already or to a method. The CODE of
            # a method is a leaf of the tree. A reference to a primitive is let through: its record names no Structure
            sound:
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node)
                    slot :@@ cells + at
                    cell :@byte (cast: (@byte) cells[at])
                    at := at + 1U
                    if: cell = 0
                        continue
                    type :@KernelLmx Records\\value\\type_of(cell)
                    aim :@KernelLmx 0
                    if: Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
                        # a declaration whose value is not made yet: what `@Name` or `@(A\\B)` in it means from here
                        declared :@KernelLmx (cast: (@KernelLmx) cell)
                        if: type = Types\\arena_to_ref_lmx\\structure(arena) && length(declared) >= 3U
                            aim := GraphTransfer\\arena_level_slot_to_ref_lmx\\aimed(arena node (cast: (@@) declared\\storage) + 2U)
                    else:
                        if: type = Types\\arena_to_ref_lmx\\structure(arena)
                            child :@KernelLmx (cast: (@KernelLmx) cell)
                            if: child\\parent = node
                                if: UnitDeclarations\\arena_slot_to_int\\is_method(arena slot) = 0 || Builder\\arena_level_to_int\\holds_method(arena child) != 0
                                    if: GraphTransfer\\arena_node_branch_to_int_retained\\sound(arena child branch) = 0
                                        return: 0
                            else:
                                aim := child
                        else:
                            if: type != 0 && Types\\item\\bytes(type) != 0U && (cast: (@KernelTypeFields) type\\storage)\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                                target :@byte (cast: (@byte) (cast: (@@) cell)@)
                                if: target != 0 && Arena\\arena_address\\held_value(arena target) != 0 && Records\\value\\type_of(target) = Types\\arena_to_ref_lmx\\structure(arena)
                                    aim := (cast: (@KernelLmx) target)
                    if: aim != 0 && Modifiers\\arena_node_to_int\\frozen(arena aim) = 0
                        within :@KernelLmx aim
                        while: within != 0 && within != branch
                            within := within\\parent
                        if: within = 0 && (UnitDeclarations\\arena_slot_to_int\\is_method(arena (cast: (@@) @aim)) = 0 || Builder\\arena_level_to_int\\holds_method(arena aim) != 0)
                            return: 0
                return: 1
        ---
        arena_level_name_to_ref_lmx_above:
            arena :@KernelArena
            level :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            # the Structure of that name at the nearest level that has the name, the levels above an `independent` among them: the name is written there, whether it may be read or not. 0 where the nearest
            # is a place of a value
            named:
                here :@KernelLmx level
                while: here != 0
                    cells :@@ (cast: (@@) here\\storage)
                    at :size_t 0U
                    while: at < length(here)
                        if: Names\\arena_slot\\lookup(arena cells + at) = name && cells[at] != 0
                            if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                                return: (cast: (@KernelLmx) cells[at])
                            return: 0
                        at := at + 1U
                    # a block of a modifier holds declarations of the level it stands in
                    at := 0U
                    while: at < length(here)
                        block :@KernelLmx 0
                        if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Modifiers\\arena_name_to_int\\modifier(arena Names\\arena_slot\\lookup(arena cells + at)) != 0
                            block := (cast: (@KernelLmx) cells[at])
                        if: block != 0
                            within :@KernelLmx GraphTransfer\\arena_level_name_to_ref_lmx_above\\blocked(arena block name)
                            if: within != 0
                                return: within
                        at := at + 1U
                    here := here\\parent
                return: 0
            # the same in one block of a modifier and in those inside it
            blocked:
                cells :@@ (cast: (@@) level\\storage)
                at :size_t 0U
                while: at < length(level)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        if: label = name
                            return: (cast: (@KernelLmx) cells[at])
                        if: Modifiers\\arena_name_to_int\\modifier(arena label) != 0
                            within :@KernelLmx blocked(arena (cast: (@KernelLmx) cells[at]) name)
                            if: within != 0
                                return: within
                    at := at + 1U
                return: 0
        ---
        arena_level_slot_to_ref_lmx:
            arena :@KernelArena
            level :@KernelLmx
            slot :@@
            return: @KernelLmx
            # the Structure that `@Name` or `@(A\\B)` in the cell at slot names from level; 0 for another form
            aimed:
                sign :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || sign = 0 || Printer\\arena_name_word\\equals(arena sign "@") = 0 || length((cast: (@KernelLmx) slot@)) != 1U
                    return: 0
                word :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                while: Printer\\arena_place\\field(arena word) = Printer\\field\\group && length((cast: (@KernelLmx) word@)) = 1U
                    word := (cast: (@@) ((cast: (@KernelLmx) word@))\\storage)
                name :@KernelLmx Names\\arena_slot\\lookup(arena word)
                if: name = 0
                    return: 0
                if: Printer\\arena_place\\field(arena word) = Printer\\field\\atom
                    return: GraphTransfer\\arena_level_name_to_ref_lmx_above\\named(arena level name)
                if: Printer\\arena_place\\field(arena word) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena name "\\\\") = 0
                    return: 0
                steps :@KernelLmx (cast: (@KernelLmx) word@)
                cells :@@ (cast: (@@) steps\\storage)
                last :@KernelLmx 0
                at :size_t 0U
                while: at < length(steps)
                    step :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: step = 0 || Printer\\arena_place\\field(arena cells + at) != Printer\\field\\atom
                        return: 0
                    if: at = 0U
                        last := GraphTransfer\\arena_level_name_to_ref_lmx_above\\named(arena level step)
                    else:
                        last := Interpreter\\structure_name_to_ref_lmx\\field(arena last step)
                    if: last = 0
                        return: 0
                    at := at + 1U
                return: last
        ---
'''+s[j:]
def r(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,c)
r('''                fields\\materialize := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
''','''                fields\\materialize := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
                fields\\keeps := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
''')
r('''                # a value that is itself a description made outside the prepared set (a `:T` cell of the graph) is found or made in the destination, never copied byte for byte
''','''                # a merge leaves a branch under both `independent` and `immutable` where it stands (LMX_semantics :2606)
                if: (fields\\keeps)@ != 0 && description = Types\\arena_to_ref_lmx\\structure(source_arena) && GraphTransfer\\arena_node_to_int_retained\\qualified(source_arena (cast: (@KernelLmx) source)) != 0
                    branch :@KernelLmx (cast: (@KernelLmx) source)
                    while: branch\\parent != 0 && GraphTransfer\\arena_node_to_int_retained\\qualified(source_arena branch\\parent) != 0
                        branch := branch\\parent
                    if: GraphTransfer\\arena_node_branch_to_int_retained\\sound(source_arena branch branch) = 0
                        (fields\\error)@ := 5
                        return: 0
                    if: context_source_value_description_bytes\\append(session source source description sizeof(KernelLmx)) != 0
                        (fields\\error)@ := 1
                        return: 0
                    return: source
                # a value that is itself a description made outside the prepared set (a `:T` cell of the graph) is found or made in the destination, never copied byte for byte
''')
r('''                    result := GraphTransfer\\context_merge\\merged(context sources why)
''','''                    held_fields :@TransferFields (cast: (@TransferFields) context\\storage)
                    (held_fields\\keeps)@ := 1
                    result := GraphTransfer\\context_merge\\merged(context sources why)
''')
r('''                    if: result != 0 && GraphTransfer\\context_retained\\copied(context) != 0
                        why@ := 5
                        result := 0
                    ---
''','''                    if: (held_fields\\error)@ = 5
                        why@ := 5
                        result := 0
                    ---
''')
open(q,'w',encoding='utf-8').write(s)
ed('arrays.lm2',('was to be copied: retaining it is not written yet','refers to what is not immutable (LMX_semantics 9.3.2)'))
ed('interpreter.lm2',('''                    if: why = 4
                        return: Interpreter\\state_rule_to_int\\refuse(state "a merge of a name''','''                    if: why = 5
                        return: Interpreter\\state_rule_to_int\\refuse(state "merge: a branch qualified `independent` and `immutable` refers to what is not immutable (LMX_semantics 9.3.2)")
                    if: why = 4
                        return: Interpreter\\state_rule_to_int\\refuse(state "a merge of a name'''))
print('merge-held lies')
