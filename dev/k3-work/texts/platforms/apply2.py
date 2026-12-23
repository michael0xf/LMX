#!/usr/bin/env python3
"""The platforms of the product, slice 2: the TYPE of an operation is one or several, and who decides by a TYPE that is several is refused (texts, 23 December 2026). Over slice 1.
    apply2.py <kernel folder to read where the other has no such file> <kernel folder to write>"""
import os, sys
src, out = sys.argv[1:3]
def lay(name, prs):
    p = os.path.join(out, name)
    t = open(p if os.path.exists(p) else os.path.join(src, name), encoding='utf-8', newline='').read()
    for o, n, *k in prs:
        k = k[0] if k else 1
        assert t.count(o) == k, (name, t.count(o), o[:100])
        t = t.replace(o, n)
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print(name, len(prs))

lay('layout.lm2', [("            bare :int\n            # the place that the path ends at",
"            bare :int\n"
"            # 1 where the TYPE is that of an operation and is another TYPE on another platform of the product (uint + long is a long, and a ulong where long has 4 bytes): the operation is written as it\n"
"            # stands, and only who decides by the TYPE refuses it (Walk state_cell_type_to_int several)\n"
"            several :int\n            # the place that the path ends at")])

t0 = """            # the usual arithmetic conversions of C99 (6.3.1.8) on two numbers: the floating one of the higher rank, else the wider integer one after
            # the promotions, the unsigned one where both are as wide; none where one is no number
            arithmetic:
"""
lay('static.lm2', [
("                if: type = Literal\\arena_spelled\\system(arena \"long\") || type = Literal\\arena_spelled\\system(arena \"ulong\")\n                    if: platform",
"                if: platform = 0\n                    return: Types\\item\\bytes(type)\n                if: type = Literal\\arena_spelled\\system(arena \"long\") || type = Literal\\arena_spelled\\system(arena \"ulong\")\n                    if: platform"),
(t0, """            # the usual arithmetic conversions of C99 (6.3.1.8) on two numbers, on the machine this tool runs on
            arithmetic:
                return: Static\\arena_left_right_platform_to_ref_lmx\\arithmetic(arena left right 0)
        ---
        arena_left_right_platform_to_ref_lmx:
            arena :@KernelArena
            @KernelLmx: left right
            platform :int
            return: @KernelLmx
            # the same on a platform (Static platforms; 0 is this machine): the floating one of the higher rank, else the wider integer one after
            # the promotions, the unsigned one where both are as wide; none where one is no number
            arithmetic:
"""),
("                if: Types\\item\\bytes(wide) > Types\\item\\bytes(other)\n                    return: wide\n                if: Types\\item\\bytes(other) > Types\\item\\bytes(wide)\n                    return: other\n",
"                size_t: wide_bytes := arena_type_platform_to_size_t\\bytes(arena wide platform), other_bytes := arena_type_platform_to_size_t\\bytes(arena other platform)\n                if: wide_bytes > other_bytes\n                    return: wide\n                if: other_bytes > wide_bytes\n                    return: other\n"),
("                return: 1\n        ---\n        arena_type_negative_magnitude_to_int:\n",
"""                return: 1
            # whether the usual arithmetic conversions of the two, promoted already, give one TYPE on one platform of the product and another on another
            parted:
                if: arena\\platforms = 0 || type = 0 || other = 0
                    return: 0
                first :@KernelLmx 0
                platform :int 1
                while: platform < platforms\\every
                    if: (arena\\platforms & platform) != 0
                        made :@KernelLmx Static\\arena_left_right_platform_to_ref_lmx\\arithmetic(arena type other platform)
                        if: made = 0
                            return: 0
                        if: first = 0
                            first := made
                        if: made != first && (Types\\item_to_ref_lmx\\numeric(made) != Types\\item_to_ref_lmx\\numeric(first) || as_wide_of(arena made first) = 0)
                            return: 1
                    platform := platform * 2
                return: 0
        ---
        arena_type_magnitude_to_int:
            arena :@KernelArena
            type :@KernelLmx
            magnitude :ulonglong
            return: int
            # whether a written integer that is a long or a ulong here is a longlong or a ulonglong on another platform of the product, by its size (C99 6.4.4.1)
            parted:
                if: (arena\\platforms & platforms\\win) = 0 || arena\\platforms = platforms\\win
                    return: 0
                if: type = Literal\\arena_spelled\\system(arena "long")
                    return: (cast: (int) (magnitude > 2147483647ULL))
                if: type = Literal\\arena_spelled\\system(arena "ulong")
                    return: (cast: (int) (magnitude > 4294967295ULL))
                return: 0
        ---
        arena_type_negative_magnitude_to_int:
""".replace("as_wide_of(arena made first)", "Static\\arena_type_other_to_int\\as_wide(arena made first)")),
])

