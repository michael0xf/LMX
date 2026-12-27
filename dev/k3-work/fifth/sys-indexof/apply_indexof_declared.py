# apply_indexof_declared.py KERNEL_FOLDER (over the kernel WITH apply_indexof.py, i.e. 226): an element of the parent that is a declaration `c :lmx @One` holds the reference its
# value names (the book's example of LMX_semantics 13.5: One stands at the physical positions 2 and 5). The declaration lies in the graph as written, so the name after `@` is
# resolved from the parent by the kernel's ONE resolution of a declared name (Builder arena_level_name_told_to_ref_lmx\lexical, the author, 25 December); one method of
# Records, asked by both roads. A declaration of a reference that is not one such written name stops by words: never skipped in silence.
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert s.count(old) == count, (name, old[:70], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

WORDS = "sys.indexof: the parent declares a reference that is not one written name of a Structure: this is not written yet"

edit("records.lm2", [
# the method
("""        # `sys.indexof(field parent)` and `(field index parent)` of a program (the interpreter's found_index does the same): by the address of the field
""", """        # whether the cell at place of parent is a declaration `name :T value` whose value is the address of sought: 1 it is, 0 it holds no such reference, -1 where its TYPE is a
        # reference and the value is not one written name that the kernel resolves without running anything
        place_owner_sought_to_int:
            arena :@KernelArena
            place :@@
            parent :@KernelLmx
            sought :@
            return: int
            refers:
                declared_name :@KernelLmx 0
                typed :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena place @declared_name)
                if: typed = 0 || declared_name = 0
                    return: 0
                written :@KernelLmx (cast: (@KernelLmx) place@)
                if: length(written) != 3U
                    return: 0
                parts :@@ (cast: (@@) written\\storage)
                given :@KernelLmx (cast: (@KernelLmx) parts[2])
                if: given = 0
                    return: 0
                # the TYPE of a reference: `lmx`, or written with `@`
                reference :int 0
                if: Records\\value\\type_of((cast: (@byte) typed)) = Types\\arena_to_ref_lmx\\characters(arena) && length(typed) != 0U
                    type_chars :@char (cast: (@char) typed\\storage)
                    if: type_chars[0] = '@' || (length(typed) = 3U && type_chars[0] = 'l' && type_chars[1] = 'm' && type_chars[2] = 'x')
                        reference := 1
                # the address is the Frame `@` over one name (the form the builder reads); a path under `@`, another expression or a word that is no number is not told here
                given_slot :@@ parts + 2U
                if: Printer\\arena_place\\field(arena given_slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena given_slot) "@") = 0
                    if: reference = 0
                        return: 0
                    if: Records\\value\\type_of((cast: (@byte) given)) = Types\\arena_to_ref_lmx\\structure(arena)
                        return: -1
                    if: Records\\value\\type_of((cast: (@byte) given)) = Types\\arena_to_ref_lmx\\characters(arena) && length(given) != 0U
                        first_char :char ((cast: (@char) given\\storage))@
                        if: (first_char >= 'a' && first_char <= 'z') || (first_char >= 'A' && first_char <= 'Z') || first_char = '_'
                            if: Printer\\arena_name_word\\equals(arena given "nil") = 0 && Printer\\arena_name_word\\equals(arena given "null") = 0 && Printer\\arena_name_word\\equals(arena given "NULL") = 0
                                return: -1
                    return: 0
                if: length(given) != 1U
                    return: -1
                over :@@ (cast: (@@) given\\storage)
                if: Printer\\arena_place\\field(arena over) != Printer\\field\\atom
                    return: -1
                word :@KernelLmx Names\\arena_slot\\lookup(arena over)
                if: word = 0
                    return: -1
                told :int 0
                named :@KernelLmx Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena parent 0U 0 0 word @told)
                if: told != 1
                    return: -1
                return: (cast: (int) ((cast: (@) named) = sought))
        ---
        # `sys.indexof(field parent)` and `(field index parent)` of a program (the interpreter's found_index does the same): by the address of the field
""", 1),
# the two compiled methods (the same text stands in both)
("""                            if: fields\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                                same := (cast: (int) (((cast: (@@) element))[0] = field))
""", """                            if: fields\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                                same := (cast: (int) (((cast: (@@) element))[0] = field))
                        if: element_type != 0 && element_type = Types\\arena_to_ref_lmx\\structure(arena)
                            same := Records\\place_owner_sought_to_int\\refers(arena cells + at parent field)
                            if: same < 0
                                c.fprintf(c.stderr "WORDS\\n")
                                c.exit(16)
""".replace("WORDS", WORDS), 2),
])

edit("interpreter.lm2", [
("""                        if: element_type != 0 && element_type != Types\\arena_to_ref_lmx\\structure(arena) && Interpreter\\state_type_to_int\\pointered(state element_type) != 0
                            same := (cast: (int) ((cast: (@byte) ((cast: (@@) element))[0]) = sought))
""", """                        if: element_type != 0 && element_type != Types\\arena_to_ref_lmx\\structure(arena) && Interpreter\\state_type_to_int\\pointered(state element_type) != 0
                            same := (cast: (int) ((cast: (@byte) ((cast: (@@) element))[0]) = sought))
                        if: element_type != 0 && element_type = Types\\arena_to_ref_lmx\\structure(arena)
                            same := Records\\place_owner_sought_to_int\\refers(arena elements + at parent (cast: (@) sought))
                            if: same < 0
                                return: Interpreter\\state_rule_to_int\\refuse(state "WORDS")
""".replace("WORDS", WORDS), 1),
])
print("ok sys.indexof sees the reference of a declaration")
