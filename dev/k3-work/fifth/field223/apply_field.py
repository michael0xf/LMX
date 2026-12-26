# apply_field.py KERNEL_FOLDER: a field of DATA whose first value is the name of a constant pointer of the root (`root :@ MapNil`,
# `const: MapNil :@ @MapAbsent`) is settled as `@MapAbsent` is: the record holds the same static address (fifth, 26 December; opus: the
# author's library lives by this). By anchors over main 80b4601155 (222) or later.
import io, sys
K = sys.argv[1]
p = K + "/builder.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)

once("""                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
                if: Printer\\arena_place\\field(arena cells + 2U) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + 2U) "@") = 0
                    return: 0
""", """                # the value may be the name of a constant of the root that holds an address: what it holds is then taken, as written there
                value :@@ cells + 2U
                stored :@KernelLmx 0
                # 1 where that constant's TYPE is a single `@`: it tells no Model, so none is compared and the field's own head names it (LMX_semantics :1920)
                untyped :int 0
                if: Printer\\arena_place\\field(arena cells + 2U) = Printer\\field\\atom && structure\\parent != 0
                    named_value :@KernelLmx Names\\arena_slot\\lookup(arena cells + 2U)
                    if: named_value != 0
                        home :@@ Builder\\arena_level_name_to_ref_slot\\constant(arena structure named_value)
                        if: home != 0
                            if: Printer\\arena_place\\field(arena home) = Printer\\field\\record
                                if: Records\\value\\type_of((cast: (@byte) home@)) = Types\\arena_to_ref_lmx\\pointer(arena)
                                    held_data :@@ (cast: (@@) home@)
                                    stored := (cast: (@KernelLmx) held_data@)
                                    untyped := 1
                            else:
                                settled :@KernelLmx (cast: (@KernelLmx) home@)
                                value := (cast: (@@) settled\\storage) + 2U
                                typed_word :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) settled\\storage) + 1U)
                                if: typed_word != 0 && Printer\\arena_name_word\\equals(arena typed_word "@") != 0
                                    untyped := 1
                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
                if: stored = 0 && (Printer\\arena_place\\field(arena value) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena value) "@") = 0)
                    return: 0
""")
once("""                over :@KernelLmx (cast: (@KernelLmx) cells[2])
                if: length(over) != 1U
                    return: 0
""", """                over :@KernelLmx 0
                if: stored = 0
                    over := (cast: (@KernelLmx) value@)
                    if: length(over) != 1U
                        return: 0
""")
once("""                inner :@@ (cast: (@@) over\\storage)
                first :@@ inner
                count :size_t 1U
                if: Printer\\arena_place\\field(arena inner) = Printer\\field\\frame
                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner) "\\\\") = 0
                        return: 0
                    steps :@KernelLmx (cast: (@KernelLmx) inner[0])
                    first := (cast: (@@) steps\\storage)
                    count := length(steps)
                # the first step is a Structure of that name, by the lexical levels of the declaration, the only one of its level
                label :@KernelLmx Names\\arena_slot\\lookup(arena first)
                if: label = 0
                    return: 0
                told_first :int 0
                reached :@KernelLmx Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena structure at 0 1 label @told_first)
                if: told_first != 1
                    return: 0
                step :size_t 1U
                while: reached != 0 && step < count
                    reached := Builder\\arena_level_name_to_ref_lmx\\only(arena reached Names\\arena_slot\\lookup(arena first + step))
                    step := step + 1U
""", """                reached :@KernelLmx stored
                if: stored = 0
                    inner :@@ (cast: (@@) over\\storage)
                    first :@@ inner
                    count :size_t 1U
                    if: Printer\\arena_place\\field(arena inner) = Printer\\field\\frame
                        if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner) "\\\\") = 0
                            return: 0
                        steps :@KernelLmx (cast: (@KernelLmx) inner[0])
                        first := (cast: (@@) steps\\storage)
                        count := length(steps)
                    # the first step is a Structure of that name, by the lexical levels of the declaration, the only one of its level
                    label :@KernelLmx Names\\arena_slot\\lookup(arena first)
                    if: label = 0
                        return: 0
                    told_first :int 0
                    reached := Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena structure at 0 1 label @told_first)
                    if: told_first != 1
                        return: 0
                    step :size_t 1U
                    while: reached != 0 && step < count
                        reached := Builder\\arena_level_name_to_ref_lmx\\only(arena reached Names\\arena_slot\\lookup(arena first + step))
                        step := step + 1U
""")
once("""        char_to_int:
            first :char
""", """        arena_level_name_to_ref_slot:
            arena :@KernelArena
            level :@KernelLmx
            name :@KernelLmx
            return: @@
            # the cell of the declaration of the root that `name` names for a constant holding an address: 0 where a nearer level declares the name,
            # where the root declares it not, or where what it declares is not one `:@ @…` written there or its finished record
            constant:
                root :@KernelLmx level
                while: root\\parent != 0
                    if: Builder\\arena_level_name_to_ref_slot\\declared(arena root name) != 0
                        return: 0
                    root := root\\parent
                return: Builder\\arena_level_name_to_ref_slot\\declared(arena root name)
            # the cell of the declaration named `name` among the cells of level and of its modifiers' blocks
            declared:
                cells :@@ (cast: (@@) level\\storage)
                i :size_t 0U
                while: i < length(level)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + i)
                    if: label = name && (Printer\\arena_place\\field(arena cells + i) = Printer\\field\\record || Printer\\arena_place\\field(arena cells + i) = Printer\\field\\declaration)
                        return: cells + i
                    if: label != 0 && Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Records\\value\\type_of((cast: (@byte) cells[i])) = Types\\arena_to_ref_lmx\\structure(arena)
                        found :@@ Builder\\arena_level_name_to_ref_slot\\declared(arena (cast: (@KernelLmx) cells[i]) name)
                        if: found != 0
                            return: found
                    i := i + 1U
                return: 0
        ---
        char_to_int:
            first :char
""")
once("""                if: told_type != 1 || reached = 0 || reached != named_type
                    return: 0
""", """                if: told_type != 1 || reached = 0 || named_type = 0 || (reached != named_type && untyped = 0)
                    return: 0
""")
once("""sizeof(KernelLmx) sys.alignof(KernelLmx) reached 0 0 0 0""", """sizeof(KernelLmx) sys.alignof(KernelLmx) named_type 0 0 0 0""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok builder: a field takes the address a constant of the root holds")
