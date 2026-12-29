# apply_conversions_actor.py TREE, over refs/opus/232L and apply_tables_three.py: each actor has its own table of conversions and of common TYPEs (dev/k3-work/coder/
# CONVERSIONS-PER-ACTOR-20261229.md, taken by opus 29 December): the copy is made at the first write, not at the making. A made actor shares the canonical tables until it or
# its maker writes; a maker with tables of its own gives the child a copy as they stand at the making. Letters and the joins of arenas carry no rows
import io, os, sys

tree = sys.argv[1]
root = os.path.join(tree, "lmx-dev", "kernel-3")
files = {}


def read(name):
    if name not in files:
        files[name] = io.open(os.path.join(root, name), "r", encoding="utf-8", newline="").read()
        assert "\r" not in files[name], name
    return files[name]


def swap(name, old, new, count=1):
    s = read(name)
    assert s.count(old) == count, (name, s.count(old), count, old[:120])
    files[name] = s.replace(old, new)


swap("kernel/row_table.lm2", r'''        journal_entry:
            journal :@KernelTableJournal
''', r'''        # A TABLE OF A ROOT, AN ACTOR'S OWN: a root cell that names the canonical arena's table is shared until the actor writes. A new cell of the arena holding a copy of the
        # rows (width cells a row, the rows are addresses of canonical descriptions); 0 where memory is short
        arena_cell_width_to_ref_ref:
            arena :@KernelArena
            cell :@@
            width :size_t
            return: @@
            copied:
                from :@KernelLmx (cast: (@KernelLmx) cell@)
                table :@KernelLmx RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 width RowTable\table_to_size_t\counted(from) + 8U)
                if: table = 0
                    return: 0
                if: from != 0 && RowTable\arena_table_width_donor_to_int\prepend(arena table width from) != 0
                    return: 0
                word :@ (cast: (@) table)
                return: (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena Types\arena_to_ref_lmx\pointer(arena) sizeof(@) sys.alignof(@) @word))
        ---
        # the cell to write through: the cell itself where the arena is canonical or has its own already, else a copy of its own. 0 where memory is short, or where a point of
        # return is open (a table made inside a trial would leave the root naming freed memory: no writing adds a row there)
        arena_cell_base_width_to_ref_ref:
            arena :@KernelArena
            cell :@@
            base :@@
            width :size_t
            return: @@
            owned:
                if: cell != base || Types\arena_to_ref_KernelArena\canonical(arena) = arena
                    return: cell
                if: arena\journal != 0
                    return: 0
                return: RowTable\arena_cell_width_to_ref_ref\copied(arena cell width)
        ---
        journal_entry:
            journal :@KernelTableJournal
''')

swap("kernel/conversion_table.lm2", r'''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\conversions)@)
                if: table = 0
                    table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 3U 16U)
''', r'''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(arena)
                base :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
                mine :@@ RowTable\arena_cell_base_width_to_ref_ref\owned(arena roots\conversions base\conversions 3U)
                if: mine = 0
                    return: 1
                roots\conversions := mine
                table :@KernelLmx (cast: (@KernelLmx) (roots\conversions)@)
                if: table = 0
                    table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 3U 16U)
''')

swap("kernel/conversion_table.lm2", r'''        arena_source_target_forbidden_to_int:
            arena :@KernelArena
''', r'''        # a new actor inherits its maker's tables as they stand at the making (semantics 24): a maker that still names the canonical ones gives nothing (0 bytes), else copies
        arena_child_to_int:
            arena :@KernelArena
            child :@KernelArena
            return: int
            inherited:
                canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(arena)
                base :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
                from :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                into :@KernelRootFields (cast: (@KernelRootFields) child\root\storage)
                if: from\conversions != base\conversions
                    made :@@ RowTable\arena_cell_width_to_ref_ref\copied(child from\conversions 3U)
                    if: made = 0
                        return: 1
                    into\conversions := made
                if: from\common_rows != base\common_rows
                    paired :@@ RowTable\arena_cell_width_to_ref_ref\copied(child from\common_rows 3U)
                    if: paired = 0
                        return: 1
                    into\common_rows := paired
                return: 0
        ---
        arena_source_target_forbidden_to_int:
            arena :@KernelArena
''')

swap("kernel/common_table.lm2", r'''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                if: table = 0
                    table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 3U 16U)
''', r'''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(arena)
                base :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
                mine :@@ RowTable\arena_cell_base_width_to_ref_ref\owned(arena roots\common_rows base\common_rows 3U)
                if: mine = 0
                    return: 1
                roots\common_rows := mine
                table :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                if: table = 0
                    table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 3U 16U)
''')

