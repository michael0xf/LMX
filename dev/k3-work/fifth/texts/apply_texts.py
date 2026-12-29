# apply_texts.py TREE (over refs/opus/graph4 and sonnet's apply_s1.py): the next slice after S1 (fable_pc, 28 December): the builder's arena holds ONE text. The start reads
# the kernel part in pieces of whole root items (at least 256 KiB each). Every next piece has a builder arena of its own, with the owner's tables of names behind its own
# (as the program's stand before the kernel's, so a spelling is the owner's string and nothing is added to the owner's arena); what the builder does not find in its own
# text it looks for in the owner's graph root; the finished piece is made once by the Emit and its root cells go behind the owner's. Positions "of the kernel's text"
# count the cells under the builder's root (below_length). NOT DONE HERE: a declaration of an earlier piece that waits for a Model declared in a later one (none at the
# start: the products are compared byte for byte)
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")
if not os.path.exists(os.path.join(kernel, "emit.lm2")):
    sys.exit("apply_texts.py: apply_s1.py of sonnet lies first: " + kernel)


def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


mend("layout.lm2", [("""            journal :@
""", """            journal :@
            # a builder that reads one text of several: the graph root it builds behind, in the owner's arena, and the number of that root's cells (kernel/l1_graph.lm2 appended)
            below_root :@KernelLmx
            below_length :size_t
""")])
mend("arena.lm2", [("""                arena\\journal := 0
""", """                arena\\journal := 0
                arena\\below_root := 0
                arena\\below_length := 0U
""")])
mend("builder.lm2", [
    # the lookup of a package: not in the text's own root: in the owner's graph
    ("""                        slot := Walk\\arena_named_to_ref_ref\\found(arena top name)
                    if: kept != 0 && slot != 0
""", """                        slot := Walk\\arena_named_to_ref_ref\\found(arena top name)
                    if: kept != 0 && slot != 0
"""),
    ("""                if: slot != 0 && Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                    module :@KernelLmx (cast: (@KernelLmx) slot@)
""", """                if: slot = 0 && arena\\below_root != 0
                    held :@@ Walk\\arena_named_to_ref_ref\\found(arena arena\\below_root name)
                    if: held != 0 && Records\\value\\type_of((cast: (@byte) held@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        return: (cast: (@KernelLmx) held@)
                if: slot != 0 && Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                    module :@KernelLmx (cast: (@KernelLmx) slot@)
"""),
    ("""                    while: at < arena\\system_end && at < length(top)
                        if: (cast: (@byte) roots[at]) = (cast: (@byte) outer)
""", """                    while: at + arena\\below_length < arena\\system_end && at < length(top)
                        if: (cast: (@byte) roots[at]) = (cast: (@byte) outer)
"""),
    # positions of the kernel's text count the cells under this root
    ("""                    return: (cast: (int) (at < arena\\system_end))
""", """                    return: (cast: (int) (at + arena\\below_length < arena\\system_end))
"""),
    ("""                while: i < arena\\system_end && i < length(around)
""", """                while: i + arena\\below_length < arena\\system_end && i < length(around)
"""),
    ("""                    if: line < length(level) && line >= arena\\system_end
""", """                    if: line < length(level) && line + arena\\below_length >= arena\\system_end
"""),
])