RULE = 'the TYPE of the operation is one on one platform of the product and another on another: a `cast:` says which is meant, or a recipe that names its platforms'
lay('walk.lm2', [
("                made\\method_ref := 0\n                made\\container := 0\n                state\\top := state\\top + 1U\n",
 "                made\\method_ref := 0\n                made\\container := 0\n                made\\several := 0\n                state\\top := state\\top + 1U\n"),
("                out\\bare := 0\n                out\\path_cell := 0\n", "                out\\bare := 0\n                out\\several := 0\n                out\\path_cell := 0\n"),
("        # room for wanted more cells of the stack: the list of the cells grows",
"""        state_cell_type_to_int:
            state :@WalkState
            cell :@WalkType
            return: int
            # whether the TYPE of the cell is another TYPE on another platform of the product: that of an operation whose TYPE is (WalkType several), or of an integer as written, by its size
            several:
                if: cell\\several != 0
                    return: 1
                if: cell\\type = 0 || cell\\integer = 0
                    return: 0
                return: Static\\arena_type_magnitude_to_int\\parted(state\\arena cell\\type cell\\magnitude)
        ---
        state_kind_cells_to_int:
            state :@WalkState
            kind :int
            @WalkType: left right
            return: int
            # the same for an operation of the two: a comparison and a logical operation are an int everywhere, a shift is its left side, a pointer moved is a pointer, a place is its own; the usual
            # arithmetic conversions may part
            several:
                if: left\\type = 0 || right\\type = 0
                    return: 0
                if: kind = Operations\\kinds\\shift
                    return: Walk\\state_cell_type_to_int\\several(state left)
                if: kind != Operations\\kinds\\arithmetic && kind != Operations\\kinds\\bitwise
                    return: 0
                if: Walk\\arena_type_to_int\\number(state\\arena left\\type) = 0 || Walk\\arena_type_to_int\\number(state\\arena right\\type) = 0
                    return: 0
                if: Walk\\state_cell_type_to_int\\several(state left) != 0 || Walk\\state_cell_type_to_int\\several(state right) != 0
                    return: 1
                # promoted first, as the operation takes them: a wchar_t is an int on every platform, whatever its width
                return: Static\\arena_type_other_to_int\\parted(state\\arena Walk\\arena_type_to_ref_lmx\\promoted(state\\arena left\\type) Walk\\arena_type_to_ref_lmx\\promoted(state\\arena right\\type))
        ---
        # room for wanted more cells of the stack: the list of the cells grows"""),
("                        out\\type := Walk\\state_name_left_right_to_ref_lmx\\infix(state name left\\type right\\type)\n                    out\\sort := Operations\\sorts\\value\n",
 "                        out\\type := Walk\\state_name_left_right_to_ref_lmx\\infix(state name left\\type right\\type)\n                        out\\several := Walk\\state_kind_cells_to_int\\several(state kind left right)\n                    out\\sort := Operations\\sorts\\value\n"),
("                    out\\open := (cast: (int) (held\\open != 0 && kind = Operations\\kinds\\arithmetic))\n",
 "                    out\\open := (cast: (int) (held\\open != 0 && kind = Operations\\kinds\\arithmetic))\n                    if: kind = Operations\\kinds\\arithmetic || kind = Operations\\kinds\\bitwise\n                        out\\several := Walk\\state_cell_type_to_int\\several(state held)\n"),
("                    out\\type := Walk\\state_name_left_right_to_ref_lmx\\conditional(state 0 first\\type other\\type)\n",
 "                    out\\type := Walk\\state_name_left_right_to_ref_lmx\\conditional(state 0 first\\type other\\type)\n                    out\\several := Walk\\state_kind_cells_to_int\\several(state Operations\\kinds\\arithmetic first other)\n"),
("                unchosen :int (cast: (int) (shown\\bare != 0 || shown\\open != 0))\n",
 "                unchosen :int (cast: (int) (shown\\bare != 0 || shown\\open != 0))\n                parted :int Walk\\state_cell_type_to_int\\several(state shown)\n"),
("                    return: Walk\\state_form_to_int\\note(state \"type number\")\n",
 "                    return: Walk\\state_form_to_int\\note(state \"type number\")\n                if: parted != 0\n                    return: Walk\\state_rule_to_int\\refuse(state \"choose: " + RULE + "\")\n"),
("                            if: shown\\open != 0\n                                open_actuals := 1\n",
 "                            # the TYPE chooses the instance of the method that is called\n                            if: Walk\\state_cell_type_to_int\\several(state shown) != 0 || (typed_actuals != 0 && Static\\arena_type_other_to_int\\parted(arena Walk\\arena_type_to_ref_lmx\\promoted(arena typed_actuals) Walk\\arena_type_to_ref_lmx\\promoted(arena given)) != 0)\n                                state\\wanted := generic\n                                return: Walk\\state_rule_to_int\\refuse(state \"an input of the automatic TYPE: " + RULE + "\")\n                            if: shown\\open != 0\n                                open_actuals := 1\n"),
])
