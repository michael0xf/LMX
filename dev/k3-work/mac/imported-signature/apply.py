# The name of a signature of an imported source is a TYPE (mac, 26 December 2026; FINDS-RULES row 18, LMX_semantics :2970 and the example :2995): the walk looks
# for `name :: ...` outward and in no `import:` of a level; it now asks the sources a level imports before it climbs. apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'walk.lm2')
s = open(p, encoding='utf-8', newline='').read()
def edit(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
edit('''        state_name_to_ref_lmx:
''', '''        state_imports_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            # the first source an `import:` of holder names that declares `name ::`; 0 where none does
            declaring:
                arena :@KernelArena state\\arena
                if: state\\levels = 0
                    state\\levels := Builder\\arena_to_ref_levels\\open(state\\arena)
                import_word :@KernelLmx Names\\arena_bytes_count\\intern(arena "import" 6U)
                colons_word :@KernelLmx Names\\arena_bytes_count\\intern(arena "::" 2U)
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = import_word
                        line :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        operands :@@ (cast: (@@) line\\storage)
                        k :size_t 0U
                        while: k < length(line)
                            told :int 0
                            source :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena holder operands + k state\\levels @told)
                            if: source != 0 && source != holder
                                held :@@ (cast: (@@) source\\storage)
                                j :size_t 0U
                                while: j < length(source)
                                    if: Printer\\arena_place\\field(arena held + j) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena held + j) = colons_word
                                        pair :@KernelLmx (cast: (@KernelLmx) (held + j)@)
                                        if: length(pair) = 2U && Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage)) = name
                                            return: source
                                    j := j + 1U
                            k := k + 1U
                    at := at + 1U
                return: 0
        ---
        state_name_to_ref_lmx:
''')
# inline: the sources a level imports, before the level above
edit('''                                    state\\alias_owner := holder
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
edit('''                    if: registry_at = 0U && holder\\parent != 0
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
open(p, 'w', encoding='utf-8', newline='').write(s)
print('a signature name of an imported source is found')
