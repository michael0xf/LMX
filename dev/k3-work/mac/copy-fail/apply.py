"""No foreign block begins or ends where a chunk of an arena does (mac, 29 December, for 232/233; mac-opus, COPY FAILED on macOS).

An arena tells whether an address is its own by its chunks, and for a value it asks about the word BEFORE the address
(`owns_value`: the TYPE word). So the address one past the last byte of a chunk is taken for the arena's own, though nothing of the
arena stands there. Where the system lays another block right after the chunk, the address of that block is claimed by the arena:
a program keeps such a pointer (memory of `calloc`, say) in its graph, the copier takes it for a value it has not copied and refuses
the copy without a word. Seen on macOS with chunks of 16 MB from `malloc` (copy_measure.lm2 of coder, 230: one run of three); with
chunks from `mmap` (232) the blocks lie side by side on Linux too.

The mend: the bytes of a chunk have a spare room of `Arena\\chunks\\spare` bytes on each side, inside what is asked of the system, so
the address one past the capacity and the one where the bytes begin are no other block's. A chunk of the system's size is still asked
as 64 KiB exactly and holds 32 bytes less (mac-opus: no second page); collection.lm2 knows such a chunk by that capacity. The spare at
the start is for `owns_address`, which the copier asks too: a block that ENDS where a chunk begins gives its one-past address away. It
goes over 232 (dev/k3-work/opus/base232/232.patch).

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

folder = pathlib.Path(sys.argv[1])


def lay(name, swaps, indent=''):
    swaps = [tuple(''.join(indent + line if line.strip() else line for line in part.splitlines(True)) for part in swap) for swap in swaps]
    path = folder / name
    raw = path.read_bytes()
    text = raw.decode('utf-8').replace('\r\n', '\n')
    for old, new in swaps:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    path.write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw else text).encode('utf-8'))


lay('arena.lm2', [
    ('''    chunks:
        system :size_t 65536U
    ---
''', '''    chunks:
        system :size_t 65536U
        # the room left empty before and after the bytes of a chunk, inside what the system gives: the address one past a chunk, and the one where its bytes
        # begin, are no other block's (a value is asked by the word before its address, so without it the arena claims the block that lies right after the chunk)
        spare :size_t 16U
    ---
'''),
    ('''            if: capacity >= Arena\\chunks\\system
                return: (cast: (@byte) Platform\\pages_bytes\\take(capacity))
            return: Memory\\bytes\\allocate(capacity)
''', '''            asked :size_t capacity + 2U * Arena\\chunks\\spare
            made :@byte 0
            if: asked >= Arena\\chunks\\system
                made := (cast: (@byte) Platform\\pages_bytes\\take(asked))
            else:
                made := Memory\\bytes\\allocate(asked)
            if: made = 0
                return: 0
            return: made + Arena\\chunks\\spare
'''),
    ('''            if: capacity >= Arena\\chunks\\system
                return: Platform\\pages_address_bytes\\give((cast: (@) bytes) capacity)
            Memory\\address\\free(bytes)
            return: 0
''', '''            asked :size_t capacity + 2U * Arena\\chunks\\spare
            taken :@byte bytes - Arena\\chunks\\spare
            if: asked >= Arena\\chunks\\system
                return: Platform\\pages_address_bytes\\give((cast: (@) taken) asked)
            Memory\\address\\free(taken)
            return: 0
'''),
    ('''                if: (arena\\first != 0 || arena\\eternal_first != 0) && capacity < Arena\\chunks\\system
                    capacity := Arena\\chunks\\system
''', '''                # the system is asked for a chunk of exactly its own size: the two spare rooms stand inside it
                if: capacity = Arena\\chunks\\system || ((arena\\first != 0 || arena\\eternal_first != 0) && capacity < Arena\\chunks\\system)
                    capacity := Arena\\chunks\\system - 2U * Arena\\chunks\\spare
'''),
], indent='    ')
lay('collection.lm2', [
    ('arena\\scratch\\first\\capacity >= Arena\\chunks\\system)', 'arena\\scratch\\first\\capacity >= Arena\\chunks\\system - 2U * Arena\\chunks\\spare)'),
])
