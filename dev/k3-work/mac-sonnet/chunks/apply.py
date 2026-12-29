# apply.py KERNELFOLDER: the chunks of an arena (mac-sonnet, 28 December; the rule #memory-limits of docs/DECISIONS.md, the form of fable_pc). Lies over the
# joined tree of 232 (dev/k3-work/mac-numbers/slices232/assemble.sh), after fifth's release/apply_release.py and giveback/apply_giveback.py where they are laid:
# every place that frees a chunk's bytes is given the one pair (Arena\chunk_bytes\take, Arena\chunk_bytes_capacity\give).
#  1. No doubling: an arena's first chunk has the arena's own size, every following one is of 64 KiB (or the arena's size where that is more). A request larger
#     than the arena's own size has a chunk of its own, as before (so fifth's release gives it back at once).
#  2. The bytes of a chunk of 64 KiB or more are taken from the system (mmap, VirtualAlloc) and given back to it; smaller ones are the C library's.
#  3. The page index keys 64 KiB, not 4 KiB, and the readers that walked the chains ask it for the current Thread's own arena.
#  4. A collection gives its scratch arena back where it grew past one small chunk.
#  5. The copier asks its own arena, then the canonical one, then the ancestors, the owner's address first.
import pathlib, re, subprocess, sys

K = pathlib.Path(sys.argv[1])


def swap(name, old, new, times=1):
    p = K / name
    s = p.read_bytes().decode('utf-8')
    if s.count(old) != times:
        sys.exit('%s: %d places, %d expected: %r' % (name, s.count(old), times, old[:90]))
    p.write_bytes(s.replace(old, new).encode('utf-8'))


# pages of the system
for branch in ('    mac:\n        include: "<dirent.h>"\n', '    default:\n        include: "<dirent.h>"\n'):
    swap('platform.lm2', branch, branch + '        include: "<sys/mman.h>"\n')
swap('platform.lm2', '        thread_stack:\n            bytes :size_t 8388608U\n', '''        # pages taken from the system and given back to it: the bytes of a chunk of an arena of 64 KiB or more (kernel/arena.lm2). 0 where the system has none
        os:
            win:
                pages_bytes:
                    bytes :size_t
                    return: @
                    take:
                        return: c.VirtualAlloc(0 bytes c.MEM_RESERVE | c.MEM_COMMIT c.PAGE_READWRITE)
                pages_address_bytes:
                    address :@
                    bytes :size_t
                    return: int
                    give:
                        if: c.VirtualFree(address 0U c.MEM_RELEASE) = 0
                            return: 1
                        return: 0
            default:
                pages_bytes:
                    bytes :size_t
                    return: @
                    take:
                        made :@ c.mmap(0 bytes c.PROT_READ | c.PROT_WRITE c.MAP_PRIVATE | c.MAP_ANON -1 0)
                        if: made = c.MAP_FAILED
                            return: 0
                        return: made
                pages_address_bytes:
                    address :@
                    bytes :size_t
                    return: int
                    give:
                        return: c.munmap(address bytes)
        thread_stack:
            bytes :size_t 8388608U
''')

