#!/usr/bin/env python3
# a signature alias `S :: (…)` in a file's frame (a program, or a file of a package) got the typedef named with the frame's name (`lmx_file_…_S`) or none at all, while its users spell `S`
# (in a package `pack_S`): «a declaration spells a type word that is no system TYPE and no type of the unit» (opus, 27 December: 11 names of the library). The file frames inside a
# package are read for aliases too; a file frame's name is no part of the typedef: the program's alias keeps its plain name, a package's takes the package's. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")


def lay(old, new):
    global t
    assert t.count(old) == 1, (old[:90], t.count(old))
    t = t.replace(old, new)


lay("""                stars :@KernelLmx Names\\arena_bytes_count\\intern(arena "@" 1U)
                module_at :size_t 0U
                module_count :size_t 0U
                modules :@@ Walk\\arena_rooted_to_ref_ref\\groups(arena holder @module_count)
                if: modules = 0
                    return: 2
                while: module_at <= module_count
""", """                stars :@KernelLmx Names\\arena_bytes_count\\intern(arena "@" 1U)
                module_at :size_t 0U
                module_count :size_t 0U
                modules :@@ Walk\\arena_rooted_to_ref_ref\\groups(arena holder @module_count)
                if: modules = 0
                    return: 2
                # the files of a package are frames of the package's frame: their aliases are read with the modules
                widened :@@ modules
                widened_count :size_t module_count
                pass :int 0
                while: pass < 2
                    k :size_t 0U
                    n :size_t module_count
                    while: k < module_count
                        outer_cell :@@ (cast: (@@) modules[k])
                        outer_label :@KernelLmx Names\\arena_slot\\lookup(arena outer_cell)
                        k := k + 1U
                        if: Printer\\arena_place\\field(arena outer_cell) != Printer\\field\\frame || (outer_label != 0 && length(outer_label) > 9U && Memory\\left_right_count\\compare((cast: (@char) outer_label\\storage) "lmx_file_" 9U) = 0)
                            continue
                        inside :@KernelLmx (cast: (@KernelLmx) outer_cell@)
                        inside_cells :@@ (cast: (@@) inside\\storage)
                        c :size_t 0U
                        while: c < length(inside)
                            inside_label :@KernelLmx Names\\arena_slot\\lookup(arena inside_cells + c)
                            if: Printer\\arena_place\\field(arena inside_cells + c) = Printer\\field\\frame && inside_label != 0 && length(inside_label) > 9U && Memory\\left_right_count\\compare((cast: (@char) inside_label\\storage) "lmx_file_" 9U) = 0
                                if: pass = 1
                                    widened[n] := (cast: (@) (inside_cells + c))
                                n := n + 1U
                            c := c + 1U
                    if: pass = 0
                        if: n = module_count
                            break
                        widened := (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, (n + 1U) * sizeof(@), sys.alignof(@)))
                        if: widened = 0
                            return: 2
                        k := 0U
                        while: k < module_count
                            widened[k] := modules[k]
                            k := k + 1U
                        widened_count := n
                    pass := pass + 1
                modules := widened
                module_count := widened_count
                while: module_at <= module_count
""")

lay("""                                        module_name :@KernelLmx 0
                                        if: module\\parent != 0
                                            module_name := Names\\arena_address\\lookup(arena (cast: (@) module))
                                            if: module_name = 0
                                                return: 2
""", """                                        module_name :@KernelLmx 0
                                        if: module\\parent != 0
                                            module_name := Names\\arena_address\\lookup(arena (cast: (@) module))
                                            if: module_name = 0
                                                return: 2
                                            # a file's frame is no name of C: its aliases are the program's, or the package's it lies in
                                            if: length(module_name) > 9U && Memory\\left_right_count\\compare((cast: (@char) module_name\\storage) "lmx_file_" 9U) = 0
                                                module_name := 0
                                                if: module\\parent\\parent != 0
                                                    module_name := Names\\arena_address\\lookup(arena (cast: (@) module\\parent))
""")
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
