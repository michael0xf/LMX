#!/usr/bin/env python3
# import-const (examples, 25 December 2026; over 211): a method reads by its bare name a constant that an `import:` of its group exposes (LMX_semantics,
# import: «When executed, `import` reads one or more explicit sources and exposes their root constant declarations»; 15.3.2, the book's program e115: «Use
# exposes `limit`»). The climb of a name, which found it nowhere, asks the sources of the imports for a declaration under `const:`; the place is written as
# a copied source's is, read in the node of the source. Usage: apply.py KERNELFOLDER
import pathlib, sys

where = pathlib.Path(sys.argv[1]) / "walk.lm2"
text = open(where, newline="").read()

def lay(old, new):
    global text
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)

lay("""            # the nearest holder above the method whose operators give the name
            found:
""", """            # a constant that an `import:` of the group, or of a group above it, exposes: how many sources hold the name under `const:`; into holds the declaration, state
            # copy_owner its Structure
            imported:
                arena :@KernelArena state\\arena
                top_of :@KernelLmx 0
                here :@KernelLmx state\\group
                while: here != 0 && here\\parent != 0
                    # the index of a level knows its `import` cells: no other cell of the level is read
                    level :@ScopeIndex Walk\\state_container_to_ref_index\\get(state here 1)
                    if: level = 0 || level\\import_count = 0U
                        here := here\\parent
                        continue
                    if: top_of = 0
                        top_of := state\\method
                        while: top_of != 0 && top_of\\parent != 0
                            top_of := top_of\\parent
                        if: top_of = 0
                            return: 0
                    cells :@@ (cast: (@@) here\\storage)
                    gave :int 0
                    chosen :@KernelLmx 0
                    which :size_t level\\import_count
                    while: which > 0U
                        which := which - 1U
                        # asked again each time: the index of a source may have taken the slot of this level's
                        level := Walk\\state_container_to_ref_index\\get(state here 1)
                        if: level = 0 || which >= level\\import_count
                            break
                        operands :@KernelLmx (cast: (@KernelLmx) cells[level\\import_cells[which]])
                        given :@@ (cast: (@@) operands\\storage)
                        k :size_t 0U
                        while: k < length(operands)
                            source_name :@KernelLmx 0
                            mark :@KernelLmx Names\\arena_slot\\lookup(arena given + k)
                            if: Printer\\arena_place\\field(arena given + k) = Printer\\field\\frame && mark != 0 && Printer\\arena_name_word\\equals(arena mark "@") != 0
                                written :@KernelLmx (cast: (@KernelLmx) given[k])
                                if: length(written) = 1U
                                    source_name := Names\\arena_slot\\lookup(arena (cast: (@@) written\\storage))
                                ---
                            else:
                                if: Printer\\arena_place\\field(arena given + k) = Printer\\field\\atom && mark != 0
                                    ats :size_t Builder\\word\\ats(mark)
                                    if: ats != 0U && ats < length(mark)
                                        source_name := Names\\arena_bytes_count\\intern(arena (cast: (@char) mark\\storage) + ats length(mark) - ats)
                                    ---
                                ---
                            k := k + 1U
                            if: source_name = 0
                                continue
                            # the root that an import names is one fact of the tree: the last one found is kept, as the reader of its Structures keeps it
                            source :@KernelLmx 0
                            if: state\\import_word = source_name && state\\import_owner != 0
                                source := state\\import_owner
                            else:
                                if: Walk\\state_container_name_to_int\\absent(state top_of source_name) != 0
                                    continue
                                slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top_of source_name)
                                if: slot_here = 0 || Printer\\arena_place\\field(arena slot_here) != Printer\\field\\frame
                                    continue
                                source := (cast: (@KernelLmx) slot_here@)
                                state\\import_word := source_name
                                state\\import_owner := source
                            if: source = chosen
                                continue
                            # one look into the source's own index of the names it declares: most names are in none, and nothing more is read
                            names :@ScopeIndex Walk\\state_container_to_ref_index\\get(state source 0)
                            if: names = 0
                                continue
                            entry :size_t names\\heads[((cast: (size_t) (cast: (uintptr_t) state\\wanted)) >> 4U) & (names\\buckets - 1U)]
                            while: entry != 0U && names\\keys[entry - 1U] != (cast: (@) state\\wanted)
                                entry := names\\next[entry - 1U]
                            if: entry = 0U
                                continue
                            probe :c.NameHit sys.c\\zero(c.NameHit)
                            probe\\level := 2
                            Walk\\state_container_limit_into_to_int\\scan(state source (cast: (size_t) -1) @probe)
                            if: probe\\hits != 1 || probe\\unknown != 0 || probe\\type = 0 || probe\\owner = 0 || probe\\owner = source
                                continue
                            block_word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) probe\\owner))
                            if: block_word = 0 || Printer\\arena_name_word\\equals(arena block_word "const") = 0
                                continue
                            into\\hits := 0
                            into\\unknown := 0
                            into\\level := 2
                            Walk\\state_container_limit_into_to_int\\scan(state source (cast: (size_t) -1) into)
                            chosen := source
                            # the block holds the record in the graph: its node is the one read
                            state\\copy_owner := probe\\owner
                            state\\copy_merge := 0
                            gave := gave + 1
                    if: gave != 0
                        return: gave
                    here := here\\parent
                return: 0
            # the nearest holder above the method whose operators give the name
            found:
""")

lay("""                        if: sourced = 1
                            ended := 3
                            break
""", """                        if: sourced = 1
                            ended := 3
                            break
                        exposed_by :int Walk\\state_copy_source_to_int\\imported(state into)
                        if: exposed_by > 1
                            return: 3
                        if: exposed_by = 1
                            ended := 3
                            break
""")
# the place of a constant that an import exposes stays in its `const:` block: the climb over modifier blocks stops at the node that state copy_owner names
for site in [at for at in __import__("re").finditer(r"owner :@KernelLmx met\\owner\n +while: owner != 0 && owner != state\\group && (?=owner\\parent != 0 && Modifiers)(?:.*\n){2}(?= +steps :size_t 0U)", text)][:1]:
    text = text[:site.start()] + site.group(0).replace("owner != state\\group && ", "owner != state\\group && owner != state\\copy_owner && ") + text[site.end():]
assert "owner != state\\copy_owner && owner\\parent" in text
open(where, "w", newline="").write(text)
