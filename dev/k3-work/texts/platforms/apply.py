#!/usr/bin/env python3
"""The platforms of the product, slice 1: two TYPEs are one where they are one on every platform the recipe names (texts, 23 December 2026).
    apply.py <kernel folder to read where the other has no such file> <kernel folder to write>"""
import os, sys
src, out = sys.argv[1:3]
def lay(name, prs):
    p = os.path.join(out, name)
    t = open(p if os.path.exists(p) else os.path.join(src, name), encoding='utf-8', newline='').read()
    for o, n in prs:
        assert t.count(o) == 1, (name, t.count(o), o[:90])
        t = t.replace(o, n)
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print(name, len(prs))

lay('layout.lm2', [("            system_end :size_t\n",
"            system_end :size_t\n"
"            # the platforms the product compiled in this arena is written for, the bits of Static platforms (the rows of `targets` of its recipe; without them every one): a decision that a size\n"
"            # takes part in is taken from them, not from the machine this tool runs on. 0: nobody told it, and the product is for this machine\n"
"            platforms :int\n")])

lay('static.lm2', [("        arena_type_negative_magnitude_to_int:\n",
"""        # the platforms of `os:` that have a profile, a bit for each. `standard` is the row `default`: Linux, on x86 and on ARM. The two differ in the sign of `char`, which no decision of the walk
        # asks today; on the day one does, `standard` is two profiles
        platforms:
            standard :int 1
            win :int 2
            mac :int 4
            every :int 7
        arena_type_platform_to_size_t:
            arena :@KernelArena
            type :@KernelLmx
            platform :int
            return: size_t
            # the bytes of a system TYPE on a platform, measured on each (dev/k3-work/mac-haiku/profile): four TYPEs differ, every other has the bytes it has here
            bytes:
                if: type = Literal\\arena_spelled\\system(arena "long") || type = Literal\\arena_spelled\\system(arena "ulong")
                    if: platform = platforms\\win
                        return: 4U
                    return: 8U
                if: type = Literal\\arena_spelled\\system(arena "wchar_t")
                    if: platform = platforms\\win
                        return: 2U
                    return: 4U
                if: type = Literal\\arena_spelled\\system(arena "ldouble")
                    if: platform = platforms\\standard
                        return: 16U
                    return: 8U
                return: Types\\item\\bytes(type)
        ---
        arena_type_other_to_int:
            arena :@KernelArena
            @KernelLmx: type other
            return: int
            # whether two system TYPEs have as many bytes on every platform of the product
            as_wide:
                if: arena\\platforms = 0
                    return: (cast: (int) (Types\\item\\bytes(type) = Types\\item\\bytes(other)))
                platform :int 1
                while: platform < platforms\\every
                    if: (arena\\platforms & platform) != 0 && arena_type_platform_to_size_t\\bytes(arena type platform) != arena_type_platform_to_size_t\\bytes(arena other platform)
                        return: 0
                    platform := platform * 2
                return: 1
        ---
        arena_type_negative_magnitude_to_int:
""")])

lay('admission.lm2', [
("                    if: Types\\item\\bytes(one) != Types\\item\\bytes(other)\n                        return: 0\n                    @KernelLmx:\n                        character",
"                    if: Static\\arena_type_other_to_int\\as_wide(arena one other) = 0\n                        return: 0\n                    @KernelLmx:\n                        character"),
("int and long are one on a target whose\n            # long is 32 bits and two where it is 64,",
"int and long are one in a product for targets whose\n            # long is 32 bits and two where one of its targets has 64 (the product's targets, not the machine of this tool: KernelArena platforms),"),
])

lay('tool.lm2', [
("        # the lines of lmx.build: `row.field=values`",
"""        arena_targets_to_int:
            arena :@KernelArena
            targets :@KernelLmx
            return: int
            # the platforms the product is written for, the bits of Static platforms: the rows of `targets` by their names, which are the branches of `os:`; a recipe without rows is for every one
            platforms:
                if: targets = 0 || L1Graph\\slots\\count(targets) = 0U
                    return: Static\\platforms\\every
                named :int 0
                at :size_t 0U
                while: at < L1Graph\\slots\\count(targets)
                    name :@KernelLmx L1Graph\\cell_name\\lookup(arena L1Graph\\slot_at\\address(targets at))
                    if: name != 0
                        platform :int Static\\platforms\\standard
                        if: Printer\\arena_name_word\\equals(arena name "win") != 0
                            platform := Static\\platforms\\win
                        if: Printer\\arena_name_word\\equals(arena name "mac") != 0
                            platform := Static\\platforms\\mac
                        named := named | platform
                    at := at + 1U
                return: named
        ---
        # the lines of lmx.build: `row.field=values`"""),
("                made_read :@ 0\n                if: result = 0\n",
"                made_read :@ 0\n                if: result = 0\n                    home\\platforms := Tool\\arena_targets_to_int\\platforms(arena targets)\n"),
])
