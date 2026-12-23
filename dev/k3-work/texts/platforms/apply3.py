#!/usr/bin/env python3
"""The platforms of the product, slice 3: a constant is counted by the translator where it is one number of one TYPE on every platform, else it is left to C (texts, 23 December 2026). Over slices 1, 2.
    apply3.py <kernel folder to read where the other has no such file> <kernel folder to write>"""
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

lay('layout.lm2', [("            platforms :int\n",
"            platforms :int\n"
"            # the one of them that a constant is being counted for (Fold agreed): the widths of the operation are that platform's. 0 at every other time: this machine's\n"
"            counting :int\n")])

W = "Static\\arena_type_platform_to_size_t\\bytes(arena %s arena\\counting)"
lay('static.lm2', [
("                return: Static\\arena_left_right_platform_to_ref_lmx\\arithmetic(arena left right 0)\n", "                return: Static\\arena_left_right_platform_to_ref_lmx\\arithmetic(arena left right arena\\counting)\n"),
("on two numbers, on the machine this tool runs on\n", "on two numbers, on the machine this tool runs on, or on the platform a constant is being counted for\n"),
("                width :size_t Types\\item\\bytes(type)\n", "                width :size_t " + W % "type" + "\n", 3),
(">> (64U - 8U * Types\\item\\bytes(type)))\n", ">> (64U - 8U * " + W % "type" + "))\n"),
("(8U * Types\\item\\bytes(result\\type))", "(8U * " + W % "result\\type" + ")"),
])

lay('fold.lm2', [
("Memory\\count_size\\allocate(3U sizeof(StaticValue))", "Memory\\count_size\\allocate(4U sizeof(StaticValue))"),
("fill(values 0 3U * sizeof(StaticValue))", "fill(values 0 4U * sizeof(StaticValue))"),
("                outcome :int 0\n                if: length(holder) = 1U\n",
 "                outcome :int 0\n                # the TYPEs as they were read: the operation gives an open side the TYPE that holds it here\n                @KernelLmx: first_type := first\\type, second_type := 0\n                two :@StaticValue 0\n                if: length(holder) = 1U\n"),
("                            return: 0\n                        outcome := Static\\arena_sign_left_right_result_to_int\\applied(arena sign first second result)\n                if: outcome != Static\\outcomes\\known\n                    return: 0\n",
 "                            return: 0\n                        two := second\n                        second_type := second\\type\n                        outcome := Static\\arena_sign_left_right_result_to_int\\applied(arena sign first second result)\n                if: outcome != Static\\outcomes\\known\n                    return: 0\n"
 "                if: result\\floating = 0 && (first_type != 0 || second_type != 0) && Fold\\arena_sign_values_to_int\\agreed(arena sign first two result values + 3U first_type second_type) = 0\n                    return: 0\n"),
("                common :@KernelLmx Static\\arena_left_right_to_ref_lmx\\arithmetic(arena arm\\type unread)\n                if: common = 0\n",
 "                common :@KernelLmx Static\\arena_left_right_to_ref_lmx\\arithmetic(arena arm\\type unread)\n                # a common TYPE that is another one on another platform of the product is C's to give\n                if: common = 0 || Static\\arena_type_other_to_int\\parted(arena arm\\type unread) != 0\n"),

("        arena_value_to_ref_byte:\n",
"""        arena_sign_values_to_int:
            arena :@KernelArena
            sign :@ExpressionSign
            @StaticValue: left right result trial
            @KernelLmx: left_type right_type
            return: int
            # 1 where the operation, counted already into result with the widths of this machine, gives the same number in the same TYPE on every platform of the product (KernelArena platforms); 0
            # where one of them has another, and then the operation stays as it is written and C counts it: `1L - 2U` is -1 where long has 8 bytes and 4294967295 where it has 4
            agreed:
                if: arena\\platforms = 0
                    return: 1
                same :int 1
                platform :int 1
                while: same != 0 && platform < Static\\platforms\\every
                    if: (arena\\platforms & platform) != 0
                        left\\type := left_type
                        if: right != 0
                            right\\type := right_type
                        arena\\counting := platform
                        outcome :int Static\\arena_sign_left_right_result_to_int\\applied(arena sign left right trial)
                        arena\\counting := 0
                        if: outcome != Static\\outcomes\\known || trial\\type != result\\type || trial\\negative != result\\negative || trial\\magnitude != result\\magnitude
                            same := 0
                    platform := platform * 2
                return: same
        ---
        arena_value_to_ref_byte:
"""),
])

lay('tool.lm2', [
("                    home\\platforms := Tool\\arena_targets_to_int\\platforms(arena targets)\n", ""),
("                if: result = 0 && components != 0\n                    result := Tool\\arena_components_folder_path_whole_index_root\\read(",
 "                # before the sources are read: the reader counts their constants\n                if: result = 0\n                    home\\platforms := Tool\\arena_targets_to_int\\platforms(arena targets)\n                if: result = 0 && components != 0\n                    result := Tool\\arena_components_folder_path_whole_index_root\\read("),
])
