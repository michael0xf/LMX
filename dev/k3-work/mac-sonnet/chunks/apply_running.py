# apply_running.py KERNELFOLDER: tests/running.lm2 after the chunk share (mac-sonnet, 29 December; opus: the rule is rewritten by its meaning). The test asked the
# scratch of a collected child to have GROWN and stay so (slot 25 greater): that was how a collection showed it had run. A collection now gives the scratch back
# (#memory-limits of docs/DECISIONS.md), so no number moves at all. The rule by meaning: the collection ran (the arena counts its collections); no number outside
# the child's sixteen moves; no number of the child's own arena grows; neither chain of its scratch keeps more than it held, or more than one small chunk.
import pathlib, sys

p = pathlib.Path(sys.argv[1]).parent / 'tests' / 'running.lm2'
s = p.read_bytes().decode('utf-8')


def one(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('running.lm2: %d places for %r' % (s.count(old), old[:80]))
    s = s.replace(old, new)


a = s.index("        # the child's data outgrows what its scratch held:")
b = s.index('        crowd :@KernelLmx', a)
s = s[:a] + """        # the child's data outgrows what its scratch holds, and the child is collected once. What no collection may do, over all eighty numbers: move a number
        # outside the child's sixteen; make a number of the child's own arena greater; leave a chain of its scratch holding more than it held and more than one
        # small chunk of 64 KiB (a collection gives back what it took: #memory-limits of docs/DECISIONS.md) - and the next collection step leaves every number
        # as it was. That the collection ran is told by the arena's count of its collections. What no test shows any more: that the collection searches nothing
""" + s[b:]

a = s.index('        grew :int 0\n        k :size_t 0U\n        while: k < 80U\n')
b = s.index('        if: Thread\\item_ticks_now\\step(parent 2U 111U) != 0\n', a)
s = s[:a] + """        if: child_arena\\collections = collections_before
            return: 68
        k :size_t 0U
        while: k < 80U
            if: k < 16U || k >= 32U
                if: state_b[k] != state_a[k]
                    return: 65
            if: k >= 16U && k < 24U && state_b[k] > state_a[k]
                return: 65
            k := k + 1U
        # the scratch, the first chain (slots 24 chunks, 25 capacity) and the eternal one (28, 29)
        if: state_b[25] > state_a[25] && (state_b[24] > 1U || state_b[25] > 65536U)
            return: 65
        if: state_b[29] > state_a[29] && (state_b[28] > 1U || state_b[29] > 65536U)
            return: 65
""" + s[b:]

one("""        if: Thread\\item_ticks_now\\step(parent 2U 110U) != 0
            return: 64
""", """        collections_before :size_t child_arena\\collections
        if: Thread\\item_ticks_now\\step(parent 2U 110U) != 0
            return: 64
""")
p.write_bytes(s.encode('utf-8'))
print('tests/running: the rule of a collection by its meaning')
