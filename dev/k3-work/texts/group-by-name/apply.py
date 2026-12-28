# apply.py KERNELFOLDER, for 229, over ../graph-field: a step by name through a pointer of no known model goes into a group headed by a TYPE word, `d\int\b` for `int: a := 5, b := 7`. The compiled program stopped,
# «has no field of this name: b»; the interpreter finds it. `d\b` without the word stops by the words that name the right path
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('names.lm2',('''                if: structure = 0 || kept_in@ != (cast: (@) structure) || kept_at@ >= length(structure)
                    return: 0
                slot :@@ (cast: (@@) structure\\storage) + kept_at@
''','''                if: structure = 0 || kept_in@ != (cast: (@) structure)
                    return: 0
                if: kept_at@ >= length(structure)
                    # an assignment of a group, by its number from the largest one down: the value is its second cell
                    behind :size_t (cast: (size_t) -1) - kept_at@
                    if: behind >= length(structure) || kept_of@ = 0
                        return: 0
                    pair :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) structure\\storage) + behind)@)
                    if: (cast: (@) pair) != kept_of@ || length(pair) != 2U
                        return: 0
                    return: (cast: (@@) pair\\storage) + 1U
                slot :@@ (cast: (@@) structure\\storage) + kept_at@
'''),('''                slot := Names\\arena_structure_bytes_count\\step(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                kept_in@ := (cast: (@) structure)
                kept_at@ := (cast: (size_t) (slot - (cast: (@@) structure\\storage)))
                kept_of@ := slot@
                return: slot
''','''                slot := Names\\arena_structure_bytes_count\\step(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                kept_in@ := (cast: (@) structure)
                kept_at@ := Names\\structure_slot_to_size_t\\number(structure slot)
                kept_of@ := Names\\structure_slot_number_to_ref\\record(structure slot kept_at@)
                return: slot
'''),('''                slot := Names\\arena_structure_bytes_count\\held(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                number :size_t (cast: (size_t) (slot - (cast: (@@) structure\\storage)))
                # what a field that is a pointer gives is the cell of the pointer and no slot of this Structure: it is found anew each time
                if: number < length(structure)
                    kept_in@ := (cast: (@) structure)
                    kept_at@ := number
                    kept_of@ := slot@
''','''                slot := Names\\arena_structure_bytes_count\\held(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                number :size_t Names\\structure_slot_to_size_t\\number(structure slot)
                # what a field that is a pointer gives is the cell of the pointer and no slot of this Structure: it is found anew each time
                if: number != (cast: (size_t) -1) - length(structure)
                    kept_in@ := (cast: (@) structure)
                    kept_at@ := number
                    kept_of@ := Names\\structure_slot_number_to_ref\\record(structure slot number)
'''),('''                slot := Names\\arena_structure_bytes_count\\aimed(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                number :size_t (cast: (size_t) (slot - (cast: (@@) structure\\storage)))
                # what a field that is a pointer gives is the cell of the pointer and no slot of this Structure: it is found anew each time
                if: number < length(structure)
                    kept_in@ := (cast: (@) structure)
                    kept_at@ := number
                    kept_of@ := slot@
''','''                slot := Names\\arena_structure_bytes_count\\aimed(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) structure bytes count)
                number :size_t Names\\structure_slot_to_size_t\\number(structure slot)
                # what a field that is a pointer gives is the cell of the pointer and no slot of this Structure: it is found anew each time
                if: number != (cast: (size_t) -1) - length(structure)
                    kept_in@ := (cast: (@) structure)
                    kept_at@ := number
                    kept_of@ := Names\\structure_slot_number_to_ref\\record(structure slot number)
'''),('''        arena_structure_bytes_count:
            arena :@KernelArena
            structure :@KernelLmx
            bytes :@char
            count :size_t
            return: @@
''','''        structure_slot_to_size_t:
            structure :@KernelLmx
            slot :@@
            return: size_t
            # the number of the slot among the cells of the Structure. Where it is the value of an assignment of a group, `int: a := 5`: the largest number less the number of the assignment
            number:
                cells :@@ (cast: (@@) structure\\storage)
                if: (cast: (uintptr_t) slot) < (cast: (uintptr_t) cells) || (cast: (uintptr_t) slot) >= (cast: (uintptr_t) (cells + length(structure)))
                    of_group :@KernelLmx Types\\arena_to_ref_lmx\\structure(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()))
                    at :size_t 0U
                    while: at < length(structure)
                        if: cells[at] != 0 && Records\\value\\type_of((cast: (@byte) cells[at])) = of_group && (cast: (@) slot) = (cast: (@) ((cast: (@@) (cast: (@KernelLmx) cells[at])\\storage) + 1U))
                            return: (cast: (size_t) -1) - at
                        at := at + 1U
                    return: (cast: (size_t) -1) - length(structure)
                return: (cast: (size_t) (slot - cells))
        ---
        structure_slot_number_to_ref:
            structure :@KernelLmx
            slot :@@
            number :size_t
            return: @
            # the record by which a kept find is known again: what the slot holds, or the assignment of the group whose value the slot is
            record:
                behind :size_t (cast: (size_t) -1) - number
                if: number >= length(structure) && behind < length(structure)
                    return: ((cast: (@@) structure\\storage) + behind)@
                return: slot@
        ---
        arena_structure_name_to_ref_ref:
            arena :@KernelArena
            structure :@KernelLmx
            name :@KernelLmx
            return: @@
            # in a group headed by a TYPE word, `int: a := 5, b := 7`: the slot of the value that is written for the name; 0 where the Structure is no such group or gives the name no value
            grouped:
                label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) structure))
                # the system TYPEs stand in the arena above all: they are told by the bytes of the word
                if: label = 0 || Types\\arena_bytes_description\\get(arena (cast: (@char) label\\storage) length(label)) = 0
                    return: 0
                sign :@KernelLmx Names\\arena_bytes_count\\find(arena ":=" 2U)
                cells :@@ (cast: (@@) structure\\storage)
                at :size_t 0U
                while: at < length(structure)
                    if: sign != 0 && cells[at] != 0 && Names\\arena_address\\lookup(arena cells[at]) = sign
                        pair :@KernelLmx (cast: (@KernelLmx) cells[at])
                        if: length(pair) = 2U
                            sides :@@ (cast: (@@) pair\\storage)
                            if: Names\\arena_slot\\lookup(arena sides) = name
                                return: sides + 1U
                    at := at + 1U
                return: 0
        ---
        arena_structure_bytes_count:
            arena :@KernelArena
            structure :@KernelLmx
            bytes :@char
            count :size_t
            return: @@
'''),('''                    slot := Names\\arena_structure_name_index\\field(arena structure name 0U)
                if: slot = 0
''','''                    slot := Names\\arena_structure_name_index\\field(arena structure name 0U)
                    if: slot = 0
                        slot := Names\\arena_structure_name_to_ref_ref\\grouped(arena structure name)
                        if: slot != 0
                            return: slot
                        # the name stands in a group of this Structure: the path to it goes through the word of the group
                        members :@@ (cast: (@@) structure\\storage)
                        each :size_t 0U
                        while: each < length(structure)
                            if: members[each] != 0 && Records\\value\\type_of((cast: (@byte) members[each])) = Types\\arena_to_ref_lmx\\structure(arena)
                                if: Names\\arena_structure_name_to_ref_ref\\grouped(arena (cast: (@KernelLmx) members[each]) name) != 0
                                    word :@KernelLmx Names\\arena_address\\lookup(arena members[each])
                                    c.fputs("a field of a declaring group is reached through the group's TYPE word: write " c.stderr)
                                    c.fwrite((cast: (@char) word\\storage) 1U length(word) c.stderr)
                                    c.fputs("\\\\" c.stderr)
                                    c.fwrite(bytes 1U count c.stderr)
                                    Platform\\text\\abort("\\n")
                            each := each + 1U
                if: slot = 0
'''))
print('group-by-name lies')
