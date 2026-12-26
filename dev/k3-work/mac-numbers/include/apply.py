#!/usr/bin/env python3
# `include: "x.lm2"` of a source of LMX (DESIGN.md), over main with import-f laid on it:
#   python3 -B ../import-f/apply.py KERNEL && python3 -B apply.py KERNEL
# Every block it replaces must stand there, else it stops and writes nothing.
import sys, pathlib

K = pathlib.Path(sys.argv[1])
text = {}
for name in ("builder", "walk", "unit", "unit_declarations", "tool"):
    with open(K / (name + ".lm2"), encoding="utf-8", newline="") as f:
        text[name] = f.read()

def between(name, start, end, new):
    t = text[name]
    assert t.count(start) == 1, (name, "start", start, t.count(start))
    a = t.index(start)
    b = t.index(end, a)
    text[name] = t[:a] + new + t[b:]

def one(name, old, new):
    assert text[name].count(old) == 1, (name, old, text[name].count(old))
    text[name] = text[name].replace(old, new)

# ------------------------------------------------------------------ builder: the file of an include line, and the package a dotted name reaches
PACKAGE = '''        arena_include_to_ref_lmx:
            arena :@KernelArena
            line :@KernelLmx
            path :@@char
            count :@size_t
            return: @KernelLmx
            # the name of the file that the `include:` line names where it is a source of LMX (`.lm2`), its folders and extension off, the path as written into path and count;
            # 0 for any other line, a C header among them
            file:
                if: line = 0 || length(line) = 0U
                    return: 0
                spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena (cast: (@@) line\\storage))
                if: spelled = 0
                    return: 0
                bytes :@char (cast: (@char) spelled\\storage)
                n :size_t length(spelled)
                if: n >= 2U && bytes[0] = '"' && bytes[n - 1U] = '"'
                    bytes := bytes + 1U
                    n := n - 2U
                if: n < 5U || Memory\\left_right_count\\compare(bytes + n - 4U ".lm2" 4U) != 0
                    return: 0
                start :size_t n - 4U
                while: start > 0U && bytes[start - 1U] != '/' && bytes[start - 1U] != '\\\\'
                    start := start - 1U
                if: start >= n - 4U
                    return: 0
                path@ := bytes
                count@ := n
                return: Names\\arena_bytes_count\\intern(arena bytes + start n - 4U - start)
        ---
        arena_laid_name_to_ref_lmx:
            arena :@KernelArena
            name :@KernelLmx
            return: @KernelLmx
            # the name under which the tool lays the included file `name` at the root: `lmx_file_name`, which no bare name of a text meets
            made:
                built :@LowerText LowerOut\\to_ref_text\\new()
                if: built = 0 || LowerOut\\text_word_to_int\\add(built "lmx_file_") != 0 || LowerOut\\text_bytes_count_to_int\\add(built (cast: (@char) name\\storage) length(name)) != 0
                    return: 0
                word :@KernelLmx Names\\arena_bytes_count\\intern(arena built\\bytes built\\used)
                LowerOut\\text_to_int\\release(built)
                return: word
        ---
        arena_laid_to_int:
            arena :@KernelArena
            top :@KernelLmx
            return: int
            # 1 where the tool has laid included files: they stand at the end of the root
            any:
                if: top = 0 || length(top) = 0U
                    return: 0
                cells :@@ (cast: (@@) top\\storage)
                label :@KernelLmx Names\\arena_slot\\lookup(arena cells + (length(top) - 1U))
                if: label = 0 || length(label) <= 9U || Memory\\left_right_count\\compare((cast: (@char) label\\storage) "lmx_file_" 9U) != 0
                    return: 0
                return: 1
        ---
        arena_package_to_ref_lmx:
            arena :@KernelArena
            from :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            # THE PACKAGE that `name.member` reaches from the place from: a package of the kernel at the root, or a source that an `include:` visible from there names (the author,
            # 25 December: `include` opens access in the frame only). Visible: the lines of from and of the levels above it; a laid file sees its own lines, never its includer's
            reached:
                if: from = 0 || name = 0
                    return: 0
                top :@KernelLmx from
                while: top\\parent != 0
                    top := top\\parent
                slot :@@ Walk\\arena_named_to_ref_ref\\found(arena top name)
                if: slot != 0 && Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                    module :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: arena\\system_end = 0U
                        return: module
                    outer :@KernelLmx module
                    while: outer\\parent != 0 && outer\\parent != top
                        outer := outer\\parent
                    roots :@@ (cast: (@@) top\\storage)
                    at :size_t 0U
                    while: at < arena\\system_end && at < length(top)
                        if: (cast: (@byte) roots[at]) = (cast: (@byte) outer)
                            return: module
                        at := at + 1U
                laid :@KernelLmx Builder\\arena_laid_name_to_ref_lmx\\made(arena name)
                if: laid = 0
                    return: 0
                found :@@ Walk\\arena_named_to_ref_ref\\found(arena top laid)
                if: found = 0 || Records\\value\\type_of((cast: (@byte) found@)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                here :@KernelLmx from
                while: here != 0
                    cells :@@ (cast: (@@) here\\storage)
                    i :size_t 0U
                    while: i < length(here)
                        label :@KernelLmx Names\\arena_slot\\lookup(arena cells + i)
                        if: label != 0 && length(label) = 7U && Printer\\arena_name_word\\equals(arena label "include") != 0 && Records\\value\\type_of((cast: (@byte) cells[i])) = Types\\arena_to_ref_lmx\\structure(arena)
                            written :@char 0
                            written_count :size_t 0U
                            if: Builder\\arena_include_to_ref_lmx\\file(arena (cast: (@KernelLmx) cells[i]) @written @written_count) = name
                                return: (cast: (@KernelLmx) found@)
                        i := i + 1U
                    if: here\\parent = top
                        own :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) here))
                        if: own != 0 && length(own) > 9U && Memory\\left_right_count\\compare((cast: (@char) own\\storage) "lmx_file_" 9U) = 0
                            return: 0
                    here := here\\parent
                return: 0
        ---
'''
one("builder", "        arena_operand_owner_to_ref_lmx:\n", PACKAGE + "        arena_operand_owner_to_ref_lmx:\n")

