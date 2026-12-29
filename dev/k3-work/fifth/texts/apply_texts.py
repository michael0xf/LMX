# apply_texts.py TREE [--switch] (over refs/opus/graph4 and sonnet's apply_s1.py): the second half of S1 (fable_pc, 28 December): the builder's arena holds ONE text,
# for every text that is appended. `continued` (kernel/builder.lm2), which every appending caller uses (the stub, the tool, the catalogue), no longer reads into the
# owner's arena: the builder has an arena of its own with the owner's tables of names behind its own (so a spelling is the owner's string and a look of an owner's
# record finds its name), and in it a SHADOW of the Structure appended to: the pointers of the owner's cells, then the cells of the new text. Every look goes as it did
# (one level, old and new cells counted together, the root's rules, the same positions for system_end); the pass does not go into the old cells and takes no step over
# them. The new cells are made once in the owner's arena by the Emit and go behind the owner's; then the cells that waited there are settled, as before.
# Where the owner's list of waiting cells is gone (a collection), the text is read the old way. The stub reads the kernel part in pieces of whole root items, and the
# cells that wait are settled ONCE, after the last piece (sonnet, 29 December: looked at after every piece they were 170 845 retries of four steps, and none of them
# was closed by a later piece); `--per-piece` keeps the look after every piece, to compare.
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")
if not os.path.exists(os.path.join(kernel, "emit.lm2")):
    sys.exit("apply_texts.py: apply_s1.py of sonnet lies first: " + kernel)
trial = "--switch" in sys.argv
once = "--per-piece" not in sys.argv


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where=""):
    assert text.count(old) == 1, (where, text.count(old), old)
    return text.replace(old, new)


def mend(name, pairs):
    text, nl = load(name)
    for old, new in pairs:
        text = one(text, old, new, name)
    store(name, text, nl)


mend("layout.lm2", [("""            journal :@
""", """            journal :@
            # a builder that appends a text: the Structure of its own that shadows the owner's one (the pointers of its cells, then the new cells), and that owner's
            # Structure (kernel/builder.lm2 continued); 0 elsewhere
            shadow :@KernelLmx
            shadow_of :@KernelLmx
            # a text read in pieces: 1 while the cells that wait are not looked at after each piece; and the root's length after the first piece, from which the
            # one look after the last piece takes the names that were brought (kernel/stub.lm2)
            owing_held :int
            owing_from :size_t
""")])
mend("arena.lm2", [("""                arena\\journal := 0
""", """                arena\\journal := 0
                arena\\shadow := 0
                arena\\shadow_of := 0
                arena\\owing_held := 0
                arena\\owing_from := 0U
""")])

text, nl = load("builder.lm2")

