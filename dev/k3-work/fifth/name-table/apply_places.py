# apply_places.py KERNELFOLDER [7/8 | 3/4], after apply_table.py, apply_names.py and apply_cache.py (the order of 28 December through fable_pc and opus): the places of a
# table are any number, no longer a power of two. The home of a key is the high half of its mixed hash times the places (no mask, no division); a table made for a known
# count is made once at that count for the load it grows past; one that grows, grows by a half. The arena's record keeps the storage and the number of places. The DATA of
# a table do not change, so the tables of mac-opus and coder get this with no change of theirs
import io, os, sys

kernel = sys.argv[1]
load = sys.argv[2] if len(sys.argv) > 2 else "7/8"
num, den = load.split("/")
if not os.path.exists(os.path.join(kernel, "row_table.lm2")):
    sys.exit("apply_places.py: apply_table.py, apply_names.py and apply_cache.py lie first: " + kernel)


def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def step(at, places, indent):
    pad = " " * indent
    return pad + at + " := " + at + " + 1U\n" + pad + "if: " + at + " = " + places + "\n" + pad + "    " + at + " := 0U\n"


mend("row_table.lm2", [
    ("""                capacity :size_t 16U
                while: capacity < 2U * room
                    capacity := capacity * 2U
""", """                # the places for room entries at the load that a table grows past
                capacity :size_t (room * %sU / %sU + 1U)
                if: capacity < 16U
                    capacity := 16U
""" % (den, num)),
    ("""        table_to_size_t:
""", """        # the home of a key among any number of places: the high half of the mixed word times the places, then the high half of that
        word_places_to_size_t:
            word :size_t
            places :size_t
            return: size_t
            home:
                mixed :size_t (word * 2654435761U)
                mixed := (mixed ^ (mixed >> 29U)) * 3266489917U
                return: ((mixed >> 32U) * places) >> 32U
        ---
        address_places_to_size_t:
            address :@
            places :size_t
            return: size_t
            home:
                return: RowTable\\word_places_to_size_t\\home((cast: (size_t) (cast: (uintptr_t) address)) / sizeof(@) places)
        ---
        table_to_size_t:
"""),
    ("""                mask :size_t length(rows) / width - 1U
                at :size_t (Names\\address_to_size_t\\hash(key) & mask)
                while: slots[at * width] != 0 && slots[at * width] != key
                    at := (at + 1U) & mask
                return: at
""", """                places :size_t length(rows) / width
                at :size_t RowTable\\address_places_to_size_t\\home(key places)
                while: slots[at * width] != 0 && slots[at * width] != key
""" + step("at", "places", 20) + """                return: at
"""),
    ("""                hashed :size_t Names\\address_to_size_t\\hash(key)
                one :@KernelLmx table
""", """                one :@KernelLmx table
"""),
    ("""                    mask :size_t length(rows) / width - 1U
                    at :size_t (hashed & mask)
                    while: slots[at * width] != 0
                        if: slots[at * width] = key
                            if: width = 1U
                                return: slots + at
                            return: slots + (at * width + 1U)
                        at := (at + 1U) & mask
""", """                    places :size_t length(rows) / width
                    at :size_t RowTable\\address_places_to_size_t\\home(key places)
                    while: slots[at * width] != 0
                        if: slots[at * width] = key
                            if: width = 1U
                                return: slots + at
                            return: slots + (at * width + 1U)
""" + step("at", "places", 24)),
    ("""                if: (counted@ + 1U) * 4U > RowTable\\table_width_to_size_t\\capacity(table width) * 3U && RowTable\\arena_table_width_to_int\\grow(arena table width) != 0
""", """                if: (counted@ + 1U) * %sU > RowTable\\table_width_to_size_t\\capacity(table width) * %sU && RowTable\\arena_table_width_to_int\\grow(arena table width) != 0
""" % (den, num)),
    ("""                mask :size_t RowTable\\table_width_to_size_t\\capacity(table width) - 1U
                next :size_t at
                column :size_t 0U
                while: 1
                    next := (next + 1U) & mask
""", """                places :size_t RowTable\\table_width_to_size_t\\capacity(table width)
                next :size_t at
                column :size_t 0U
                while: 1
""" + step("next", "places", 20)),
    ("""                    home :size_t (Names\\address_to_size_t\\hash(moved@) & mask)
                    if: ((next - home) & mask) >= ((next - at) & mask)
""", """                    home :size_t RowTable\\address_places_to_size_t\\home(moved@ places)
                    from_home :size_t (next - home)
                    if: next < home
                        from_home := next + places - home
                    from_hole :size_t (next - at)
                    if: next < at
                        from_hole := next + places - at
                    if: from_home >= from_hole
"""),
    ("""                capacity :size_t length(old) / width
                grown :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) old)) table 2U * capacity * width 0)
                if: grown = 0
                    return: 1
                Memory\\destination_value_count\\fill(grown\\storage 0 2U * capacity * width * sizeof(@))
                from :@@ (cast: (@@) old\\storage)
                into :@@ (cast: (@@) grown\\storage)
                mask :size_t 2U * capacity - 1U
                at :size_t 0U
                while: at < capacity
                    if: from[at * width] != 0
                        to :size_t (Names\\address_to_size_t\\hash(from[at * width]) & mask)
                        while: into[to * width] != 0
                            to := (to + 1U) & mask
""", """                capacity :size_t length(old) / width
                wider :size_t (capacity + capacity / 2U + 1U)
                grown :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) old)) table wider * width 0)
                if: grown = 0
                    return: 1
                Memory\\destination_value_count\\fill(grown\\storage 0 wider * width * sizeof(@))
                from :@@ (cast: (@@) old\\storage)
                into :@@ (cast: (@@) grown\\storage)
                at :size_t 0U
                while: at < capacity
                    if: from[at * width] != 0
                        to :size_t RowTable\\address_places_to_size_t\\home(from[at * width] wider)
                        while: into[to * width] != 0
""" + step("to", "wider", 28)),
    ("""                    grown :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) old)) table 2U * capacity * width 0)
                    if: grown = 0
                        return: -1L
                    Memory\\destination_value_count\\fill(grown\\storage 0 2U * capacity * width * sizeof(@))
""", """                    wider :size_t (capacity + capacity / 2U + 1U)
                    grown :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) old)) table wider * width 0)
                    if: grown = 0
                        return: -1L
                    Memory\\destination_value_count\\fill(grown\\storage 0 wider * width * sizeof(@))
"""),
    ("""                while: capacity < needed
                    capacity := capacity * 2U
""", """                while: capacity < needed
                    capacity := capacity + capacity / 2U + 1U
"""),
])

