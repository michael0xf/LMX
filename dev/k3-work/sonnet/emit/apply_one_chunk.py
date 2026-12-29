#!/usr/bin/env python3
# apply_one_chunk.py TREE (over refs/opus/233M): the kernel's graph at the start stands in ONE chunk of the sealed chain (GRAPH-ONE-CHUNK.md, the first part: no
# builder change). Before the pieces of the kernel are read, one chunk of an upper bound of the graph is linked at the end of the running chain and takes every
# record of the arena's own size; after them its unused tail goes back to the system, the entries of owned storage moved down. Too small a bound only means more
# chunks. An object larger than a chunk of the arena (the storage of a grown table) keeps a chunk of its own, as before: inside the reserve the former storage of
# a table could not go back when the table grows (+16 MiB at rest, measured).
import pathlib
import sys

tree = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel"


def change(name, pairs):
    path = tree / name
    raw = path.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert text.count(old) == count, (name, old[:70], text.count(old))
        text = text.replace(old, new)
    path.write_bytes(text.replace("\n", newline).encode("utf-8"))


change("layout.lm2", [(
    "            first :@KernelChunk, last :@KernelChunk, eternal_first :@KernelChunk, eternal_last :@KernelChunk\n",
    "            first :@KernelChunk, last :@KernelChunk, eternal_first :@KernelChunk, eternal_last :@KernelChunk\n"
    "            # the bytes of the chunk that holds the kernel's graph, the base of its places (0: none), set once where the graph is built\n"
    "            graph_base :@byte\n",
    1,
)])

change("arena.lm2", [
    ("                arena\\eternal_last := 0\n", "                arena\\eternal_last := 0\n                arena\\graph_base := 0\n", 2),
    (
        """        ---
        arena_count_alignment_owner_behind:
""",
        """        ---
        arena_bytes_to_int:
            arena :@KernelArena
            bytes :size_t
            return: int
            # one open chunk of at least bytes at the end of the chain that allocations go to now: what is built next stands in it. 0, or 1 where memory is short
            reserve:
                if: arena = 0 || bytes < Arena\\chunks\\system
                    return: 1
                chunk :@KernelChunk Memory\\count_size\\allocate(1U sizeof(KernelChunk))
                if: chunk = 0
                    return: 1
                made :@byte Arena\\chunk_bytes\\take(bytes)
                if: made = 0
                    Memory\\address\\free(chunk)
                    return: 1
                chunk\\next := 0
                chunk\\capacity := bytes
                chunk\\used := 0U
                chunk\\bytes := made
                chunk\\sealed := (cast: (int) (arena\\run != 0))
                chunk\\own := 0
                chunk\\owned := 0U
                tail :@KernelChunk arena\\last
                if: arena\\run != 0
                    tail := arena\\eternal_last
                if: tail != 0
                    chunk\\next := tail\\next
                    Memory\\cell_value\\release(@(tail\\next) chunk)
                else:
                    if: arena\\run != 0
                        Memory\\cell_value\\release(@(arena\\eternal_first) chunk)
                    else:
                        Memory\\cell_value\\release(@(arena\\first) chunk)
                if: arena\\run != 0
                    arena\\eternal_last := chunk
                else:
                    arena\\last := chunk
                if: arena\\pages != 0
                    Arena\\arena_chunk\\add(arena chunk)
                return: 0
        ---
        arena_count_alignment_owner_behind:
""",
        1,
    ),
    (
        """        arena:
            arena :@KernelArena
            return: int
            release:
""",
        """        arena:
            arena :@KernelArena
            return: int
            # give back to the system what the open chunk of the running chain does not use: its entries of owned storage move down behind its used bytes
            trim:
                if: arena = 0
                    return: 0
                tail :@KernelChunk arena\\last
                if: arena\\run != 0
                    tail := arena\\eternal_last
                if: tail = 0 || tail\\own != 0 || tail\\bytes = 0
                    return: 0
                spare :size_t Arena\\chunks\\spare
                asked :size_t tail\\capacity + 2U * spare
                if: asked < Arena\\chunks\\system
                    return: 0
                entries :size_t tail\\owned
                needed :size_t tail\\used + entries * sizeof(KernelOwned) + 2U * sizeof(@) + 2U * spare
                # whole units of the system's size for pages, which is a multiple of the page of every host
                keep :size_t (needed + Arena\\chunks\\system - 1U) / Arena\\chunks\\system * Arena\\chunks\\system
                if: keep >= asked
                    return: 0
                capacity :size_t keep - 2U * spare
                if: entries != 0U
                    from :@KernelOwned (Arena\\chunk_to_ref_KernelOwned\\end(tail) - entries)
                    into :@KernelOwned ((cast: (@KernelOwned) (tail\\bytes + (capacity - capacity % sizeof(@)))) - entries)
                    at :size_t 0U
                    # the new place lies below the old one: upward copying keeps every entry
                    while: at < entries
                        into[at]\\start := from[at]\\start
                        into[at]\\bytes := from[at]\\bytes
                        into[at]\\owner := from[at]\\owner
                        at := at + 1U
                tail\\capacity := capacity
                made :@byte tail\\bytes - spare
                if: Platform\\pages_address_bytes\\trim((cast: (@) (made + keep)) asked - keep) != 0
                    return: 1
                if: arena\\pages != 0
                    Arena\\arena_to_ref_KernelPages\\index(arena)
                return: 0
            release:
""",
        1,
    ),
])

change("platform.lm2", [
    (
        """                    give:
                        if: c.VirtualFree(address 0U c.MEM_RELEASE) = 0
                            return: 1
                        return: 0
""",
        """                    give:
                        if: c.VirtualFree(address 0U c.MEM_RELEASE) = 0
                            return: 1
                        return: 0
                    # the tail of a region taken as pages: the memory goes back, the reservation stays until the region is given
                    trim:
                        if: c.VirtualFree(address bytes c.MEM_DECOMMIT) = 0
                            return: 1
                        return: 0
""",
        1,
    ),
    (
        """                    give:
                        return: c.munmap(address bytes)
""",
        """                    give:
                        return: c.munmap(address bytes)
                    trim:
                        return: c.munmap(address bytes)
""",
        1,
    ),
])

change("stub.lm2", [
    (
        """                if: sealing != 0
                    roots :@KernelRootFields""",
        """                if: sealing != 0
                    # the kernel's graph in one chunk, and what is made beside it in this run (the tables of names, the native rows): an upper bound by the
                    # text's length, taken before anything is allocated in the run, its unused tail given back below (a short bound means more chunks)
                    reserved :int Arena\\arena_bytes_to_int\\reserve(arena 8U * split + Arena\\chunks\\system)
                    if: reserved = 0
                        arena\\graph_base := arena\\eternal_last\\bytes
                    roots :@KernelRootFields""",
        1,
    ),
    (
        """                    Retention\\arena_to_int\\close(arena)
""",
        """                    if: reserved = 0
                        Arena\\arena\\trim(arena)
                    Retention\\arena_to_int\\close(arena)
""",
        1,
    ),
])

print("applied one_chunk: the kernel's graph stands in one chunk, the unused tail given back")
