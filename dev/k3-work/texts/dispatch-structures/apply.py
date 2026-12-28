# apply.py KERNELFOLDER, for 230, after dispatch: an element of `args` that is the address of a Structure, `p :@S @S`, fits an input `p :@Model` where S has the fields of Model by their names and TYPEs
# (`satisfies` for Structures: LMX_semantics :2321 with :2286, WALK-NOTES section 80)
import sys
q=sys.argv[1]+'/modifiers.lm2'; s=open(q,encoding='utf-8').read()
for a,c in (('''                    if: type = 0 || Types\\item_to_ref_lmx\\numeric(type) = 0
                        return: 2
                    fits :int 0
''','''                    if: type = 0
                        return: 2
                    # the Structure that an address among the material aims at, told by its TYPE; an address of nothing told, an Array and a text have no comparison written
                    shape :@KernelLmx Modifiers\\arena_type_to_ref_lmx_pointed\\structure(arena type)
                    if: shape = 0 && Types\\item_to_ref_lmx\\numeric(type) = 0
                        return: 2
                    fits :int 0
'''),('''                                if: wanted = 0 || Admission\\arena_left_right_to_int\\same(arena wanted type) = 0
                                    return: 0
''','''                                if: wanted = 0
                                    return: 0
                                if: shape != 0
                                    model :@KernelLmx Modifiers\\arena_type_to_ref_lmx_pointed\\structure(arena wanted)
                                    if: model = 0
                                        return: 0
                                    if: model != shape
                                        covered :int Modifiers\\arena_model_candidate_to_int\\covered(arena model shape)
                                        if: covered != 1
                                            return: covered
                                if: shape = 0 && Admission\\arena_left_right_to_int\\same(arena wanted type) = 0
                                    return: 0
'''),('''        arena_branch_material_to_int:
''','''        arena_type_to_ref_lmx_pointed:
            arena :@KernelArena
            type :@KernelLmx
            return: @KernelLmx
            # the Structure S of a TYPE `@S`, 0 for any other
            structure:
                if: type = 0 || Walk\\arena_type_to_int\\pointer(arena type) = 0
                    return: 0
                # a bare `@` names nothing
                aimed :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                if: aimed\\target = 0
                    return: 0
                described :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena type)
                if: described = 0 || Walk\\arena_type_to_int\\structure(arena described) = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) described\\storage)
                return: (cast: (@KernelLmx) (fields\\target)@)
        ---
        arena_model_candidate_to_int:
            arena :@KernelArena
            @KernelLmx: model candidate
            return: int
            # what `satisfies(@candidate @model)` asks: 1 where the candidate has every field of the model once, of the same TYPE; 0 where not; 2 where the model has a field that is no single
            # declaration (a method, a block, a nested Structure), or the candidate may hold the name in such a one
            covered:
                @@: ours := (cast: (@@) model\\storage), theirs := (cast: (@@) candidate\\storage)
                at :size_t 0U
                while: at < length(model)
                    slot :@@ ours + at
                    at := at + 1U
                    kind :int Printer\\arena_place\\field(arena slot)
                    if: kind = Printer\\field\\comment || kind = Printer\\field\\skip || kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                        continue
                    name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: kind = Printer\\field\\frame && name != 0 && Printer\\arena_name_word\\equals(arena name "return") != 0
                        continue
                    if: name = 0 || (kind != Printer\\field\\declaration && kind != Printer\\field\\record)
                        return: 2
                    size_t: hits := 0U, blocks := 0U, each := 0U
                    held :@KernelLmx 0
                    while: each < length(candidate)
                        place :int Printer\\arena_place\\field(arena theirs + each)
                        if: place = Printer\\field\\frame
                            blocks := blocks + 1U
                        if: (place = Printer\\field\\declaration || place = Printer\\field\\record) && Names\\arena_slot\\lookup(arena theirs + each) = name
                            hits := hits + 1U
                            held := Records\\cell_to_ref_lmx\\declared_type((cast: (@byte) theirs[each]))
                        each := each + 1U
                    if: hits = 0U && blocks != 0U
                        return: 2
                    wanted :@KernelLmx Records\\cell_to_ref_lmx\\declared_type((cast: (@byte) slot@))
                    if: hits != 1U || wanted = 0 || held != wanted
                        return: 0
                return: 1
        ---
        arena_branch_material_to_int:
''')):
    assert s.count(a)==1,(s.count(a),a[:110]); s=s.replace(a,c)
open(q,'w',encoding='utf-8').write(s); print('dispatch-structures lies')
