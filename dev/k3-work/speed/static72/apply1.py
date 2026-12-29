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
            ordinal :@size_t
            offset :@size_t
            return: int
            # where address lies in the chain of chunks: its chunk's ordinal from 1 and its offset from the chunk's first byte, the same for the same text built by the
            # same kernel (72.1: 2000 of 2000 records at equal ordinal and offset in two runs). 0 written, 1 where no chunk of the chain holds it
            find:
                at :uintptr_t (cast: (uintptr_t) address)
                number :size_t 1U
                chunk :@KernelChunk arena\\first
                while: chunk != 0
                    start :uintptr_t (cast: (uintptr_t) chunk\\bytes)
                    if: at >= start && at - start < (cast: (uintptr_t) chunk\\used)
                        ordinal@ := number
                        offset@ := (cast: (size_t) (at - start))
                        return: 0
                    number := number + 1U
                    chunk := chunk\\next
                return: 1
        ---
        arena_size_t_to_ref_byte:
            arena :@KernelArena
            ordinal :size_t
            return: @byte
            # THE ONE PLACE that gives the base of a place of the built graph (72.2): today the first byte of the chunk of that ordinal; when a graph lies in one chunk, its
            # first byte, whatever the ordinal. 0 where there is none
            base:
                number :size_t 1U
                chunk :@KernelChunk arena\\first
                while: chunk != 0 && number < ordinal
                    number := number + 1U
                    chunk := chunk\\next
                if: chunk = 0
                    return: 0
                return: chunk\\bytes
        ---
""" + a)
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
