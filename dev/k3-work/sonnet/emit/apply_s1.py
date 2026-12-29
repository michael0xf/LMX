#!/usr/bin/env python3
# Slice S1 of the builder written anew (dev/k3-actors/fable/BUILDER-AS-ACTOR-20261228.md) over refs/opus/graph5: the one method that reads a text builds in an arena of
# the builder, and the Emit (kernel/emit.lm2, beside this file) makes the finished graph once in the caller's arena. Usage: apply_s1.py TREE
import pathlib
import shutil
import sys

tree = pathlib.Path(sys.argv[1])
here = pathlib.Path(__file__).resolve().parent
kernel = tree / "lmx-dev/kernel-3/kernel"


def mend(path, pairs):
    data = path.read_bytes()
    nl = "\r\n" if b"\r\n" in data else "\n"
    text = data.decode("utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (path.name, text.count(old), old)
        text = text.replace(old, new)
    path.write_bytes(text.replace("\n", nl).encode("utf-8"))


assert not (kernel / "emit.lm2").exists(), "emit.lm2 is there already"
shutil.copyfile(here / "kernel/emit.lm2", kernel / "emit.lm2")

mend(kernel / "layout.lm2", [("""        KernelArena:
""", """        # the working data of one Emit (kernel/emit.lm2): the records met, in their order, the record made for each, the spellings with their string and the one free atom of
        # each, and the Structures open in the walk
        KernelEmit:
            from :@KernelArena, to :@KernelArena
            map :@AddressTableFields
            made :@@
            names :@@
            table :@KernelLmx
            made_room :size_t
            spellings :@AddressTableFields
            texts :@@, atoms :@@
            spellings_room :size_t
            open :@@
            next :@size_t
            open_count :size_t, open_room :size_t
            failed :int
            behind :@KernelLmx
            first :size_t
        KernelArena:
""")])

mend(kernel / "l1_graph.lm2", [("""                document :@P0Document Reader\\arena_source_count\\read(arena bytes count)
                if: document = 0
                    return: 0
                if: document\\code != 0
                    refusal@ := document
                    return: 0
                graph :@KernelLmx document\\root
                Document\\document\\close(document)
                if: graph = 0 || Builder\\arena_root\\graph(arena graph) != 0
                    return: 0
                return: graph
""", """                # THE BUILDER'S OWN ARENA: the Reader and the Builder work there, and the graph they leave is made once in `arena` by the Emit (BUILDER-AS-ACTOR, S1)
                builder :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena) arena\\chunk_size)
                if: builder = 0
                    return: 0
                builder\\system_end := arena\\system_end
                builder\\kernel_end := arena\\kernel_end
                # the builder's table of names is made once, by the length of the text: a growth would leave every former Array behind in its arena
                if: Names\\arena_names_reserve\\address_table(builder count / 8U) != 0
                    Arena\\arena\\release(builder)
                    return: 0
                document :@P0Document Reader\\arena_source_count\\read(builder bytes count)
                if: document = 0
                    Arena\\arena\\release(builder)
                    return: 0
                if: document\\code != 0
                    # the words of a refusal lie in the document's own memory, and nobody reads a tree of a refused text: the builder's arena goes at once
                    document\\arena := arena
                    document\\root := 0
                    refusal@ := document
                    Arena\\arena\\release(builder)
                    return: 0
                graph :@KernelLmx document\\root
                Document\\document\\close(document)
                made :@KernelLmx 0
                if: graph != 0 && Builder\\arena_root\\graph(builder graph) = 0
                    made := Emit\\from_to_root_to_ref_lmx\\graph(builder arena graph)
                Arena\\arena\\release(builder)
                return: made
""")])

# the owner's table is asked for by the Emit, by the number of the names: the reserves by the length of the text go
mend(kernel / "stub.lm2", [("""                    # the address table made at once at the size the whole text asks for (helper's kernel/names.lm2 arena_names_reserve): else it is widened again and again, and
                    # each widening puts every row again
                    Names\\arena_names_reserve\\address_table(arena count / 8U)
""", "")])
# the root that the stub makes of the kernel's cells is their parent, the literals' among them, as `continued` does for the cells it appends
mend(kernel / "stub.lm2", [("""                            if: Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                                child :@KernelLmx (cast: (@KernelLmx) cells[at])
""", """                            held :@KernelLmx Records\\value\\type_of((cast: (@byte) cells[at]))
                            if: held = Types\\arena_to_ref_lmx\\structure(arena) || held = Types\\arena_to_ref_lmx\\characters(arena)
                                child :@KernelLmx (cast: (@KernelLmx) cells[at])
""")])
mend(kernel / "tool.lm2", [("""                    # the text of the sources is known before it is read: the table of names is asked for room by it (a name for every six bytes and some air),
                    # and grows as before if that is short
                    Names\\arena_names_reserve\\address_table(arena (whole\\used - started) / 6U)
""", "")])

layout = tree / "tools/layout_src.sh"
if layout.exists() and b"graph builder emit fold" not in layout.read_bytes():
    mend(layout, [("graph builder fold", "graph builder emit fold")])
print("applied S1")
