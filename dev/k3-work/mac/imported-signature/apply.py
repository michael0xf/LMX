# The name of a signature of an imported source is a TYPE (mac, 26 December 2026; FINDS-RULES row 18, LMX_semantics :2970 and the example :2995): the walk looked
# for `name :: ...` outward and in no `import:` of a level. The pairs (name, source) of the `::` declarations of a level's imports are gathered once a level and
# looked up there, so a level costs one mark and a short list (opus: the first form asked every source again for every word of a TYPE). apply.py KERNELFOLDER
import os, sys
def edit(rel, old, new):
    q = os.path.join(sys.argv[1], rel)
    t = open(q, encoding='utf-8', newline='').read()
    assert t.count(old) == 1, (rel, t.count(old), old[:90])
    open(q, 'w', encoding='utf-8', newline='').write(t.replace(old, new))

edit('layout.lm2', '''            colons :int
            colons_length :size_t
''', '''            colons :int
            colons_length :size_t
            # the `::` declarations of what the level imports, gathered once (Walk state_imports_to_ref_lmx): 0 not yet, 1 none, 2 gathered; the level's length
            # when they were; the names and, beside each, the source that declares it
            imports :int
            imports_length :size_t
            import_names :@@
            import_sources :@@
            import_count :size_t
''')
edit('walk.lm2', '''                row\\colons := 0
                row\\colons_length := 0U
''', '''                row\\colons := 0
                row\\colons_length := 0U
                row\\imports := 0
                row\\imports_length := 0U
                row\\import_names := 0
                row\\import_sources := 0
                row\\import_count := 0U
''')
edit('walk.lm2', '''                        Memory\\address\\free(row\\names)
''', '''                        Memory\\address\\free(row\\names)
                        Memory\\address\\free((cast: (@) row\\import_names))
                        Memory\\address\\free((cast: (@) row\\import_sources))
''')
edit('walk.lm2', '''        state_name_to_ref_lmx:
''', '''        state_imports_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            # the first source an `import:` of holder names that declares `name ::`; 0 where none does
            declaring:
                level :@PlaceList Walk\\state_places_get\\get(state holder)
                if: level = 0
                    return: 0
                if: level\\imports = 0 || level\\imports_length != length(holder)
                    arena :@KernelArena state\\arena
                    level\\imports := 1
                    level\\imports_length := length(holder)
                    Memory\\address\\free((cast: (@) level\\import_names))
                    Memory\\address\\free((cast: (@) level\\import_sources))
                    level\\import_names := 0
                    level\\import_sources := 0
                    level\\import_count := 0U
                    import_word :@KernelLmx Names\\arena_bytes_count\\intern(arena "import" 6U)
                    colons_word :@KernelLmx Names\\arena_bytes_count\\intern(arena "::" 2U)
                    cells :@@ (cast: (@@) holder\\storage)
                    count :size_t 0U
                    pass :int 0
                    while: pass < 2
                        count := 0U
                        at :size_t 0U
                        while: at < length(holder)
                            if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = import_word
                                if: state\\levels = 0
                                    state\\levels := Builder\\arena_to_ref_levels\\open(state\\arena)
                                line :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                                operands :@@ (cast: (@@) line\\storage)
                                k :size_t 0U
                                while: k < length(line)
                                    told :int 0
                                    source :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena holder operands + k state\\levels @told)
                                    k := k + 1U
                                    if: source = 0 || source = holder
                                        continue
                                    held :@@ (cast: (@@) source\\storage)
                                    j :size_t 0U
                                    while: j < length(source)
                                        if: Printer\\arena_place\\field(arena held + j) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena held + j) = colons_word
                                            pair :@KernelLmx (cast: (@KernelLmx) (held + j)@)
                                            if: length(pair) = 2U
                                                if: pass = 1
                                                    level\\import_names[count] := (cast: (@) Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage)))
                                                    level\\import_sources[count] := (cast: (@) source)
                                                count := count + 1U
                                        j := j + 1U
                            at := at + 1U
                        if: pass = 0
                            if: count = 0U
                                return: 0
                            level\\import_names := (cast: (@@) Memory\\count_size\\allocate(count sizeof(@)))
                            level\\import_sources := (cast: (@@) Memory\\count_size\\allocate(count sizeof(@)))
                            if: level\\import_names = 0 || level\\import_sources = 0
                                return: 0
                        pass := pass + 1
                    level\\import_count := count
                    level\\imports := 2
                if: level\\imports != 2
                    return: 0
                found :size_t 0U
                while: found < level\\import_count
                    if: level\\import_names[found] = (cast: (@) name)
                        return: (cast: (@KernelLmx) level\\import_sources[found])
                    found := found + 1U
                return: 0
        ---
        state_name_to_ref_lmx:
''')
# inline: the sources a level imports, before the level above
edit('walk.lm2', '''                                    state\\alias_owner := holder
                                    return: written
                        at := at + 1U
                    holder := holder\\parent
                return: 0
''', '''                                    state\\alias_owner := holder
                                    return: written
                        at := at + 1U
                    from_import :@KernelLmx Walk\\state_imports_to_ref_lmx\\declaring(state holder name)
                    if: from_import != 0
                        holder := from_import
                        continue
                    holder := holder\\parent
                return: 0
''')
# aliased: the same
edit('walk.lm2', '''                    if: registry_at = 0U && holder\\parent != 0
                        holder := holder\\parent
''', '''                    imported_of :@KernelLmx 0
                    if: registry_at = 0U
                        imported_of := Walk\\state_imports_to_ref_lmx\\declaring(state holder name)
                    if: imported_of != 0
                        holder := imported_of
                        continue
                    if: registry_at = 0U && holder\\parent != 0
                        holder := holder\\parent
''')
print('a signature name of an imported source is found')