# the sizes and the source
swap('arena.lm2', '''        # the most a chunk grows to by doubling: a chain of a few hundred MiB, as a translation holds, then has some dozens of chunks; what stands unused at the end of
        # the last one is less than this
        growth:
            cap :size_t 16777216U
        ---
''', '''        # the size of every chunk after an arena's first, and the size from which a chunk's bytes are the system's and not the C library's (fable_pc, 28 December:
        # beyond its live data a process keeps one chunk an arena, and what is freed does not stay with it)
        chunks:
            system :size_t 65536U
        ---
        chunk_bytes:
            capacity :size_t
            return: @byte
            take:
                if: capacity >= Arena\\chunks\\system
                    return: (cast: (@byte) Platform\\pages_bytes\\take(capacity))
                return: Memory\\bytes\\allocate(capacity)
        ---
        chunk_bytes_capacity:
            bytes :@byte
            capacity :size_t
            return: int
            give:
                if: bytes = 0
                    return: 0
                if: capacity >= Arena\\chunks\\system
                    return: Platform\\pages_address_bytes\\give((cast: (@) bytes) capacity)
                Memory\\address\\free(bytes)
                return: 0
        ---
''')
p = K / 'arena.lm2'
s = p.read_bytes().decode('utf-8')
a = s.index('                # each next ordinary chunk holds twice what the last ordinary one does')
b = s.index('                if: capacity < count + extra\n', a)
s = s[:a] + '''                # a Thread or a Message of little data takes its own size once; an arena that grows by itself then takes equal chunks
                # WHAT IS LARGE stays as it was (more than the arena's own size): such a chunk is its object's alone and goes back with it (release of fifth)
                capacity :size_t arena\\chunk_size
                if: large != 0
                    capacity := count + extra
                else:
                    if: (arena\\first != 0 || arena\\eternal_first != 0) && capacity < Arena\\chunks\\system
                        capacity := Arena\\chunks\\system
''' + s[b:]
p.write_bytes(s.encode('utf-8'))
swap('arena.lm2', '''                bytes :@byte Memory\\bytes\\allocate(capacity)
''', '''                bytes :@byte Arena\\chunk_bytes\\take(capacity)
''')
swap('arena.lm2', '''                    Memory\\address\\free(bytes)
                    Memory\\address\\free(chunk)
                    return: 0
                if: large = 0
                    arena\\grown := capacity
''', '''                    Arena\\chunk_bytes_capacity\\give(bytes capacity)
                    Memory\\address\\free(chunk)
                    return: 0
''')
swap('arena.lm2', '                arena\\grown := 0U\n', '')
# one pair: every place that gives a chunk's bytes back gives them by their size. A holder is found by its TYPE, not by its name: `chunk`, `early`, whatever a
# later change calls it
given = 0
for p in sorted(K.glob('*.lm2')):
    text = p.read_bytes().decode('utf-8')
    names = set(re.findall(r'\b([A-Za-z_]\w*) :@KernelChunk\b', text))
    for line in re.findall(r'@KernelChunk:([^\n]*)', text):
        names.update(re.findall(r'\b([A-Za-z_]\w*) :=', line))
    found = 0
    for n in sorted(names):
        old = 'Memory\\address\\free(%s\\bytes)' % n
        found += text.count(old)
        text = text.replace(old, 'Arena\\chunk_bytes_capacity\\give(%s\\bytes %s\\capacity)' % (n, n))
    if found:
        p.write_bytes(text.encode('utf-8'))
        given += found
if given < 5:
    sys.exit('the bytes of a chunk are freed in %d places, 5 or more expected' % given)
print('chunk bytes given back by their size at %d places' % given)

# the page index keys 64 KiB
swap('arena.lm2', '(((start + chunk\\capacity) >> 12U) - (start >> 12U))', '(((start + chunk\\capacity) >> 16U) - (start >> 16U))')
swap('arena.lm2', '# the 4 KiB pages that its bytes and their end cover', '# the 64 KiB granules that its bytes and their end cover')
swap('arena.lm2', 'start := (cast: (uintptr_t) chunk\\bytes), page := start >> 12U', 'start := (cast: (uintptr_t) chunk\\bytes), page := start >> 16U')
swap('arena.lm2', 'while: page <= (start + chunk\\capacity) >> 12U', 'while: page <= (start + chunk\\capacity) >> 16U')
swap('arena.lm2', 'at := (cast: (uintptr_t) address), page := at >> 12U', 'at := (cast: (uintptr_t) address), page := at >> 16U')

# the readers that walked the chains
swap('arena.lm2', '''        arena_address_count:
            arena :@KernelArena
            address :@byte
            count :size_t
            return: int
            owns:
                # asked by any reader: a walk of both chains
                if: arena = 0 || address = 0
                    return: 0
                if: Arena\\head_address_count_to_ref_KernelChunk\\find(Memory\\cell\\acquire(@(arena\\first)) address count) != 0
                    return: 1
                return: (cast: (int) (Arena\\head_address_count_to_ref_KernelChunk\\find(Memory\\cell\\acquire(@(arena\\eternal_first)) address count) != 0))
''', '''        arena_address_count_to_ref_KernelChunk_any:
            arena :@KernelArena
            address :@byte
            count :size_t
            return: @KernelChunk
            find:
                # the arena of the current Thread answers by its page index; any other one is walked by its chains
                if: arena = 0 || address = 0
                    return: 0
                current :@KernelLmx Thread\\ref_lmx\\current()
                if: current != 0 && Thread\\item_to_ref_KernelArena\\arena(current) = arena
                    return: Arena\\arena_address_count_to_ref_KernelChunk\\probe(arena address count)
                chunk :@KernelChunk Arena\\head_address_count_to_ref_KernelChunk\\find(Memory\\cell\\acquire(@(arena\\first)) address count)
                if: chunk = 0
                    chunk := Arena\\head_address_count_to_ref_KernelChunk\\find(Memory\\cell\\acquire(@(arena\\eternal_first)) address count)
                return: chunk
        ---
        arena_address_count:
            arena :@KernelArena
            address :@byte
            count :size_t
            return: int
            owns:
                return: (cast: (int) (Arena\\arena_address_count_to_ref_KernelChunk_any\\find(arena address count) != 0))
''')
swap('arena.lm2', '''                chunk :@KernelChunk
                chunk := Arena\\head_address_count_to_ref_KernelChunk\\find(Memory\\cell\\acquire(@(arena\\first)) address 0U)
                if: chunk = 0
                    chunk := Arena\\head_address_count_to_ref_KernelChunk\\find(Memory\\cell\\acquire(@(arena\\eternal_first)) address 0U)
                if: chunk = 0
''', '''                chunk :@KernelChunk
                chunk := Arena\\arena_address_count_to_ref_KernelChunk_any\\find(arena address 0U)
                if: chunk = 0
''')

