# apply.py KERNELFOLDER, for 230, after dispatch: an element of `args` that is the address of a Structure, `p :@S @S`, fits an input `p :@Model` where S has the fields of Model by their names and TYPEs
# (`satisfies` for Structures: LMX_semantics :2321 with :2286, WALK-NOTES section 80)
import sys
q=sys.argv[1]+'/modifiers.lm2'; s=open(q,encoding='utf-8').read()
for a,c in (('''                    type :@KernelLmx Records\\cell_to_ref_lmx\\declared_type((cast: (@byte) slot@))
                    if: type = 0 || Types\\item_to_ref_lmx\\numeric(type) = 0
                        return: 2
                    fits :int 0
''','''                    type :@KernelLmx Modifiers\\arena_level_slot_to_ref_lmx_declared\\type(arena material slot)
                    # the Structure that an address among the material aims at, told by its TYPE; an address of nothing told, an Array and a text have no comparison written
                    shape :@KernelLmx Modifiers\\arena_level_slot_to_ref_lmx_declared\\shape(arena material slot)
                    if: shape = 0 && (type = 0 || Types\\item_to_ref_lmx\\numeric(type) = 0)
                        return: 2
                    fits :int 0
'''),('''                                wanted :@KernelLmx Records\\cell_to_ref_lmx\\declared_type((cast: (@byte) cells[input]))
                                if: wanted = 0 || Admission\\arena_left_right_to_int\\same(arena wanted type) = 0
                                    return: 0
''','''                                wanted :@KernelLmx Modifiers\\arena_level_slot_to_ref_lmx_declared\\type(arena branch cells + input)
                                if: shape != 0
                                    model :@KernelLmx Modifiers\\arena_level_slot_to_ref_lmx_declared\\shape(arena branch cells + input)
                                    if: model = 0
                                        return: 0
                                    if: model != shape
                                        covered :int Modifiers\\arena_model_candidate_to_int\\covered(arena model shape)
                                        if: covered != 1
                                            return: covered
                                if: shape = 0 && (wanted = 0 || Admission\\arena_left_right_to_int\\same(arena wanted type) = 0)
                                    return: 0
'''),('''                        if: number >= plain && Printer\\arena_value_to_int\\written(arena (cast: (@byte) cells[input])) = 0
''','''                        has_value :int 0
                        if: place = Printer\\field\\declaration && Records\\value\\type_of((cast: (@byte) cells[input])) = Types\\arena_to_ref_lmx\\structure(arena)
                            has_value := (cast: (int) (length((cast: (@KernelLmx) cells[input])) > 2U))
                        else:
                            has_value := (cast: (int) (Printer\\arena_value_to_int\\written(arena (cast: (@byte) cells[input])) != 0))
                        if: number >= plain && has_value = 0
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
        arena_level_slot_to_ref_lmx_declared:
            arena :@KernelArena
            level :@KernelLmx
            slot :@@
            return: @KernelLmx
            # the TYPE that the declaration in the cell of level states. A declaration that is no record yet (an input `p :@Model`, a value to be computed) keeps its TYPE as a word: 0 where the word is no TYPE of
            # the system
            type:
                cell :@byte (cast: (@byte) slot@)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\declaration || Records\\value\\type_of(cell) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: Records\\cell_to_ref_lmx\\declared_type(cell)
                body :@KernelLmx (cast: (@KernelLmx) cell)
                if: length(body) < 2U
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) body\\storage) + 1U)
                if: word = 0 || Printer\\arena_name\\composite(arena word) != 0
                    return: 0
                return: Types\\arena_spelling\\system(arena word)
            # the Structure S where that TYPE is `@S`, 0 for any other
            shape:
                cell :@byte (cast: (@byte) slot@)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\declaration || Records\\value\\type_of(cell) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: Modifiers\\arena_type_to_ref_lmx_pointed\\structure(arena Records\\cell_to_ref_lmx\\declared_type(cell))
                body :@KernelLmx (cast: (@KernelLmx) cell)
                if: length(body) < 2U
                    return: 0
                typed :@@ (cast: (@@) body\\storage) + 1U
                word :@KernelLmx Names\\arena_slot\\lookup(arena typed)
                if: word = 0 || Printer\\arena_name\\composite(arena word) != 0
                    return: 0
                if: Printer\\arena_place\\field(arena typed) = Printer\\field\\frame
                    inner :@KernelLmx (cast: (@KernelLmx) typed@)
                    if: Printer\\arena_name_word\\equals(arena word "@") = 0 || length(inner) != 1U || Printer\\arena_place\\field(arena (cast: (@@) inner\\storage)) != Printer\\field\\atom
                        return: 0
                    return: Builder\\arena_level_name_to_ref_lmx\\upward(arena level Names\\arena_slot\\lookup(arena (cast: (@@) inner\\storage)))
                bytes :@char (cast: (@char) word\\storage)
                if: length(word) < 2U || bytes[0U] != '@' || bytes[1U] = '@' || bytes[1U] = '('
                    return: 0
                return: Builder\\arena_level_name_to_ref_lmx\\upward(arena level Names\\arena_bytes_count\\intern(arena bytes + 1U length(word) - 1U))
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
                    @KernelLmx: held := 0, aimed := 0
                    while: each < length(candidate)
                        place :int Printer\\arena_place\\field(arena theirs + each)
                        if: place = Printer\\field\\frame
                            blocks := blocks + 1U
                        if: (place = Printer\\field\\declaration || place = Printer\\field\\record) && Names\\arena_slot\\lookup(arena theirs + each) = name
                            hits := hits + 1U
                            held := Modifiers\\arena_level_slot_to_ref_lmx_declared\\type(arena candidate theirs + each)
                            aimed := Modifiers\\arena_level_slot_to_ref_lmx_declared\\shape(arena candidate theirs + each)
                        each := each + 1U
                    if: hits = 0U && blocks != 0U
                        return: 2
                    wanted :@KernelLmx Modifiers\\arena_level_slot_to_ref_lmx_declared\\type(arena model slot)
                    model_aim :@KernelLmx Modifiers\\arena_level_slot_to_ref_lmx_declared\\shape(arena model slot)
                    if: hits != 1U || model_aim != aimed
                        return: 0
                    if: model_aim = 0 && wanted = 0
                        return: 2
                    if: model_aim = 0 && held != wanted
                        return: 0
                return: 1
        ---
        arena_branch_material_to_int:
''')):
    assert s.count(a)==1,(s.count(a),a[:110]); s=s.replace(a,c)
open(q,'w',encoding='utf-8').write(s); print('dispatch-structures lies')
