#!/usr/bin/env python3
# Over kernel 220: the files that a PACKAGE includes are laid on the system's side, right after the packages and before the boundary, so that they see the kernel's names and the other
# packages bare as their package does; the program's includes are laid after the program, as before. python3 -B apply.py KERNEL   (stops if a block is not there)
import pathlib, sys

K = pathlib.Path(sys.argv[1])


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old, t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.encode("utf-8"))


edit("tool.lm2", [
    ('''            folders :@KernelLmx
            settled_out :@size_t
            return: int
            # THE INCLUDED SOURCES''', '''            folders :@KernelLmx
            # the files laid already, one a line, across the passes
            seen :@LowerText
            settled_out :@size_t
            return: int
            # THE INCLUDED SOURCES'''),
    ('''            laid:
                seen :@LowerText LowerOut\\to_ref_text\\new()
                if: seen = 0
                    return: 3
''', '''            laid:
'''),
    ('''                LowerOut\\text_to_int\\release(seen)
                return: code
''', '''                return: code
'''),
    ('''                include_from :size_t 0U
''', '''                include_from :size_t 0U
                seen_includes :@LowerText LowerOut\\to_ref_text\\new()
                if: seen_includes = 0
                    return: 3
'''),
    ('''                                if: gone != 0
                                    return: gone
                                k := k + 1U
                        continue
''', '''                                if: gone != 0
                                    return: gone
                                k := k + 1U
                            # what the packages include is of the system's side, as they are: laid before the boundary
                            if: root != 0
                                package_code :int Tool\\arena_root_include_to_int\\laid(arena root include_from (length(root)) sources_folder program_path listed packages folders seen_includes settled_out)
                                if: package_code != 0
                                    return: package_code
                        continue
'''),
    ('''                laid_code :int Tool\\arena_root_include_to_int\\laid(arena root include_from before_out@ sources_folder program_path listed packages folders settled_out)
''', '''                laid_code :int Tool\\arena_root_include_to_int\\laid(arena root (before_out@) (before_out@) sources_folder program_path listed packages folders seen_includes settled_out)
'''),
])
edit("builder.lm2", [
    ('''            # 1 where the tool has laid included files: they stand at the end of the root
            any:
                if: top = 0 || length(top) = 0U
                    return: 0
                cells :@@ (cast: (@@) top\\storage)
                label :@KernelLmx Names\\arena_slot\\lookup(arena cells + (length(top) - 1U))
                if: label = 0 || length(label) <= 9U || Memory\\left_right_count\\compare((cast: (@char) label\\storage) "lmx_file_" 9U) != 0
                    return: 0
                return: 1
''', '''            # 1 where the tool has laid included files: the packages' stand just before the system's end, the program's at the end of the root
            any:
                if: top = 0 || length(top) = 0U
                    return: 0
                cells :@@ (cast: (@@) top\\storage)
                label :@KernelLmx Names\\arena_slot\\lookup(arena cells + (length(top) - 1U))
                if: label != 0 && length(label) > 9U && Memory\\left_right_count\\compare((cast: (@char) label\\storage) "lmx_file_" 9U) = 0
                    return: 1
                if: arena\\system_end = 0U || arena\\system_end > length(top)
                    return: 0
                label := Names\\arena_slot\\lookup(arena cells + (arena\\system_end - 1U))
                return: (cast: (int) (label != 0 && length(label) > 9U && Memory\\left_right_count\\compare((cast: (@char) label\\storage) "lmx_file_" 9U) = 0))
'''),
])
edit("walk.lm2", [
    ('''                        if: slots != 0
                            slots[made] := (cast: (@) slot)
                        made := made + 1U
''', '''                        if: slots != 0
                            slots[made] := (cast: (@) slot)
                        made := made + 1U
                        # the modules of an included file are read as modules of the root: its declarations (the typedefs of its aliases) are the unit's
                        if: label != 0 && length(label) > 9U && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Memory\\left_right_count\\compare((cast: (@char) label\\storage) "lmx_file_" 9U) = 0
                            made := Walk\\arena_rooted_slots_to_size_t\\put(arena (cast: (@KernelLmx) slot@) slots made)
'''),
])
print("applied")
