# apply.py KERNELFOLDER, for 231, over 230: an own name and a name of an `import:` line on one level are two bearers of it; the bare name is refused (DESIGN.md)
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8',newline='').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8',newline='').write(s)
ed('walk.lm2',
# a level that has an `import:` line is told by the index that the search of its declarations has just used
('''                    else:
                        if: Walk\\state_index_to_int\\cell(state index number) != 0
                            return: 1
                return: 0
''','''                    else:
                        if: Walk\\state_index_to_int\\cell(state index number) != 0
                            return: 1
                        importing :@KernelLmx Names\\arena_slot\\lookup(state\\arena (cast: (@@) container\\storage) + number)
                        if: importing != 0 && length(importing) = 6U && Printer\\arena_name_word\\equals(state\\arena importing "import") != 0
                            index\\import_count := index\\import_count + 1U
                return: 0
'''),
# one level asked at a time
('''                        here := state\\list
                while: here != 0 && here\\parent != 0
                    # the index of a level knows its `import` cells: no other cell of the level is read
''','''                        here := state\\list
                while: here != 0 && here\\parent != 0
                    outcome :int Walk\\state_copy_source_to_int\\imported_here(state into here)
                    if: outcome != 0
                        return: outcome
                    here := here\\parent
                return: 0
            # the same of the one level holder
            imported_here:
                arena :@KernelArena state\\arena
                numbered :int into\\asked
                here :@KernelLmx holder
                if: here != 0 && here\\parent != 0
                    # the index of a level knows its `import` cells: no other cell of the level is read
'''),
('''                    if: level = 0 || level\\import_count = 0U
                        here := here\\parent
                        continue
''','''                    if: level = 0 || level\\import_count = 0U
                        return: 0
'''),
('''                            # one look into the source's own index of the names it declares: most names are in none, and nothing more is read
                            names :@ScopeIndex Walk\\state_container_to_ref_index\\get(state source 0)
                            if: names = 0
                                continue
                            entry :size_t names\\heads[((cast: (size_t) (cast: (uintptr_t) state\\wanted)) >> 4U) & (names\\buckets - 1U)]
                            while: entry != 0U && names\\keys[entry - 1U] != (cast: (@) state\\wanted)
                                entry := names\\next[entry - 1U]
                            if: entry = 0U
                                continue
                            probe :c.NameHit sys.c\\zero(c.NameHit)
                            probe\\level := 2
                            Walk\\state_container_limit_into_to_int\\scan(state source (cast: (size_t) -1) @probe)
                            if: probe\\hits != 1 || probe\\unknown != 0 || probe\\type = 0 || probe\\owner = 0 || probe\\owner = source
                                continue
                            block_word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) probe\\owner))
                            if: block_word = 0 || Printer\\arena_name_word\\equals(arena block_word "const") = 0
                                continue
''','''                            probe :c.NameHit sys.c\\zero(c.NameHit)
                            if: Walk\\state_copy_source_to_int\\constant(state @probe source) = 0
                                continue
'''),
('''                    if: gave != 0 && numbered > 0
                        return: 2
                    if: gave != 0
                        return: gave
                    here := here\\parent
                return: 0
''','''                    if: gave != 0 && numbered > 0
                        return: 2
                    return: gave
                return: 0
            # 1 where the source holder has the name wanted as one constant under `const:`, which into then tells
            constant:
                # one look into the source's own index of the names it declares: most names are in none, and nothing more is read
                names :@ScopeIndex Walk\\state_container_to_ref_index\\get(state holder 0)
                if: names = 0
                    return: 0
                entry :size_t names\\heads[((cast: (size_t) (cast: (uintptr_t) state\\wanted)) >> 4U) & (names\\buckets - 1U)]
                while: entry != 0U && names\\keys[entry - 1U] != (cast: (@) state\\wanted)
                    entry := names\\next[entry - 1U]
                if: entry = 0U
                    return: 0
                into\\level := 2
                Walk\\state_container_limit_into_to_int\\scan(state holder (cast: (size_t) -1) into)
                if: into\\hits != 1 || into\\unknown != 0 || into\\type = 0 || into\\owner = 0 || into\\owner = holder
                    return: 0
                block_word :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) into\\owner))
                return: (cast: (int) (block_word != 0 && Printer\\arena_name_word\\equals(state\\arena block_word "const") != 0))
            # 1 where an `import:` line of the level holder gives the name wanted too, beside the declaration in into (LMX_semantics 5.4.1, 7.1: an imported name stands on a par
            # with the declarations of its level); a level without such a line is told by its index
            imported_beside:
                if: holder = 0
                    return: 0
                level :@ScopeIndex Walk\\state_container_to_ref_index\\get(state holder 0)
                if: level = 0 || level\\import_count = 0U
                    return: 0
                other :c.NameHit sys.c\\zero(c.NameHit)
                gave :int Walk\\state_copy_source_to_int\\imported_here(state @other holder)
                state\\copy_owner := 0
                state\\copy_merge := 0
                return: (cast: (int) (gave != 0 && other\\cell != into\\cell))
            # the same as imported_here, asked at every level that the climb passes: a level without an `import:` line costs one look
            imported_near:
                if: holder = 0
                    return: 0
                level :@ScopeIndex Walk\\state_container_to_ref_index\\get(state holder 0)
                if: level = 0 || level\\import_count = 0U
                    return: 0
                return: Walk\\state_copy_source_to_int\\imported_here(state into holder)
'''),
# `(i)name`: own declarations and imported ones are numbered together, in the order written
('''        state_into_to_int:
            state :@WalkState
            into :@NameHit
            return: int
''','''        state_into_first_second_limit_to_int:
            state :@WalkState
            into :@NameHit
            first :@KernelLmx
            second :@KernelLmx
            limit :size_t
            return: int
            # how many declarations of the name wanted here has before its cell stop
            counted:
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\asked := 1000000
                Walk\\state_container_limit_into_to_int\\scan(state first limit @met)
                return: met\\hits
            # ONE LEVEL, the lists first and second (the DATA of a group and the list of its method; of second the cells before limit), and an occurrence asked by its number: 1 where
            # the number is that of a name an `import:` line gives, which into then holds; 0 where it is an own declaration, whose number among the own ones into asked then is, or
            # where the level has no own one (the imports alone are asked by imported_here). An `import:` line counts at its place, its sources in the order written
            numbered:
                arena :@KernelArena state\\arena
                asked :int into\\asked
                given :int 0
                passed :int 0
                turn :int 0
                while: turn < 2
                    here :@KernelLmx first
                    stop :size_t (cast: (size_t) -1)
                    if: turn = 1
                        here := second
                        stop := limit
                    turn := turn + 1
                    if: here = 0
                        continue
                    told_level :@ScopeIndex Walk\\state_container_to_ref_index\\get(state here 0)
                    count :size_t 0U
                    if: told_level != 0 && told_level\\import_count != 0U
                        level :@ScopeIndex Walk\\state_container_to_ref_index\\get(state here 1)
                        if: level != 0
                            count := level\\import_count
                    cells :@@ (cast: (@@) here\\storage)
                    before :@KernelLmx 0
                    while: count > 0U
                        count := count - 1U
                        # asked again each time: the index of a source may have taken the slot of this level's
                        again :@ScopeIndex Walk\\state_container_to_ref_index\\get(state here 1)
                        if: again = 0 || count >= again\\import_count
                            break
                        place :size_t again\\import_cells[count]
                        if: place >= stop
                            break
                        own :int Walk\\state_into_first_second_limit_to_int\\counted(state into here 0 place)
                        operands :@KernelLmx (cast: (@KernelLmx) cells[place])
                        given_cells :@@ (cast: (@@) operands\\storage)
                        k :size_t 0U
                        while: k < length(operands)
                            if: state\\levels = 0
                                state\\levels := Builder\\arena_to_ref_levels\\open(state\\arena)
                            told :int 0
                            source :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena here given_cells + k state\\levels @told)
                            k := k + 1U
                            if: source = 0 || source = before
                                continue
                            probe :c.NameHit sys.c\\zero(c.NameHit)
                            if: Walk\\state_copy_source_to_int\\constant(state @probe source) = 0
                                continue
                            before := source
                            if: passed + own + given + 1 > asked
                                into\\asked := asked - given
                                return: 0
                            if: passed + own + given + 1 = asked
                                into\\asked := 1
                                into\\hits := 0
                                into\\unknown := 0
                                into\\level := 2
                                Walk\\state_container_limit_into_to_int\\scan(state source (cast: (size_t) -1) into)
                                state\\copy_owner := probe\\owner
                                state\\copy_merge := 0
                                return: 1
                            given := given + 1
                    passed := passed + Walk\\state_into_first_second_limit_to_int\\counted(state into here 0 stop)
                if: passed != 0
                    into\\asked := asked - given
                return: 0
        ---
        state_into_to_int:
            state :@WalkState
            into :@NameHit
            return: int
'''),
# the climb
('''                    # `(i)name` counts the occurrences in the order of their declarations: at the level of the method the values of the DATA stand first (LMX_semantics, Functions)
''','''                    if: into\\asked > 0 && merged = 0 && holds = 0
                        with_group :@KernelLmx 0
                        if: cur = state\\method
                            with_group := state\\group
                        if: Walk\\state_into_first_second_limit_to_int\\numbered(state into with_group cur limit) != 0
                            ended := 3
                            break
                    # `(i)name` counts the occurrences in the order of their declarations: at the level of the method the values of the DATA stand first (LMX_semantics, Functions)
'''),
('''                    last :int (cast: (int) (cur = state\\method || above = 0))
''','''                    # what an `import:` line of this level gives is nearer than the levels above it; the list of a method and the DATA of its group are asked together, below
                    near :int 0
                    if: into\\hits = 0 && holds = 0 && cur != state\\method
                        near := Walk\\state_copy_source_to_int\\imported_near(state into cur)
                    last :int (cast: (int) (cur = state\\method || above = 0))
'''),
('''                    if: last != 0
                        into\\level := 2
                        before := state\\scanned_cells
''','''                    if: last != 0 && near = 0
                        into\\level := 2
                        before := state\\scanned_cells
'''),
# the level of the groups above that has the name
('''                        outer :@KernelLmx 0
                        if: state\\group != 0
                            outer := state\\group\\parent
                        while: into\\hits = 0 && outer != 0''','''                        outer :@KernelLmx 0
                        outer_found := 0
                        if: into\\hits = 0 && cur = state\\method
                            near := Walk\\state_copy_source_to_int\\imported_near(state into cur)
                        if: into\\hits = 0 && near = 0
                            near := Walk\\state_copy_source_to_int\\imported_near(state into state\\group)
                        if: state\\group != 0
                            outer := state\\group\\parent
                        while: into\\hits = 0 && near = 0 && outer != 0'''),
('''                            before := state\\scanned_cells
                            Walk\\state_container_limit_into_to_int\\scan(state outer (cast: (size_t) -1) into)
''','''                            if: into\\asked > 0 && Walk\\state_into_first_second_limit_to_int\\numbered(state into outer 0 0U) != 0
                                near := 1
                                break
                            before := state\\scanned_cells
                            Walk\\state_container_limit_into_to_int\\scan(state outer (cast: (size_t) -1) into)
'''),
('''                            if: into\\hits != 0 && ended < 0
                                ended := 2
                            outer := outer\\parent
                    if: into\\hits != 0 && holds = 0
                        break
''','''                            if: into\\hits != 0 && ended < 0
                                ended := 2
                                outer_found := outer
                            if: into\\hits = 0
                                near := Walk\\state_copy_source_to_int\\imported_near(state into outer)
                            outer := outer\\parent
                    if: near > 1
                        return: 3
                    if: near = 1
                        ended := 3
                        break
                    if: into\\hits != 0 && holds = 0
                        break
'''),
('''                # where the climb found the name (the lists of the code 0,''','''                outer_found :@KernelLmx 0
                # where the climb found the name (the lists of the code 0,'''),
('''                # a declaration beside a `copy` or `merge` that gives the same name stands on one level with it (14.3.2)
''','''                if: into\\asked = 0 && ended >= 0 && ended < 3
                    shared :int 0
                    if: ended = 2
                        shared := Walk\\state_copy_source_to_int\\imported_beside(state into outer_found)
                    else:
                        shared := Walk\\state_copy_source_to_int\\imported_beside(state into cur)
                        # the method's own list and the DATA of its group are one level
                        if: shared = 0 && cur = state\\method
                            shared := Walk\\state_copy_source_to_int\\imported_beside(state into state\\group)
                    if: shared != 0
                        state\\rule := "a name declared more than once at one level is ambiguous without an occurrence (B5)"
                        return: 3
                # a declaration beside a `copy` or `merge` that gives the same name stands on one level with it (14.3.2)
'''),
# a numbered call: one count of the members and of what the imports give
('''                    total :size_t 0U
                    # the calls of a name are cells of the method too: of the method and its blocks only the imports are asked
                    if: Walk\\state_list_to_int_within\\method(state level) = 0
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
''','''                    # the list of the method and the DATA of its group are one level: the group's cells stand first
                    with_group :@KernelLmx 0
                    if: level = state\\method && state\\method\\parent = state\\group
                        with_group := state\\group
                    many :size_t 0U
                    one :@KernelLmx Walk\\state_first_second_name_number_to_ref_lmx\\counted(state with_group level name (cast: (size_t) number) owner place @many)
                    if: many != 0U
                        return: one
                    if: with_group != 0
                        level := with_group
'''),
('''        state_slot_into_to_ref_lmx_numbered:
            state :@WalkState
''','''        state_first_second_name_number_to_ref_lmx:
            state :@WalkState
            first :@KernelLmx
            second :@KernelLmx
            name :@KernelLmx
            number :size_t
            owner :@@KernelLmx
            place :@size_t
            many :@size_t
            return: @KernelLmx
            # ONE LEVEL, the lists first and second: the method that bears the name under that number, the members of the lists and what their `import:` lines give counted together in the
            # order written (LMX_semantics 5.4.1, 7.1). Of a method and its blocks only the imports are asked: a call of a name is a cell there too. many is 0 where the level has none
            counted:
                arena :@KernelArena state\\arena
                left :size_t number
                turn :int 0
                while: turn < 2
                    here :@KernelLmx first
                    if: turn = 1
                        here := second
                    turn := turn + 1
                    if: here = 0
                        continue
                    own_total :size_t 0U
                    if: Walk\\state_list_to_int_within\\method(state here) = 0
                        own_total := Walk\\state_holder_name_to_size_t\\occurrence(state here name (cast: (size_t) -1) 0 0 0 0)
                    own_at :size_t 0U
                    index :@ScopeIndex Walk\\state_container_to_ref_index\\get(state here 1)
                    lines :size_t 0U
                    if: index != 0
                        lines := index\\import_count
                    before :@KernelLmx 0
                    cells :@@ (cast: (@@) here\\storage)
                    while: own_at < own_total || lines != 0U
                        own_cell :size_t (cast: (size_t) -1)
                        if: own_at < own_total && lines = 0U
                            own_cell := 0U
                        if: own_at < own_total && lines != 0U
                            stands :@KernelLmx 0
                            at :size_t 0U
                            Walk\\state_holder_name_to_size_t\\occurrence(state here name own_at 0 0 @stands @at)
                            own_cell := at
                            # a member under a modifier stands where the modifier does
                            while: stands != 0 && stands != here && stands\\parent != 0
                                own_cell := Records\\arena_list_child_to_size_t\\position(arena stands\\parent stands)
                                stands := stands\\parent
                        import_cell :size_t (cast: (size_t) -1)
                        if: lines != 0U
                            # asked again each time: the index of a source may have taken the slot of this level's
                            index := Walk\\state_container_to_ref_index\\get(state here 1)
                            if: index = 0 || lines > index\\import_count
                                return: 0
                            import_cell := index\\import_cells[lines - 1U]
                        if: own_cell < import_cell
                            many[0] := many@ + 1U
                            if: left = 0U
                                return: Walk\\state_slot_into_to_ref_lmx_numbered_picked\\picked(state here name own_at owner place)
                            left := left - 1U
                            own_at := own_at + 1U
                            continue
                        lines := lines - 1U
                        operands :@KernelLmx (cast: (@KernelLmx) cells[import_cell])
                        given :@@ (cast: (@@) operands\\storage)
                        k :size_t 0U
                        while: k < length(operands)
                            if: state\\levels = 0
                                state\\levels := Builder\\arena_to_ref_levels\\open(state\\arena)
                            told :int 0
                            source :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena here given + k state\\levels @told)
                            k := k + 1U
                            if: source = 0 || source = before
                                continue
                            before := source
                            holds :size_t Walk\\state_holder_name_to_size_t\\occurrence(state source name (cast: (size_t) -1) 0 0 0 0)
                            many[0] := many@ + holds
                            if: left < holds
                                return: Walk\\state_slot_into_to_ref_lmx_numbered_picked\\picked(state source name left owner place)
                            left := left - holds
                return: 0
        ---
        state_slot_into_to_ref_lmx_numbered:
            state :@WalkState
'''),
# two bearers of a called name are told by the words of the repeated name
('''                        return: Walk\\state_form_to_int\\note(state "call_method" "A call of a method reached through a path is not written yet.")
                if: through = 0 && chosen = 0''','''                        if: state\\named > 1 && chosen = 0
                            return: Walk\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                        return: Walk\\state_form_to_int\\note(state "call_method" "A call of a method reached through a path is not written yet.")
                if: through = 0 && chosen = 0'''),
# a Structure and what the imports of its level expose: asked where a name is looked up from within, never of a step of a path
('''        state_holder_name_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
''','''        state_holder_name_own_to_int:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            own :@KernelLmx
            return: int
            # 1 where an `import:` line of the level holder gives another Structure of the name than own, which the level holds itself: a name looked up from within the level has two bearers
            # (LMX_semantics 5.4.1, 7.1). A step of a path is no such look: it reads what is written in the Structure (17.3.11)
            doubled:
                if: holder = 0 || holder\\parent = 0 || own = 0
                    return: 0
                index :@ScopeIndex Walk\\state_container_to_ref_index\\get(state holder 1)
                if: index = 0 || index\\import_count = 0U
                    return: 0
                kept_named :int state\\named
                given :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\exposed(state holder name)
                other :int (cast: (int) (state\\named > 1 || (state\\named = 1 && (cast: (@byte) given) != (cast: (@byte) own))))
                state\\named := kept_named
                return: other
            # the same of a Structure found by the climb: the level that holds it, under a modifier or not, and, where that is the group of the method, the method's own list too
            doubled_found:
                level :@KernelLmx own\\parent
                while: level != 0 && level\\parent != 0 && Modifiers\\arena_name_to_int\\modifier(state\\arena Names\\arena_address\\lookup(state\\arena (cast: (@) level))) != 0
                    level := level\\parent
                if: Walk\\state_holder_name_own_to_int\\doubled(state level name own) != 0
                    return: 1
                if: state\\origin = 0 && state\\method != 0 && level = state\\group && state\\method\\parent = level
                    return: Walk\\state_holder_name_own_to_int\\doubled(state state\\method name own)
                return: 0
        ---
        state_holder_name_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
'''),
('''                    if: told = 1 && declared != 0
                        state\\named := 1
                        return: declared
''','''                    if: told = 1 && declared != 0
                        state\\named := 1
                        if: Walk\\state_holder_name_own_to_int\\doubled_found(state holder name declared) != 0
                            state\\named := 2
                            state\\rule := "a name that two Structures of one level hold is ambiguous without an occurrence (B5)"
                            return: 0
                        return: declared
'''),
('''                        state\\named := 2
                    if: state\\named = 1
                        return: found
''','''                        state\\named := 2
                    if: state\\named = 1 && found != 0 && Walk\\state_holder_name_own_to_int\\doubled(state holder name found) != 0
                        state\\named := 2
                    if: state\\named = 1
                        return: found
'''),
# a call by the bare name is told from the same method as a step of a path: only the bare name is looked up among the imports
('''                state\\pathtype := 0
                outcome :int Walk\\state_step_out_to_int\\advance(state slot out)
                if: outcome = 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := state\\pathtype
                    # `sys.toLmx(@S)`''','''                state\\pathtype := 0
                state\\called_from_within := 1
                outcome :int Walk\\state_step_out_to_int\\advance(state slot out)
                if: outcome = 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := state\\pathtype
                    # `sys.toLmx(@S)`'''),
('''            advance:
                arena :@KernelArena state\\arena
                state\\stepped := 0
''','''            advance:
                arena :@KernelArena state\\arena
                from_within :int state\\called_from_within
                state\\called_from_within := 0
                state\\stepped := 0
'''),
('''                    if: group = state\\group && state\\method != 0 && state\\method\\parent = group
                        around :@KernelLmx state\\method
''','''                    if: from_within != 0 && group = state\\group && state\\method != 0 && state\\method\\parent = group
                        around :@KernelLmx state\\method
'''),
# a call: the imports of the method's own list and its group are one level
('''                            if: around = state\\method
                                break
                            around := around\\parent
''','''                            if: around = state\\method
                                if: state\\named = 1
                                    of_import :@KernelLmx callee
                                    of_group :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state group name)
                                    if: state\\named = 0 || (state\\named = 1 && (cast: (@byte) of_group) = (cast: (@byte) of_import))
                                        state\\named := 1
                                        callee := of_import
                                    else:
                                        state\\named := 2
                                break
                            around := around\\parent
'''),
('''                    if: state\\named = 0
                        callee := Walk\\state_holder_name_to_ref_lmx\\level(state group name)
                else:
''','''                    if: state\\named = 0
                        callee := Walk\\state_holder_name_to_ref_lmx\\level(state group name)
                        if: state\\named = 1 && from_within != 0 && group = state\\group && Walk\\state_holder_name_own_to_int\\doubled(state group name callee) != 0
                            state\\named := 2
                else:
'''))
# THE INTERPRETER asks the walk of the translator what a name means, and only where an `import:` line stands near
ed('layout.lm2',
('''            called_bare :int
''','''            called_bare :int
            # 1 for the step that a call by the bare name makes: its name is looked up from within, not written as a step of a path
            called_from_within :int
'''),
('''            running_block :@KernelLmx
''','''            running_block :@KernelLmx
            # the block (or the method) of which it was last asked whether an `import:` line stands in it or in a level above it, and the answer
            import_block :@KernelLmx
            import_told :int
'''),
('''            # how many runs of the interpreter stand in this arena: their places are records of it that no root holds
''','''            # 1 from the moment a text gives the word `import`: without it no name of a level comes from another source
            import_met :int
            # how many runs of the interpreter stand in this arena: their places are records of it that no root holds
'''),
)
ed('names.lm2',
('''                # the word of the system TYPE `decimal`, met: the roots remember it (layout.lm2, decimal_written)
''','''                # the word `import`, met (layout.lm2, import_met)
                if: count = 6U && bytes[0] = 'i' && bytes[1] = 'm' && bytes[2] = 'p' && bytes[3] = 'o' && bytes[4] = 'r' && bytes[5] = 't'
                    arena\\import_met := 1
                # the word of the system TYPE `decimal`, met: the roots remember it (layout.lm2, decimal_written)
'''),
)
ed('interpreter.lm2',
('''                callee :@KernelLmx 0
                # `(cast: (T) x)` and `sizeof(T)` are no calls
''','''                callee :@KernelLmx 0
                first_doubled :int 0
                # `(cast: (T) x)` and `sizeof(T)` are no calls
'''),
('''                if: callee = 0 || callee\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals labels)
''','''                if: (callee = 0 || callee\\parent = 0) && first_doubled != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                if: callee = 0 || callee\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals labels)
'''),
('''                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\begun(state start)
                    i :size_t 1U
''','''                    if: state\\names != 0
                        state\\names\\named := 0
                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\begun(state start)
                    # two bearers of the first name: only the words of a refusal; the call may still be found another way below (a post to a copy of the graph)
                    first_doubled := (cast: (int) (base = 0 && state\\names != 0 && state\\names\\named > 1))
                    i :size_t 1U
'''),
('''        # `(i)name` of an activation: the i-th place of the name, counted from 0 in the order of declaration, among those of the innermost level that has the name (the
''','''        # what a name of the running block means where `import:` lines stand near it: they give names on a par with the declarations of their level (LMX_semantics 5.4.1, 7.1)
        state_name_asked_met_to_int:
            state :@InterpreterState
            name :@KernelLmx
            asked :int
            met :@NameHit
            return: int
            # whether an `import:` line stands in the running block or in a level above it; the root of all is not read. Told once a block
            near:
                arena :@KernelArena state\\arena
                if: arena\\import_met = 0 || state\\frame = 0 || state\\running_method = 0
                    return: 0
                from :@KernelLmx state\\running_block
                if: from = 0
                    from := state\\running_method
                if: from = state\\import_block
                    return: state\\import_told
                told :int 0
                up :@KernelLmx from
                while: up != 0 && up\\parent != 0 && told = 0
                    cells :@@ (cast: (@@) up\\storage)
                    at :size_t 0U
                    while: at < length(up)
                        word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: word != 0 && length(word) = 6U && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "import") != 0
                            told := 1
                            break
                        at := at + 1U
                    up := up\\parent
                state\\import_block := from
                state\\import_told := told
                return: told
            # asked 0 the bare name, else its number from 1: 0 nothing is told (no line is near, or no level has the name); 1 the name is a constant that a line gives, its cell in met;
            # 2 an own declaration, its number among the own ones in met asked; 3 the level has more bearers than one, or has not that number
            joined:
                if: name = 0 || Interpreter\\state_name_asked_met_to_int\\near(state name asked met) = 0
                    return: 0
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 0
                @KernelLmx: kept_wanted := walking\\wanted, kept_group := walking\\group, kept_method := walking\\method, kept_list := walking\\list, kept_found := walking\\found
                kept_index :size_t walking\\index
                kept_rule :@char walking\\rule
                walking\\wanted := name
                walking\\group := state\\frame\\group
                walking\\method := state\\running_method
                walking\\list := state\\running_block
                if: walking\\list = 0
                    walking\\list := state\\running_method
                walking\\index := (cast: (size_t) -1)
                # the rule is about what an `import:` line gives: a name that none gives is left to the search of before, whatever stands near (a handler of a post declares
                # its names in blocks of its own)
                line_met :c.NameHit sys.c\\zero(c.NameHit)
                said :int 0
                if: Walk\\state_copy_source_to_int\\imported(walking @line_met) != 0
                    walking\\copy_owner := 0
                    walking\\copy_merge := 0
                    walking\\found := 0
                    met\\asked := asked
                    said := Walk\\state_into_to_int\\find(walking met)
                given_by :@KernelLmx walking\\copy_owner
                walking\\copy_owner := 0
                walking\\copy_merge := 0
                walking\\wanted := kept_wanted
                walking\\group := kept_group
                walking\\method := kept_method
                walking\\list := kept_list
                walking\\found := kept_found
                walking\\index := kept_index
                walking\\rule := kept_rule
                if: said = 3
                    return: 3
                if: said = 0
                    return: 0
                if: given_by != 0 && given_by = met\\owner && met\\cell != 0
                    word_of :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) given_by))
                    if: word_of != 0 && Printer\\arena_name_word\\equals(state\\arena word_of "const") != 0
                        return: 1
                return: 2
        ---
        # `(i)name` of an activation: the i-th place of the name, counted from 0 in the order of declaration, among those of the innermost level that has the name (the
'''),
('''            return: int
            selected:
                at :@InterpreterFrame state\\frame
''','''            return: int
            selected:
                joined_met :c.NameHit sys.c\\zero(c.NameHit)
                if: Interpreter\\state_name_asked_met_to_int\\joined(state name 0 @joined_met) = 3 && Interpreter\\state_name_to_ref_ref\\visible(state name) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                at :@InterpreterFrame state\\frame
'''),
('''            # a constant that an `import:` of the running method, of its group or of a group above exposes: its cell in the source. It is read only: an assignment does not ask here
''','''            # the place that a read of the bare name takes: a constant that an `import:` line nearer than any own declaration gives, else the place of an open frame
            read:
                joined_met :c.NameHit sys.c\\zero(c.NameHit)
                if: Interpreter\\state_name_asked_met_to_int\\joined(state name 0 @joined_met) = 1
                    return: joined_met\\cell
                return: Interpreter\\state_name_to_ref_ref\\visible(state name)
            # a constant that an `import:` of the running method, of its group or of a group above exposes: its cell in the source. It is read only: an assignment does not ask here
'''),
('''                    found := Interpreter\\state_name_to_ref_ref\\visible(state named)
                    # a declaration of a level above, no frame of which is open here (a method run in a copy): its record stands in the graph
''','''                    found := Interpreter\\state_name_to_ref_ref\\read(state named)
                    # a declaration of a level above, no frame of which is open here (a method run in a copy): its record stands in the graph
'''),
('''                        found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                        if: found = 0
                            found := Interpreter\\state_name_to_ref_ref\\declared_in_graph(state named)
                        if: found = 0 && Printer\\arena_name_word\\equals(arena named "c.lmx_thread_current") != 0
''','''                        found :@@ Interpreter\\state_name_to_ref_ref\\read(state named)
                        if: found = 0
                            found := Interpreter\\state_name_to_ref_ref\\declared_in_graph(state named)
                        if: found = 0 && Printer\\arena_name_word\\equals(arena named "c.lmx_thread_current") != 0
'''),
('''                found :@@ Interpreter\\state_name_index_to_ref_ref\\occurrence(state named (cast: (size_t) answer\\magnitude))
                if: found = 0 && Interpreter''','''                # own declarations and what the `import:` lines give are numbered together
                number :size_t (cast: (size_t) answer\\magnitude)
                joined_met :c.NameHit sys.c\\zero(c.NameHit)
                joined :int 0
                if: answer\\magnitude < 1000ULL
                    joined := Interpreter\\state_name_asked_met_to_int\\joined(state named (cast: (int) number) + 1 @joined_met)
                if: joined = 2 && joined_met\\asked > 0
                    number := (cast: (size_t) (joined_met\\asked - 1))
                found :@@ 0
                if: joined = 1
                    found := joined_met\\cell
                else:
                    found := Interpreter\\state_name_index_to_ref_ref\\occurrence(state named number)
                if: found = 0 && Interpreter'''),
('''                if: name = 0 || state\\frame = 0
                    return: Interpreter\\flows\\next
                level :@KernelLmx state\\frame\\group
                while: level != 0
                    if: Interpreter\\structure_name_to_size_t\\times(arena level name) != 0U
''','''                if: name = 0 || state\\frame = 0
                    return: Interpreter\\flows\\next
                level :@KernelLmx state\\frame\\group
                # what the `import:` lines of a level give stands on a par with its own (LMX_semantics 5.4.1, 7.1); the list of the method and its group are one level
                joined_met :c.NameHit sys.c\\zero(c.NameHit)
                if: Interpreter\\state_name_asked_met_to_int\\near(state name 0 @joined_met) != 0 && state\\running_method\\parent = level
                    walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: walking = 0
                        return: Interpreter\\flows\\memory
                    around :@KernelLmx state\\import_block
                    while: around != 0
                        given :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\exposed(walking around name)
                        bearers :int walking\\named
                        # only a level where a line gives the name is asked here
                        if: bearers != 0 && around = state\\running_method
                            of_group :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(walking level name)
                            if: walking\\named = 1 && Walk\\state_holder_name_own_to_int\\doubled(walking level name of_group) != 0
                                walking\\named := 2
                            if: walking\\named != 0 && (walking\\named > 1 || of_group != given)
                                bearers := bearers + walking\\named
                        if: bearers > 1
                            return: Interpreter\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                        if: bearers = 1
                            return: Interpreter\\flows\\next
                        if: around = state\\running_method
                            break
                        around := around\\parent
                while: level != 0
                    if: Interpreter\\structure_name_to_size_t\\times(arena level name) != 0U
'''),
)
# the index knows where the `import:` lines stood; what a cell holds now may be another thing, stored through a pointer (row import_slot_replaced)
ed('walk.lm2',
('''                        operands :@KernelLmx (cast: (@KernelLmx) cells[level\\import_cells[which]])
''','''                        # the cell may hold another thing now: a store through a pointer replaced it
                        if: Printer\\arena_place\\field(arena cells + level\\import_cells[which]) != Printer\\field\\frame
                            continue
                        operands :@KernelLmx (cast: (@KernelLmx) cells[level\\import_cells[which]])
'''),
('''                        place :size_t again\\import_cells[count]
                        if: place >= stop
                            break
''','''                        place :size_t again\\import_cells[count]
                        if: place >= stop
                            break
                        if: Printer\\arena_place\\field(arena cells + place) != Printer\\field\\frame
                            continue
'''),
)
print('same-name lies')