# 1. the step of the cells that stood before `from` and wait is a method of its own, and its two linear looks are two tables of addresses made once a call
head = text.index("        arena_root_from:\n")
first = text.index("            graph:\n", head)
a = text.index("                # the cells that stood before `from` and wait", first)
b = text.index("                while: count != 0U && failed = 0\n", a)
block = text[a:b]
assert block.count("lost = 0\n") == 1 and "waiting_cells" in block, "the waiting block"
block = one(block, "                lost :int arena\\waiting_lost\n", "")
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
block = one(block, """                        while: failed = 0 && k < length(root)
                            if: k < from
                                if: root_cells[k] != 0 && AddressTable\\table_address\\find(olds root_cells[k]) < 0
                                    failed := AddressTable\\table_address\\put(olds root_cells[k])
                            else:
                                said :@KernelLmx Names\\arena_slot\\lookup(arena root_cells + k)
""", """                        # the cells that bring names: from `from` on, or, for the one look after a text read in pieces, from the end of its first piece
                        brings :size_t from
                        if: arena\\owing_from != 0U
                            brings := arena\\owing_from
                        while: failed = 0 && k < length(root)
                            if: k < from && root_cells[k] != 0 && AddressTable\\table_address\\find(olds root_cells[k]) < 0
                                failed := AddressTable\\table_address\\put(olds root_cells[k])
                            if: failed = 0 && k >= brings
                                said :@KernelLmx Names\\arena_slot\\lookup(arena root_cells + k)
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

# 2. in a shadow the old root cells are not gone into and take no step
text = one(text, """                        name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                        if: name != 0
""", """                        name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                        if: name != 0 && (arena\\shadow = 0 || built = 0 || count != 1U)
""", "the name step")
text = one(text, """                        old :int (cast: (int) (step\\declaring = 2 || (count = 0U && declared_at < from)))
""", """                        if: arena\\shadow != 0 && count = 0U && declared_at < from
                            declared_at := declared_at + 1U
                            continue
                        old :int (cast: (int) (step\\declaring = 2 || (count = 0U && declared_at < from)))
""", "the declared steps")
# a shadow of a frame under the root stands for that frame where "of the kernel's text" is asked
text = one(text, """                held :@@ (cast: (@@) around\\storage)
                i :size_t 0U
                while: i < arena\\system_end && i < length(around)
                    if: (cast: (@byte) held[i]) = (cast: (@byte) top_of)
""", """                held :@@ (cast: (@@) around\\storage)
                mine :@KernelLmx top_of
                if: mine = arena\\shadow
                    mine := arena\\shadow_of
                i :size_t 0U
                while: i < arena\\system_end && i < length(around)
                    if: (cast: (@byte) held[i]) = (cast: (@byte) mine)
""", "systems")

# 3. `continued`: the text is read and built apart
head = text.index("        arena_root_bytes_count_refusal:\n")
at = text.index("            continued:\n", head)
end = text.index("        ---\n", at)
old_body = text[at:end]
direct = old_body.replace("            continued:\n", "            direct:\n", 1)
apart = """            apart:
                refusal@ := 0
                settled_out@ := 0U
                if: arena = 0 || root = 0 || Names\\arena\\own_spellings(arena) != 0
                    return: 1
                builder :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena) arena\\chunk_size)
                if: builder = 0
                    return: 1
                builder\\system_end := arena\\system_end
                builder\\kernel_end := arena\\kernel_end
                builder\\door := arena\\door
                owner :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: Names\\arena_next_to_int\\fronted(builder (cast: (@KernelLmx) (owner\\names)@) (cast: (@KernelLmx) (owner\\spellings_index)@)) != 0 || Names\\arena_names_reserve\\address_table(builder count / 8U) != 0
                    Arena\\arena\\release(builder)
                    return: 1
                document :@P0Document Reader\\arena_source_count\\read(builder bytes count)
                if: document = 0
                    Arena\\arena\\release(builder)
                    return: 1
                if: document\\code != 0
                    # the words of a refusal lie in the document's own memory, and nobody reads a tree of a refused text
                    document\\arena := arena
                    document\\root := 0
                    refusal@ := document
                    Arena\\arena\\release(builder)
                    return: 2
                more :@KernelLmx document\\root
                Document\\document\\close(document)
                if: more = 0 || length(more) = 0U
                    Arena\\arena\\release(builder)
                    return: (cast: (int) (more = 0))
                size_t: old := length(root), whole := length(root) + length(more)
                shadow :@KernelLmx Graph\\arena_parent_count\\create(builder root\\parent whole)
                if: shadow = 0
                    Arena\\arena\\release(builder)
                    return: 1
                cells :@@ (cast: (@@) shadow\\storage)
                if: old != 0U
                    Memory\\destination_source_count\\copy(cells root\\storage old * sizeof(@))
                Memory\\destination_source_count\\copy(cells + old more\\storage (whole - old) * sizeof(@))
                called :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) root))
                if: called != 0 && Names\\arena_address_record\\bind(builder (cast: (@) shadow) called) != 0
                    Arena\\arena\\release(builder)
                    return: 1
                at :size_t old
                while: at < whole
                    type :@KernelLmx Records\\value\\type_of((cast: (@byte) cells[at]))
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                    if: fields\\family = Types\\arena_to_ref_lmx\\structure(builder) || fields\\family = Types\\arena_to_ref_lmx\\characters(builder)
                        sys.changeParent((cast: (@KernelLmx) cells[at]) shadow)
                    at := at + 1U
                builder\\shadow := shadow
                builder\\shadow_of := root
                # sonnet's entry for a text appended: the shadow's cells from `old` on are made in `arena` and go behind those of `root` in a storage made once
                made :@KernelLmx 0
                if: Builder\\arena_root_from\\graph(builder shadow old settled_out) = 0
                    made := Emit\\from_to_root_behind_to_ref_lmx\\made(builder arena shadow root old)
                Arena\\arena\\release(builder)
                if: made = 0
                    return: 1
                # the owner's cells that waited for a name that this text brings
                settled :size_t 0U
                if: arena\\owing_held = 0 && Builder\\arena_root_from\\owing(arena root old @settled) != 0
                    return: 1
                settled_out@ := settled_out@ + settled
                return: 0
"""
chosen = """            continued:
                # after a collection the owner's list of waiting cells is gone, and the old cells are walked: the text is read into the owner's arena, as before
                if: arena != 0 && arena\\waiting_lost != 0
                    return: direct()
                return: apart()
"""
if trial:
    chosen = chosen.replace("if: arena != 0 && arena\\waiting_lost != 0\n", "if: arena != 0 && (arena\\waiting_lost != 0 || c.getenv(\"LMX_DIRECT\") != 0)\n")
text = text[:at] + direct + apart + chosen + text[end:]
store("builder.lm2", text, nl)

# 4. the stub reads the kernel part in pieces of whole root items, at least 256 KiB each
pieces = """                    # ONE TEXT AT A TIME: pieces of whole root items, at least 256 KiB each; the builder holds one of them
                    size_t: taken := 0U, piece := 0U, least := 262144U
"""
if trial:
    pieces += """                    if: c.getenv("LMX_WHOLE") != 0
                        least := split
"""
pieces += """                    while: taken < split && taken < least
                        taken := Splice\\text_count_start_to_size_t_item\\item(text split taken)
                    kernel :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text taken @refusal)
                    first_cells :size_t 0U
                    if: kernel != 0
                        first_cells := length(kernel)
                    ONCE
                    while: kernel != 0 && taken < split
                        piece := taken
                        while: piece < split && piece - taken < least
                            piece := Splice\\text_count_start_to_size_t_item\\item(text split piece)
                        more_settled :size_t 0U
                        if: Builder\\arena_root_bytes_count_refusal\\continued(arena kernel text + taken piece - taken @refusal @more_settled) != 0
                            kernel := 0
                        taken := piece
                    # the cells that wait, once: every cell of the root stands, and the names of the pieces after the first are the brought ones
                    if: arena\\owing_held != 0
                        arena\\owing_held := 0
                        if: kernel != 0 && arena\\waiting_lost = 0
                            late :size_t 0U
                            arena\\owing_from := first_cells
                            if: Builder\\arena_root_from\\owing(arena kernel length(kernel) @late) != 0
                                kernel := 0
                            arena\\owing_from := 0U
"""
held = """if: kernel != 0 && taken < split
                        arena\\owing_held := 1""" if once else "# looked at after every piece (--per-piece)"
pieces = pieces.replace("ONCE", held)
mend("stub.lm2", [("""                    kernel :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text split @refusal)
""", pieces)])
print("applied: every text is built apart, one at a time" + (" (trial switches LMX_DIRECT, LMX_WHOLE)" if trial else ""))
