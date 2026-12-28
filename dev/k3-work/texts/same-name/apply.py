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
# Structures of one level: its own cells and what its imports expose
('''                if: first = 0 && imports != 0
                    import_left := index\\import_count
''','''                # whether the level's index holds a second entry of the name: asked of the chain just walked, so that the count over the cells is made only then
                if: first != 0
                    rest :size_t entry
                    while: rest != 0U && state\\twice = 0
                        if: index\\keys[rest - 1U] = (cast: (@) name)
                            state\\twice := 1
                        rest := index\\next[rest - 1U]
                # what the imports expose stands on a par with the level's own (LMX_semantics 5.4.1, 7.1)
                if: index\\import_count != 0U && (first != 0 || imports != 0)
                    import_left := index\\import_count
'''),
('''                            if: (cast: (@byte) other) = (cast: (@byte) first)
                                state\\named := exposing
                # whether the level's index holds a second entry of the name: asked of the chain just walked, so that the count over the cells is made only then
                if: first != 0
                    rest :size_t entry
                    while: rest != 0U && state\\twice = 0
                        if: index\\keys[rest - 1U] = (cast: (@) name)
                            state\\twice := 1
                        rest := index\\next[rest - 1U]
''','''                            if: (cast: (@byte) other) = (cast: (@byte) first)
                                state\\named := exposing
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
'''))
print('same-name lies')
