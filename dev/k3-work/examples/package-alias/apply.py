#!/usr/bin/env python3
# A signature alias `S :: (…)` was refused («a declaration spells a type word that is no system TYPE and no type of the unit at the name S») whenever its result is a bare `@`: the typedef
# was written with the word `@` alone, which names no TYPE; a bare `@` input came out as `void *`. The result is now `@void`. Beside it, the files of a package are read for aliases
# (opus, 27 December: an alias deeper than one level was never looked at) and take the package's name. Usage: apply.py KERNELFOLDER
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
lay("""                            result_name := Walk\\state_name_to_ref_lmx\\c_word(state result_name)
                            if: result_name != 0 && length(result_name) != 0U
                                while: pointers > 0U
                                    if: LowerOut\\text_char_to_int\\put(text '@') != 0
                                        return: 2
                                    pointers := pointers - 1U
                                if: LowerOut\\text_lmx_to_int\\add(text result_name) != 0
                                    return: 2
                                return: 0
""", """                            result_name := Walk\\state_name_to_ref_lmx\\c_word(state result_name)
                            if: result_name != 0 && length(result_name) != 0U
                                while: pointers > 0U
                                    if: LowerOut\\text_char_to_int\\put(text '@') != 0
                                        return: 2
                                    pointers := pointers - 1U
                                if: LowerOut\\text_lmx_to_int\\add(text result_name) != 0
                                    return: 2
                                # a bare `@` names no TYPE: in C it is `void *`
                                if: ((cast: (@char) result_name\\storage))[length(result_name) - 1U] = '@' && LowerOut\\text_word_to_int\\add(text "void") != 0
                                    return: 2
                                return: 0
""")

# an input of a Model's TYPE is `@KernelLmx` in C (`Pattern :: (source :@RxPreparedSource; …)`), by the rule of a method's own header: the walk knows the input as a Model. A Structure with a
# record of C of its own (KernelArena) keeps its name (opus, 27 December: beside texts/alias-typedef the kernel's names are seen here, and a look by the name wrote `KernelLmx * arena`)
lay("""                                            else:
                                                typed_answer := Walk\\state_text_to_int\\wanted_type(state text)
""", """                                            else:
                                                alias_model :@KernelLmx 0
                                                if: state\\want_head = 0
                                                    alias_model := Walk\\state_model_to_ref_lmx\\of_cell(state 0 state\\want_cell)
                                                if: alias_model != 0
                                                    if: LowerOut\\text_word_to_int\\add(text "@KernelLmx") != 0
                                                        return: 2
                                                else:
                                                    typed_answer := Walk\\state_text_to_int\\wanted_type(state text)
""")

# the typedef of a method given as a field copies the header's lines: a bare `@` there is `@void` too
lay("""                            if: LowerOut\\text_bytes_count_to_int\\add(shapes header\\bytes + from stop - from) != 0 || LowerOut\\text_bytes_count_to_int\\add(call header\\bytes + from name_to - from) != 0
                                return: 2
""", """                            if: LowerOut\\text_bytes_count_to_int\\add(shapes header\\bytes + from stop - from) != 0 || LowerOut\\text_bytes_count_to_int\\add(call header\\bytes + from name_to - from) != 0
                                return: 2
                            if: stop > from && header\\bytes[stop - 1U] = '@' && LowerOut\\text_word_to_int\\add(shapes "void") != 0
                                return: 2
""")
lay("""                    if: LowerOut\\text_bytes_count_to_int\\add(shapes header\\bytes + result_from result_to - result_from) != 0 || LowerOut\\text_char_to_int\\put(shapes '\\n') != 0
                        return: 2
""", """                    if: LowerOut\\text_bytes_count_to_int\\add(shapes header\\bytes + result_from result_to - result_from) != 0
                        return: 2
                    if: header\\bytes[result_to - 1U] = '@' && LowerOut\\text_word_to_int\\add(shapes "void") != 0
                        return: 2
                    if: LowerOut\\text_char_to_int\\put(shapes '\\n') != 0
                        return: 2
""")

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
