# apply.py KERNELFOLDER, for 229: a field `part :@ ( fields )` of a Structure holds the address of the written unnamed Structure (LMX_semantics.en.md:1998). The Builder puts a pointer record in place of the
# declaration, as it does for `f :@ @X`. See DESIGN.md
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('builder.lm2',('''                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)
                    return: 0
                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
''','''                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)
                    return: 0
                if: bare != 0 && Printer\\arena_place\\field(arena cells + 2U) = Printer\\field\\group
                    return: Builder\\arena_structure_group_slot_declared_to_int\\unnamed(arena structure (cast: (@KernelLmx) cells[2]) slot declared)
                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
'''),('''        arena_address_record_to_int:
            arena :@KernelArena
            record :@byte
            return: int
''','''        arena_structure_group_slot_declared_to_int:
            arena :@KernelArena
            structure :@KernelLmx
            group :@KernelLmx
            slot :@@
            declared :@KernelLmx
            return: int
            # A FIELD WITH AN UNNAMED STRUCTURE, `part :@ ( fields )`, in a Structure that is DATA: the record of its address takes the place of the declaration in slot. The Structure lies in no cell: its
            # parent is the one the field stands in, its lexical scope, and it is reached by the address alone, so a copy of the field shares it. A group of values, `(1 2)`, stays as it is written.
            # 0, or 1 where memory is short
            unnamed:
                # what stands at the root is a statement of the root, and what stands in a method is its own local
                if: group = 0 || structure\\parent = 0
                    return: 0
                level :@KernelLmx structure
                while: level != 0 && level\\parent != 0
                    held_level :@ (cast: (@) level)
                    if: UnitDeclarations\\arena_slot_to_int\\is_method(arena @held_level) != 0 && Builder\\arena_level_to_int\\holds_method(arena level) = 0
                        return: 0
                    level := level\\parent
                members :@@ (cast: (@@) group\\storage)
                fields :int (cast: (int) (length(group) = 0U))
                each :size_t 0U
                while: each < length(group) && fields = 0
                    kind :int Printer\\arena_place\\field(arena members + each)
                    if: kind = Printer\\field\\declaration || kind = Printer\\field\\record
                        fields := 1
                    each := each + 1U
                if: fields = 0
                    return: 0
                address :@KernelLmx group
                record :@byte Records\\arena_description_source\\write(arena Types\\arena_to_ref_lmx\\pointer(arena) (cast: (@) @address))
                computed :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 3U * sizeof(@) sys.alignof(@)))
                if: record = 0 || computed = 0
                    return: 1
                group\\parent := structure
                slot@ := (cast: (@) record)
                computed[0] := (cast: (@) record)
                computed[1] := arena\\aimed_addresses
                computed[2] := (cast: (@) (cast: (uintptr_t) 1U))
                arena\\aimed_addresses := (cast: (@) computed)
                return: Names\\arena_slot_record\\rename(arena slot declared)
        ---
        arena_address_record_to_int:
            arena :@KernelArena
            record :@byte
            return: int
'''))
# sys.toLmx: such a Structure has no path, it is written where the field stands, `part :@ (` its cells `)`
ed('writer.lm2',('''                    if: step = GraphWalk\\step\\begin
                        Writer\\state\\begin(state)
                    else:
''','''                    if: step = GraphWalk\\step\\leaf && Writer\\state_to_int_unnamed\\entered(state) != 0
                        continue
                    if: step = GraphWalk\\step\\begin
                        Writer\\state\\begin(state)
                    else:
'''),('''            # the walk leaves the Structure of a depth modifier and goes into its operation, which begins with the depth
''','''            # the walk goes from the record of a pointer into the unnamed Structure it holds: the name and the TYPE stand before the brackets of the group
            unnamed:
                arena :@KernelArena state\\page\\arena
                walk :@GraphWalkState state\\walk
                entry :@@ walk\\slot
                Writer\\state\\before(state)
                if: state\\page\\failed != 0
                    return
                outer :@WriterForm state\\forms + (state\\count - 1U)
                outer\\written := outer\\written + 1U
                Writer\\state_name\\spelled(state Names\\arena_slot\\lookup(arena entry))
                Printer\\state_word\\write(state\\page " :@ ")
                holder :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)
                if: holder = 0
                    state\\page\\failed := Writer\\failure\\memory
                    return
                cells :@@ (cast: (@@) holder\\storage)
                cells[0] := (cast: (@@) entry@)@
                inner :@KernelLmx (cast: (@KernelLmx) cells[0])
                walk\\slot := cells
                walk\\place := inner
                walk\\name := 0
                walk\\kind := Printer\\field\\group
                walk\\value := (cast: (@byte) inner)
                walk\\type := Records\\value\\type_of(walk\\value)
                if: GraphWalk\\walk_count_structure\\push(walk 16U inner) = 0
                    state\\page\\failed := Writer\\failure\\memory
                    return
                Writer\\state_form\\push(state)
            # the walk leaves the Structure of a depth modifier and goes into its operation, which begins with the depth
'''),('''        state_slot:
            state :@WriterState
            slot :@@
            # `.(\u2026)`''','''        state_to_int_unnamed:
            state :@WriterState
            return: int
            # 1 where the cell of this step is a record of a bare pointer to a Structure that has no name and lies in no cell of its parent, as `part :@ ( fields )` gives; the walk is in it then
            entered:
                arena :@KernelArena state\\page\\arena
                slot :@@ state\\walk\\slot
                if: slot = 0 || slot@ = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\record || Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\pointer(arena)
                    return: 0
                target :@ (cast: (@@) slot@)@
                if: target = 0 || Arena\\arena_address\\held_record(arena target) = 0 || Records\\value\\type_of((cast: (@byte) target)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                aim :@KernelLmx (cast: (@KernelLmx) target)
                if: aim\\parent = 0 || Names\\arena_address\\lookup(arena target) != 0
                    return: 0
                beside :@@ (cast: (@@) aim\\parent\\storage)
                at :size_t 0U
                while: at < length(aim\\parent)
                    if: beside[at] = target
                        return: 0
                    at := at + 1U
                # a pointer from inside to the Structure being written has no writing
                on :size_t 0U
                while: on < state\\walk\\count
                    if: state\\walk\\open[on] = target
                        return: 0
                    on := on + 1U
                Writer\\state\\unnamed(state)
                return: 1
        ---
        state_slot:
            state :@WriterState
            slot :@@
            # `.(\u2026)`'''))
print('unnamed-field lies')