# the step of the cells that stood before `from` and wait, a method of its own: `graph` calls it, and `appended` calls it after a piece
path = os.path.join(kernel, "builder.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
head = text.index("        arena_root_from:\n")
first = text.index("            graph:\n", head)
a = text.index("                # the cells that stood before `from` and wait", first)
b = text.index("                while: count != 0U && failed = 0\n", a)
block = text[a:b]
assert block.count("lost = 0\n") == 1 and "waiting_cells" in block, "the waiting block"
block = block.replace("                lost :int arena\\waiting_lost\n", "")
# the two linear looks of the block become two tables of addresses, made once a call: the root cells before `from` (where a holder still stands) and the names of the
# cells from `from` (a word that the new text brings)
def one(text, old, new):
    assert text.count(old) == 1, (text.count(old), old)
    return text.replace(old, new)


block = one(block, """                    while: kept != 0 && failed = 0
""", """                    olds :@AddressTableFields 0
                    brought :@AddressTableFields 0
                    if: kept != 0
                        olds := (cast: (@AddressTableFields) Memory\\count_size\\allocate(1U sizeof(AddressTableFields)))
                        brought := (cast: (@AddressTableFields) Memory\\count_size\\allocate(1U sizeof(AddressTableFields)))
                        if: olds = 0 || brought = 0
                            failed := 1
                        k :size_t 0U
                        while: failed = 0 && k < length(root)
                            if: k < from
                                if: root_cells[k] != 0 && AddressTable\\table_address\\find(olds root_cells[k]) < 0
                                    failed := AddressTable\\table_address\\put(olds root_cells[k])
                            else:
                                said :@KernelLmx Names\\arena_slot\\lookup(arena root_cells + k)
                                if: said != 0 && AddressTable\\table_address\\find(brought (cast: (@) said)) < 0
                                    failed := AddressTable\\table_address\\put(brought (cast: (@) said))
                            k := k + 1U
                    while: kept != 0 && failed = 0
""")
block = one(block, """                        fresh :size_t from
                        while: named = 0 && fresh < length(root)
                            if: Names\\arena_slot\\lookup(arena root_cells + fresh) = word
                                named := 1
                            fresh := fresh + 1U
""", """                        if: named = 0 && AddressTable\\table_address\\find(brought (cast: (@) word)) >= 0
                            named := 1
""")
block = one(block, """                        found :size_t 0U
                        while: top != 0 && top\\parent = root && stands = 0 && found < from
                            if: root_cells[found] = (cast: (@) top)
                                stands := 1
                            found := found + 1U
""", """                        if: top != 0 && top\\parent = root && AddressTable\\table_address\\find(olds (cast: (@) top)) >= 0
                            stands := 1
""")
block = one(block, """                        kept := (cast: (@@) kept[1])
""", """                        kept := (cast: (@@) kept[1])
                    if: olds != 0
                        Memory\\address\\free(olds\\met)
                        Memory\\address\\free(olds\\table)
                        Memory\\address\\free(olds)
                    if: brought != 0
                        Memory\\address\\free(brought\\met)
                        Memory\\address\\free(brought\\table)
                        Memory\\address\\free(brought)
""")
method = """            owing:
                failed :int 0
                gone :int arena\\waiting_lost
""" + block.replace("if: from != 0U && lost = 0\n", "if: from != 0U && gone = 0\n") + """                return: failed
"""
call = """                lost :int arena\\waiting_lost
                if: owing() != 0
                    failed := 1
"""
text = text[:first] + method + text[first:a] + call + text[b:]
io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))

# the lexical lookup: after the text's own root, the owner's
path = os.path.join(kernel, "builder.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
head = text.index("        arena_level_name_told_to_ref_lmx:\n")
tail = text.index("        arena_level_name_to_int:\n", head)
body = text[head:tail]
old = """                here :@KernelLmx level
                while: here != 0
"""
assert body.count(old) == 1, ("lexical start", body.count(old))
body = body.replace(old, """                here :@KernelLmx level
                under :int 0
                while: here != 0
""")
old = """                    here := here\\parent
                told@ := reason
"""
assert body.count(old) == 1, ("lexical end", body.count(old))
body = body.replace(old, """                    here := here\\parent
                    if: here = 0 && under = 0 && arena\\below_root != 0
                        here := arena\\below_root
                        under := 1
                told@ := reason
""")
text = text[:head] + body + text[tail:]
io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))