# the two ways an actor is made
swap("kernel/thread.lm2", r'''                graph :@KernelLmx GraphTransfer\source_destination_graph_eternal_roots\copy_free(arena own structure 0)
                if: graph = 0
''', r'''                graph :@KernelLmx GraphTransfer\source_destination_graph_eternal_roots\copy_free(arena own structure 0)
                if: graph = 0 || ConversionTable\arena_child_to_int\inherited(arena own) != 0
''')
swap("kernel/child.lm2", r'''                if: copied != 0
                    child := Thread\arena_graph_limit_view\create(child_arena copied limit source_arena)
''', r'''                if: copied != 0
                    child := Thread\arena_graph_limit_view\create(child_arena copied limit source_arena)
                if: child != 0 && ConversionTable\arena_child_to_int\inherited(source_arena child_arena) != 0
                    child := 0
''')

# the judge: a kernel test
files["tests/conversions_actor.lm2"] = r'''include: "<stddef.h>"
include: "<stdio.h>"

# Each actor has its own table of conversions (semantics 24; dev/k3-work/coder/CONVERSIONS-PER-ACTOR-20261229.md): an actor shares the canonical table until it writes, a
# row it adds is seen by it and by a child made after, not by others; its maker's later rows are not seen by the child. Exit 0, else the number of the first check that fails
ConversionsActor:
    import: @layout
    return: int
    run:
        canonical :@KernelArena Arena\chunk_size\create(4096U)
        if: canonical = 0 || Types\arena_to_int\start(canonical) != 0
            return: 2
        first :@KernelArena Message\canonical_chunk_size\open(canonical 4096U)
        second :@KernelArena Message\canonical_chunk_size\open(canonical 4096U)
        child :@KernelArena Message\canonical_chunk_size\open(canonical 4096U)
        if: first = 0 || second = 0 || child = 0
            return: 3
        from :@KernelLmx Types\arena_spelled_description\get(first "double")
        to :@KernelLmx Types\arena_spelled_description\get(first "int")
        other :@KernelLmx Types\arena_spelled_description\get(first "long")
        if: from = 0 || to = 0 || other = 0
            return: 4
        base :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
        standard :size_t RowTable\table_to_size_t\counted((cast: (@KernelLmx) (base\conversions)@))
        mine :@KernelRootFields (cast: (@KernelRootFields) first\root\storage)
        # nothing added: the root names the canonical table itself
        if: mine\conversions != base\conversions
            return: 5
        if: ConversionTable\row\find(first from to) >= 0L
            return: 6
        if: ConversionTable\add\forbidden(first "double" "int") != 0
            return: 7
        if: ConversionTable\row\find(first from to) < 0L || mine\conversions = base\conversions
            return: 8
        if: ConversionTable\row\find(second from to) >= 0L || ConversionTable\row\find(canonical from to) >= 0L
            return: 9
        if: RowTable\table_to_size_t\counted((cast: (@KernelLmx) (base\conversions)@)) != standard
            return: 10
        if: RowTable\table_to_size_t\counted((cast: (@KernelLmx) (mine\conversions)@)) != standard + 1U
            return: 11
        # a child made now sees it; the maker's later row it does not see
        if: ConversionTable\arena_child_to_int\inherited(first child) != 0
            return: 12
        if: ConversionTable\row\find(child from to) < 0L
            return: 13
        if: ConversionTable\add\forbidden(first "double" "long") != 0
            return: 14
        if: ConversionTable\row\find(first from other) < 0L || ConversionTable\row\find(child from other) >= 0L
            return: 15
        # a maker that added nothing gives nothing
        theirs :@KernelRootFields (cast: (@KernelRootFields) second\root\storage)
        if: ConversionTable\arena_child_to_int\inherited(second second) != 0 || theirs\conversions != base\conversions || theirs\common_rows != base\common_rows
            return: 16
        # the child leaves: the maker's table is whole
        if: Ownership\arena\release(child) != 0
            return: 17
        if: ConversionTable\row\find(first from to) < 0L || RowTable\table_to_size_t\counted((cast: (@KernelLmx) (mine\conversions)@)) != standard + 2U
            return: 18
        # a row of the common TYPEs goes by the same way
        if: CommonTable\add\row(second "double" "int" "long") != 0 || theirs\common_rows = base\common_rows
            return: 19
        if: CommonTable\arena_left_right_to_ref_lmx\find(second from to) = 0 || CommonTable\arena_left_right_to_ref_lmx\find(first from to) != 0
            return: 20
        Platform\text\line("kernel conversions of an actor: PASS")
        return: 0
end: ConversionsActor
'''

table = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
rows = io.open(table, "r", encoding="utf-8", newline="").read()
line = "conversions_actor\tconversions_actor.lm2\tConversionsActor\\run\t0\tan actor's own table of conversions: copied at its first write, seen by a child made after, by no other\n"
assert "\r" not in rows and "\nconversions_actor\t" not in rows
io.open(table, "w", encoding="utf-8", newline="").write(rows + line)

for name, body in sorted(files.items()):
    io.open(os.path.join(root, name), "w", encoding="utf-8", newline="").write(body)
print("ok an actor's own tables of conversions: " + " ".join(sorted(files)))