# `K.*`: the package K as a dotted name reaches it, else the root's K (a program's own, as before)
one("builder", '''                    root_slot :@@ Walk\\arena_named_to_ref_ref\\found(arena here package)
                    if: root_slot = 0 || Records''', '''                    reached :@KernelLmx Builder\\arena_package_to_ref_lmx\\reached(arena level package)
                    if: reached != 0
                        return: reached
                    root_slot :@@ Walk\\arena_named_to_ref_ref\\found(arena here package)
                    if: root_slot = 0 || Records''')
# the dotted first word of an operand
between("builder", '''                    slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top module_word)
                    if: slot_here = 0 || Records''', '''                    return: Builder\\arena_member_structure_to_ref_lmx\\named(arena (cast: (@KernelLmx) slot_here@) member_word levels)
''', "")
one("builder", '''                    return: Builder\\arena_member_structure_to_ref_lmx\\named(arena (cast: (@KernelLmx) slot_here@) member_word levels)
''', '''                    return: Builder\\arena_member_structure_to_ref_lmx\\named(arena Builder\\arena_package_to_ref_lmx\\reached(arena level module_word) member_word levels)
''')
# an include of a source brings no bare name
one("builder", '''                            if: Walk\\lmx_text_to_int\\among(label "include") != 0 && Builder\\arena_include_to_int\\c_header(arena cells + at) = 0
                                row\\included := 1''', '''                            if: Walk\\lmx_text_to_int\\among(label "include") != 0 && Builder\\arena_include_to_int\\c_header(arena cells + at) = 0 && Builder\\arena_include_to_int\\source(arena cells + at) = 0
                                row\\included := 1''')
# the second method of the group of c_header: the line names a source of LMX
one("builder", '''        ---
        arena_os_name_to_int:
''', '''            # 1 where the include line in slot names a source of LMX
            source:
                if: Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                written :@char 0
                written_count :size_t 0U
                if: Builder\\arena_include_to_ref_lmx\\file(arena (cast: (@KernelLmx) slot@) @written @written_count) = 0
                    return: 0
                return: 1
        ---
        arena_os_name_to_int:
''')

# ------------------------------------------------------------------ walk: a dotted name, a Structure or a value
MODULE = '''                from :@KernelLmx state\\method
                if: state\\origin != 0
                    from := state\\origin
                module :@KernelLmx Builder\\arena_package_to_ref_lmx\\reached(arena from module_word)
                if: module = 0
                    return: 0
'''
WT = text["walk"]
start = "                slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top module_word)\n                if: slot_here = 0 || Printer\\arena_place\\field(arena slot_here) != Printer\\field\\frame\n                    return: 0\n                module :@KernelLmx (cast: (@KernelLmx) slot_here@)\n                # a package is the kernel's: a root Structure of the program's own is reached bare, never by a dot\n"
assert WT.count(start) == 2, ("walk", WT.count(start))
for end in ("                # the level's own look, so that a member under `os:`", "                cells :@@ (cast: (@@) module\\storage)\n                at :size_t 0U\n                while: at < length(module)\n                    asked :c.CellAsked"):
    a = WT.index(start)
    b = WT.index(end, a)
    WT = WT[:a] + MODULE + WT[b:]
# the walk's quick refusal of a name that no group at the top bears does not see a laid file (it stands as lmx_file_<name>): it holds where none are laid
quick = "                if: Walk\\state_container_name_to_int\\absent(state top module_word) != 0\n                    return: 0\n"
assert WT.count(quick) <= 1, ("walk quick", WT.count(quick))
WT = WT.replace(quick, """                if: Walk\\state_container_name_to_int\\absent(state top module_word) != 0
                    # an included file stands as lmx_file_<name>: where any is laid, that name is asked too, so the quick refusal stays for every other dotted name
                    if: Builder\\arena_laid_to_int\\any(state\\arena top) = 0
                        return: 0
                    laid_word :@KernelLmx Builder\\arena_laid_name_to_ref_lmx\\made(state\\arena module_word)
                    if: laid_word = 0 || Walk\\state_container_name_to_int\\absent(state top laid_word) != 0
                        return: 0
""")
text["walk"] = WT