mend("l1_graph.lm2", [("""        read:
            arena :@KernelArena
            text :@KernelLmx
            return: @KernelLmx
""", """        arena_root_bytes_count_refusal:
            arena :@KernelArena
            root :@KernelLmx
            const: bytes :@char
            count :size_t
            refusal :@@P0Document
            return: int
            # ONE MORE TEXT OF A GRAPH BUILT: the text is read and built in a builder arena of its own, behind which the owner's tables of names stand, and made once in
            # `arena` by the Emit; its root cells go behind those of `root`. 0; 1 where memory is short or the Builder fails; 2 where the reader refuses (`refusal`
            # takes its document, left open)
            appended:
                refusal@ := 0
                builder :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena) arena\\chunk_size)
                if: builder = 0
                    return: 1
                builder\\system_end := arena\\system_end
                builder\\kernel_end := arena\\kernel_end
                builder\\below_root := root
                builder\\below_length := length(root)
                owner :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: Names\\arena_next_to_int\\fronted(builder (cast: (@KernelLmx) (owner\\names)@) (cast: (@KernelLmx) (owner\\spellings_index)@)) != 0
                    Arena\\arena\\release(builder)
                    return: 1
                if: Names\\arena_names_reserve\\address_table(builder count / 8U) != 0
                    Arena\\arena\\release(builder)
                    return: 1
                document :@P0Document Reader\\arena_source_count\\read(builder bytes count)
                if: document = 0
                    Arena\\arena\\release(builder)
                    return: 1
                if: document\\code != 0
                    document\\arena := arena
                    document\\root := 0
                    refusal@ := document
                    Arena\\arena\\release(builder)
                    return: 2
                more :@KernelLmx document\\root
                Document\\document\\close(document)
                made :@KernelLmx 0
                if: more != 0 && Builder\\arena_root\\graph(builder more) = 0
                    made := Emit\\from_to_root_to_ref_lmx\\graph(builder arena more)
                Arena\\arena\\release(builder)
                if: made = 0
                    return: 1
                if: length(made) = 0U
                    return: 0
                size_t: old := length(root), whole := length(root) + length(made)
                cells :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena whole * sizeof(@) sys.alignof(@)))
                if: cells = 0
                    return: 1
                if: old != 0U
                    Memory\\destination_source_count\\copy(cells root\\storage old * sizeof(@))
                Memory\\destination_source_count\\copy(cells + old made\\storage (whole - old) * sizeof(@))
                root\\storage := (cast: (@byte) cells)
                root\\length := whole
                at :size_t old
                while: at < whole
                    type :@KernelLmx Records\\value\\type_of((cast: (@byte) cells[at]))
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                    if: fields\\family = Types\\arena_to_ref_lmx\\structure(arena) || fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                        sys.changeParent((cast: (@KernelLmx) cells[at]) root)
                    at := at + 1U
                # a declaration of an earlier piece that waits for a Model of this one is settled now, as `continued` settles it for a text appended
                settled :size_t 0U
                return: Builder\\arena_root_from\\owing(arena root old @settled)
        ---
        read:
            arena :@KernelArena
            text :@KernelLmx
            return: @KernelLmx
""")])

mend("stub.lm2", [("""                    kernel :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text split @refusal)
""", """                    # ONE TEXT AT A TIME: pieces of whole root items, at least 256 KiB each; the builder holds one of them
                    size_t: taken := 0U, piece := 0U
                    while: taken < split && taken < 262144U
                        taken := Splice\\text_count_start_to_size_t_item\\item(text split taken)
                    kernel :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text taken @refusal)
                    while: kernel != 0 && taken < split
                        piece := taken
                        while: piece < split && piece - taken < 262144U
                            piece := Splice\\text_count_start_to_size_t_item\\item(text split piece)
                        if: L1Graph\\arena_root_bytes_count_refusal\\appended(arena kernel text + taken piece - taken @refusal) != 0
                            kernel := 0
                        taken := piece
""")])
# A TRIAL ONLY (--switch): LMX_WHOLE reads the kernel part whole; LMX_PIECE=N takes pieces of at least N bytes; LMX_PIECE=0 ends a piece after each root item that is
# a group `immutable:` (comments and includes go with the group that follows)
if "--switch" in sys.argv:
    mend("stub.lm2", [("""                    size_t: taken := 0U, piece := 0U
                    while: taken < split && taken < 262144U
                        taken := Splice\\text_count_start_to_size_t_item\\item(text split taken)
""", """                    size_t: taken := 0U, piece := 0U, least := 262144U, start := 0U
                    group :int 0
                    told :@char c.getenv("LMX_PIECE")
                    if: told != 0
                        least := (cast: (size_t) c.strtoul(told c.NULL 10))
                        if: least = 0U
                            group := 1
                    if: c.getenv("LMX_WHOLE") != 0
                        least := split
                        group := 0
                    while: taken < split && (taken < least || group != 0)
                        start := taken
                        taken := Splice\\text_count_start_to_size_t_item\\item(text split taken)
                        if: group != 0 && Memory\\left_right_count\\compare(text + start "immutable:" 10U) = 0
                            break
"""), ("""                        while: piece < split && piece - taken < 262144U
                            piece := Splice\\text_count_start_to_size_t_item\\item(text split piece)
""", """                        while: piece < split && (piece - taken < least || group != 0)
                            start := piece
                            piece := Splice\\text_count_start_to_size_t_item\\item(text split piece)
                            if: group != 0 && Memory\\left_right_count\\compare(text + start "immutable:" 10U) = 0
                                break
""")])
    print("trial switch LMX_WHOLE, LMX_PIECE")
print("applied: the builder reads one text at a time")
