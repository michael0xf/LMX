# apply.py KERNELFOLDER, for 230: `import:` that stands in a method (LMX_semantics.en.md:377, 15.3.2): it calls nothing, the names it exposes are found from the method as those of an `import:` of its group are
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                    return: Walk\\state_slot_indent_text_to_int_faults\\listing(state slot indent text)
''','''                    return: Walk\\state_slot_indent_text_to_int_faults\\listing(state slot indent text)
                # an `import:` among the lines of the method exposes names (the search of a level reads it) and runs nothing. In a block inside the method it is not written yet
                if: Walk\\lmx_text_to_int\\among(word "import") != 0 && state\\method != 0 && state\\list = state\\method
                    return: 0
'''),('''                arena :@KernelArena state\\arena
                here :@KernelLmx state\\group
                while: here != 0 && here\\parent != 0
                    # the index of a level knows its `import` cells: no other cell of the level is read
''','''                arena :@KernelArena state\\arena
                here :@KernelLmx state\\group
                if: state\\method != 0 && state\\method\\parent = state\\group
                    here := state\\method
                while: here != 0 && here\\parent != 0
                    # the index of a level knows its `import` cells: no other cell of the level is read
'''),('''                callee :@KernelLmx chosen
                if: chosen = 0
                    callee := Walk\\state_holder_name_to_ref_lmx\\level(state group name)
                else:
                    state\\named := 1
''','''                callee :@KernelLmx chosen
                if: chosen = 0
                    # what an `import:` of the method itself exposes is nearer than what its group holds
                    state\\named := 0
                    if: group = state\\group && state\\method != 0 && state\\method\\parent = group
                        callee := Walk\\state_holder_name_to_ref_lmx\\exposed(state state\\method name)
                    if: state\\named = 0
                        callee := Walk\\state_holder_name_to_ref_lmx\\level(state group name)
                else:
                    state\\named := 1
'''),('''            # the Structures named name that one level holds: the cells of holder that are a Frame of that name, and the ones that an `import` among its cells exposes; how many in state name''','''            # what the `import:` lines of holder expose of that name, and nothing of its own cells: a call of the name is a cell of its method too. How many different ones in state named
            exposed:
                state\\named := 0
                first :@KernelLmx 0
                index :@ScopeIndex Walk\\state_container_to_ref_index\\get(state holder 1)
                left :size_t 0U
                if: index != 0
                    left := index\\import_count
                while: left != 0U
                    left := left - 1U
                    # asked again each time: the index of a source may have taken the slot of this level's
                    index := Walk\\state_container_to_ref_index\\get(state holder 1)
                    if: index = 0 || left >= index\\import_count
                        break
                    before :int state\\named
                    other :@KernelLmx Walk\\state_holder_at_to_int\\import_cell(state holder name index\\import_cells[left])
                    if: other = 0
                        continue
                    if: first = 0
                        first := other
                    else:
                        if: (cast: (@byte) other) = (cast: (@byte) first)
                            state\\named := before
                return: first
            # the Structures named name that one level holds: the cells of holder that are a Frame of that name, and the ones that an `import` among its cells exposes; how many in state name'''))
ed('interpreter.lm2',('''                # a place of the root whose value was finished when the graph was built stands there already, as a field of the root
                if: state\\frame != 0 && state\\frame\\rooted != 0 && Printer''','''                # an `import:` exposes names, which the search of a name reads where it stands; it runs nothing
                if: state\\frame != 0 && word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "import") != 0
                    return: Interpreter\\flows\\next
                # a place of the root whose value was finished when the graph was built stands there already, as a field of the root
                if: state\\frame != 0 && state\\frame\\rooted != 0 && Printer'''),('''                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0 || name = 0
                    return: 0
                found :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(walking name)
''','''                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0 || name = 0
                    return: 0
                # what an `import:` of the running method exposes is nearer than what its group holds
                if: state\\running_method != 0 && state\\frame != 0 && state\\running_method\\parent = state\\frame\\group
                    nearest :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\exposed(walking state\\running_method name)
                    if: walking\\named = 1
                        return: nearest
                found :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(walking name)
'''),('''                    if: found = 0
                        found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
                if: found = 0 && more = 0U
''','''                    if: found = 0
                        found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
                    if: found = 0
                        found := Interpreter\\state_name_to_ref_ref\\imported(state named)
                if: found = 0 && more = 0U
'''),('''                        if: found = 0
                            found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
                        # a name of C read as a value''','''                        if: found = 0
                            found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
                        if: found = 0
                            found := Interpreter\\state_name_to_ref_ref\\imported(state named)
                        # a name of C read as a value'''),('''            # where no frame holds the name, the declared source in the graph: a record of that name in the group of the activation or in an owner of it
            member_above:
''','''            # a constant that an `import:` of the running method, of its group or of a group above exposes: its cell in the source. It is read only: an assignment does not ask here
            imported:
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0 || name = 0 || state\\frame = 0
                    return: 0
                @KernelLmx: kept_wanted := walking\\wanted, kept_group := walking\\group, kept_method := walking\\method
                walking\\wanted := name
                walking\\group := state\\frame\\group
                walking\\method := state\\running_method
                met :c.NameHit sys.c\\zero(c.NameHit)
                gave :int Walk\\state_copy_source_to_int\\imported(walking @met)
                walking\\wanted := kept_wanted
                walking\\group := kept_group
                walking\\method := kept_method
                if: gave != 1
                    return: 0
                return: met\\cell
            # where no frame holds the name, the declared source in the graph: a record of that name in the group of the activation or in an owner of it
            member_above:
'''))
print('import-code lies')