# a collection's scratch goes back where it grew
swap('collection.lm2', '''                if: result = 0
                    arena\\collected := arena\\allocated + 1U
                return: result
''', '''                if: result = 0
                    arena\\collected := arena\\allocated + 1U
                # what a collection took for itself beyond one small chunk goes back with it: beyond its live data an arena keeps no room
                if: arena\\scratch != 0 && (arena\\scratch\\first != arena\\scratch\\last || arena\\scratch\\first\\capacity >= Arena\\chunks\\system)
                    Arena\\pages\\release(arena\\scratch\\pages)
                    Arena\\chunk\\release(arena\\scratch\\first)
                    Arena\\chunk\\release(arena\\scratch\\eternal_first)
                    Memory\\address\\free(arena\\scratch)
                    arena\\scratch := 0
                return: result
''')

# the copier's order of looking
p = K / 'graph_transfer.lm2'
s = p.read_bytes().decode('utf-8')
canonical = '''                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: Arena\\arena_address\\owns_address(canonical address) != 0 || Arena\\arena_address\\owns_value(canonical address) != 0
                    return: canonical
'''
if s.count(canonical) != 1:
    sys.exit('graph_transfer.lm2: the canonical look: %d places' % s.count(canonical))
s = s.replace(canonical, '')
at = '''                    return: arena
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
'''
if s.count(at) != 1:
    sys.exit('graph_transfer.lm2: the own look: %d places' % s.count(at))
s = s.replace(at, '                    return: arena\n' + canonical + '                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)\n')
old = 'if: Arena\\arena_address\\owns_address(current address) != 0 || Arena\\arena_address\\owns_value(current address) != 0 || address = (ancestor\\owner)@'
if s.count(old) != 1:
    sys.exit('graph_transfer.lm2: the ancestor look: %d places' % s.count(old))
s = s.replace(old, 'if: address = (ancestor\\owner)@ || Arena\\arena_address\\owns_address(current address) != 0 || Arena\\arena_address\\owns_value(current address) != 0')
p.write_bytes(s.encode('utf-8'))

# the field of the doubling goes
p = K / 'layout.lm2'
s = p.read_bytes().decode('utf-8')
a = s.index('            # the capacity of the last chunk of the arena\'s own size that was taken from the heap, 0 before the first')
b = s.index('            grown :size_t\n', a) + len('            grown :size_t\n')
p.write_bytes((s[:a] + s[b:]).encode('utf-8'))
# tests/interpreter_turns_hold: the first measure of the bytes a Thread holds was taken at its third turn. With equal chunks the steady state comes once the
# first chunk of 64 KiB has been filled and given back (the sixth turn here, 8040 bytes a turn); from there to the 400th turn the number does not move
test = K.parent / 'tests' / 'interpreter_turns_hold.lm2'
if test.exists():
    text = test.read_bytes().decode('utf-8')
    old_measure = '            if: n = 3\n                after_three := '
    said = "            # the first measure is taken after the third turn on every machine: a block may be filled to the brim by the first turns\n"
    if text.count(old_measure) != 1 or text.count(said) != 1:
        sys.exit('interpreter_turns_hold.lm2: the first measure is not where it was')
    text = text.replace(said, "            # the first measure is taken after the tenth turn: by then an arena's first chunk of 64 KiB has been filled and given back, and no turn adds to what is held\n")
    test.write_bytes(text.replace(old_measure, '            if: n = 10\n                after_three := ').encode('utf-8'))
    print('tests/interpreter_turns_hold: the first measure at turn 10')
# tests/running asked a collected child's scratch to stay grown: the rule is written by its meaning in a script beside this one (it also goes alone over a tree
# where the chunks are laid already)
if (K.parent / 'tests' / 'running.lm2').exists():
    subprocess.run([sys.executable, '-I', str(pathlib.Path(__file__).with_name('apply_running.py')), str(K)], check=True)
print('chunks: equal, from the system at 64 KiB, the index by granule, lookups by it, the scratch given back, the copier looks canonical before the ancestors')
