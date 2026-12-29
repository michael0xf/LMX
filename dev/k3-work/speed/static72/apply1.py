# 72.2, step 1 (speed, 29 December, over 233M): the ONE place that gives the base of a place of the built graph, and the position of an address (chunk ordinal and
# offset), in arena.lm2. Nothing calls them yet. apply1.py KERNEL_FOLDER
import sys
p = sys.argv[1] + "/arena.lm2"
s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
a = """        address_start_bytes_storage:
"""
assert s.count(a) == 1
s = s.replace(a, """        arena_address_position:
            arena :@KernelArena
            address :@byte
            offset :@size_t
            return: int
            # the offset of address from the first byte of the graph's chunk (sonnet, one chunk: arena\\graph_base): the same for the same text built by the same kernel.
            # 0 written, 1 where there is no such chunk or address lies before it
            find:
                if: arena\\graph_base = 0 || (cast: (uintptr_t) address) < (cast: (uintptr_t) arena\\graph_base)
                    return: 1
                offset@ := (cast: (size_t) ((cast: (uintptr_t) address) - (cast: (uintptr_t) arena\\graph_base)))
                return: 0
        ---
        arena_size_t_to_ref_byte:
            arena :@KernelArena
            ordinal :size_t
            return: @byte
            # THE ONE PLACE that gives the base of a place of the built graph (72.2): the first byte of the graph's chunk, which the arena holds where the graph was built
            # (sonnet, apply_one_chunk.py: arena\\graph_base); 0 where the graph lies in no one chunk. The ordinal is not needed any more
            base:
                return: arena\\graph_base
        ---
""" + a)
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