mend("names.lm2", [
    ("""                while: RowTable\\table_width_to_size_t\\capacity(table 2U) < 2U * rows
""", """                while: RowTable\\table_width_to_size_t\\capacity(table 2U) * %sU < rows * %sU
""" % (num, den)),
    ("""                    mask :size_t length(rows) - 1U
                    at :size_t (hashed & mask)
                    while: slots[at] != 0
                        spelled :@KernelLmx (cast: (@KernelLmx) slots[at])
                        if: length(spelled) = count && (count = 0U || Memory\\left_right_count\\compare(spelled\\storage bytes count) = 0)
                            return: spelled
                        at := (at + 1U) & mask
""", """                    places :size_t length(rows)
                    at :size_t RowTable\\word_places_to_size_t\\home(hashed places)
                    while: slots[at] != 0
                        spelled :@KernelLmx (cast: (@KernelLmx) slots[at])
                        if: length(spelled) = count && (count = 0U || Memory\\left_right_count\\compare(spelled\\storage bytes count) = 0)
                            return: spelled
""" + step("at", "places", 24)),
    ("""                mask :size_t length(rows) - 1U
                at :size_t (Names\\text_count_to_size_t\\hash((cast: (@char) spelling\\storage) length(spelling)) & mask)
                while: slots[at] != 0
                    spelled :@KernelLmx (cast: (@KernelLmx) slots[at])
                    if: length(spelled) = length(spelling) && (length(spelling) = 0U || Memory\\left_right_count\\compare(spelled\\storage spelling\\storage length(spelling)) = 0)
                        break
                    at := (at + 1U) & mask
""", """                places :size_t length(rows)
                at :size_t RowTable\\word_places_to_size_t\\home(Names\\text_count_to_size_t\\hash((cast: (@char) spelling\\storage) length(spelling)) places)
                while: slots[at] != 0
                    spelled :@KernelLmx (cast: (@KernelLmx) slots[at])
                    if: length(spelled) = length(spelling) && (length(spelling) = 0U || Memory\\left_right_count\\compare(spelled\\storage spelling\\storage length(spelling)) = 0)
                        break
""" + step("at", "places", 20)),
    ("""                grown :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) old)) table 2U * size 0)
                if: grown = 0
                    return: 1
                Memory\\destination_value_count\\fill(grown\\storage 0 2U * size * sizeof(@))
""", """                wider :size_t (size + size / 2U + 1U)
                grown :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) old)) table wider 0)
                if: grown = 0
                    return: 1
                Memory\\destination_value_count\\fill(grown\\storage 0 wider * sizeof(@))
"""),
    ("""                mask :size_t 2U * size - 1U
                at :size_t 0U
                while: at < size
                    if: from[at] != 0
                        spelled :@KernelLmx (cast: (@KernelLmx) from[at])
                        to :size_t (Names\\text_count_to_size_t\\hash((cast: (@char) spelled\\storage) length(spelled)) & mask)
                        while: into[to] != 0
                            to := (to + 1U) & mask
""", """                at :size_t 0U
                while: at < size
                    if: from[at] != 0
                        spelled :@KernelLmx (cast: (@KernelLmx) from[at])
                        to :size_t RowTable\\word_places_to_size_t\\home(Names\\text_count_to_size_t\\hash((cast: (@char) spelled\\storage) length(spelled)) wider)
                        while: into[to] != 0
""" + step("to", "wider", 28)),
    ("""                word :size_t ((cast: (size_t) (cast: (uintptr_t) address)) / sizeof(@))
                mixed :size_t (word * 2654435761U)
                hashed :size_t (mixed ^ (mixed >> 15U) ^ (mixed >> 31U))
                slots :@@ arena\\names_slots
                mask :size_t arena\\names_mask
                while: slots != 0
                    at :size_t (hashed & mask)
                    while: slots[2U * at] != 0
                        if: slots[2U * at] = address
                            return: (cast: (@KernelLmx) slots[2U * at + 1U])
                        at := (at + 1U) & mask
                    if: slots = arena\\sealed_slots
                        break
                    slots := arena\\sealed_slots
                    mask := arena\\sealed_mask
""", """                mixed :size_t (((cast: (size_t) (cast: (uintptr_t) address)) / sizeof(@)) * 2654435761U)
                mixed := (mixed ^ (mixed >> 29U)) * 3266489917U
                hashed :size_t (mixed >> 32U)
                slots :@@ arena\\names_slots
                places :size_t arena\\names_places
                while: slots != 0
                    at :size_t ((hashed * places) >> 32U)
                    while: slots[2U * at] != 0
                        if: slots[2U * at] = address
                            return: (cast: (@KernelLmx) slots[2U * at + 1U])
""" + step("at", "places", 24) + """                    if: slots = arena\\sealed_slots
                        break
                    slots := arena\\sealed_slots
                    places := arena\\sealed_places
"""),
    ("""                arena\\names_mask := 0U
""", """                arena\\names_places := 0U
"""),
    ("""                arena\\sealed_mask := 0U
""", """                arena\\sealed_places := 0U
"""),
    ("""                arena\\names_mask := (length(rows) >> 1U) - 1U
""", """                arena\\names_places := length(rows) >> 1U
"""),
    ("""                    arena\\sealed_mask := (length(behind_rows) >> 1U) - 1U
""", """                    arena\\sealed_places := length(behind_rows) >> 1U
"""),
])
mend("layout.lm2", [("""            names_mask :size_t
            sealed_slots :@@
            sealed_mask :size_t
""", """            names_places :size_t
            sealed_slots :@@
            sealed_places :size_t
""")])
mend("arena.lm2", [("""                arena\\names_mask := 0U
                arena\\sealed_slots := 0
                arena\\sealed_mask := 0U
""", """                arena\\names_places := 0U
                arena\\sealed_slots := 0
                arena\\sealed_places := 0U
""")])
print("ok the places of a table are any number, the load " + load)