# ------------------------------------------------------------------ unit: an include of a source is no line of C and no refusal
one("unit", '''                                        if: angle_at = length(spelled_line)
                                            outcome := 1
''', '''                                        written :@char 0
                                        written_count :size_t 0U
                                        if: angle_at = length(spelled_line) && Builder\\arena_include_to_ref_lmx\\file(arena given @written @written_count) = 0
                                            outcome := 1
''')
one("unit_declarations", '''                    spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena (cast: (@@) given\\storage))
''', '''                    written :@char 0
                    written_count :size_t 0U
                    if: Builder\\arena_include_to_ref_lmx\\file(arena given @written @written_count) != 0
                        continue
                    spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena (cast: (@@) given\\storage))
''')

# ------------------------------------------------------------------ tool: every included source is laid once, after the program (tool_include.lm2)
fragment = (pathlib.Path(__file__).parent / "tool_include.lm2").read_text(encoding="utf-8")
one("tool", "        folder_name_text_index:\n", fragment + "        folder_name_text_index:\n")
one("tool", """                    if: part = 1
                        if: components != 0 && root != 0
""", """                    if: part = 1
                        if: root != 0
                            include_from := length(root)
                        if: components != 0 && root != 0
""")
one("tool", """                part :int 0
                wraps :@LowerText LowerOut\\to_ref_text\\new()
""", """                part :int 0
                # the cells of the root from here are followed for includes: the packages, the folders and the program
                include_from :size_t 0U
                wraps :@LowerText LowerOut\\to_ref_text\\new()
""")
one("tool", """                settled_out@ := settled_out@ + settled
                root_out@ := root
""", """                settled_out@ := settled_out@ + settled
                laid_code :int Tool\\arena_root_include_to_int\\laid(arena root include_from before_out@ sources_folder program_path listed packages folders settled_out)
                if: laid_code != 0
                    return: laid_code
                root_out@ := root
""")

# ------------------------------------------------------------------ a package folder of several files with `name.lm2` among them: that file is the package, read alone into `name`;
# the others are laid by the `include:` lines that name them (the author, 25 December: each file of a package is a root by its own name)
# a package of one file is framed as it was; of several, only where its own file does not wrap itself in its name (the form before the author's rule, wwm today)
one("tool", """                named :size_t 0U
                Catalogue\\path_out_to_int\\packaged(path\\bytes @named)
                if: named = 0U
""", """                named :size_t 0U
                Catalogue\\path_out_to_int\\packaged(path\\bytes @named)
                if: named = 0U && Tool\\path_to_int_leads\\leads((cast: (@char) path\\bytes)) = 0
""")
one("tool", """                wrapped :int 0
                if: package != 0 && count = 1U && outcome = 0
                    wrapped := Catalogue\\file_name_to_int\\package_file(names[0] name)
                psize :size_t Memory\\text\\measure(path)
                at :size_t 0U
                while: at < count && outcome = 0
""", """                wrapped :int 0
                # the file of the folder that bears its name, where there is one: of a package it is the whole that is read here
                main :size_t count
                k :size_t 0U
                while: package != 0 && k < count && outcome = 0
                    if: Catalogue\\file_name_to_int\\package_file(names[k] name) != 0 && (count = 1U || Tool\\path_file_to_int_leads\\leads_in(path names[k]) != 0)
                        main := k
                        wrapped := 1
                    k := k + 1U
                psize :size_t Memory\\text\\measure(path)
                at :size_t 0U
                while: at < count && outcome = 0
                    if: wrapped != 0 && at != main
                        Memory\\address\\free(names[at])
                        at := at + 1U
                        continue
""")
# an include of the package's own main file is that package: nothing is laid again
one("tool", """                # laid already: the same file is one package; another of its name is refused
""", """                # the main file of a package of the recipe stands already, under the package's name
                owned :@LowerText LowerOut\\to_ref_text\\new()
                if: owned = 0
                    return: 3
                if: Tool\\arena_package_name_to_int\\main(arena listed packages stem sources_folder owned) != 0 && owned\\used = path\\used && Memory\\left_right_count\\compare((cast: (@char) owned\\bytes) (cast: (@char) path\\bytes) path\\used) = 0
                    LowerOut\\text_to_int\\release(owned)
                    LowerOut\\text_to_int\\release(path)
                    return: 0
                LowerOut\\text_to_int\\release(owned)
                # laid already: the same file is one package; another of its name is refused
""")

for name, t in text.items():
    with open(K / (name + ".lm2"), "w", encoding="utf-8", newline="") as f:
        f.write(t)
print("include applied")
