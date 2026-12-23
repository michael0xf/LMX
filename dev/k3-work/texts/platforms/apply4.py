# apply4.py FROM TO: slice 4 of the platforms over slices 1 to 3: a written program knows the platforms of its recipe. `main` says them to its arena before the graph is read, the arenas of its Threads take them
# from the canonical one, and sys.translate asked by the running program judges by them
import sys
src, dst = sys.argv[1], sys.argv[2]
def lay(name, pairs, base=None):
    import os
    p = os.path.join(dst, name)
    t = open(p if os.path.exists(p) else os.path.join(src, name), encoding='utf-8').read()
    for o, n in pairs:
        assert t.count(o) == 1, (name, t.count(o), o[:90])
        t = t.replace(o, n)
    open(p, 'w', encoding='utf-8').write(t)
    print(name, len(pairs))
lay('unit.lm2', [(
'''                LowerOut\\text_word_to_int\\add(out "()\\n        if: arena = 0\\n            return: 70\\n        lm0_graph :@KernelLmx ")
''',
'''                LowerOut\\text_word_to_int\\add(out "()\\n        if: arena = 0\\n            return: 70\\n")
                # the platforms the program is written for (the rows of `targets` of its recipe), said to its arena before its graph is read: what it asks of sys.translate is judged by them
                if: arena\\platforms != 0
                    LowerOut\\text_word_to_int\\add(out "        arena\\\\platforms := ")
                    LowerOut\\text_number_to_int\\write(out (cast: (size_t) arena\\platforms))
                    LowerOut\\text_word_to_int\\add(out "\\n")
                LowerOut\\text_word_to_int\\add(out "        lm0_graph :@KernelLmx ")
''')])
lay('message.lm2', [(
'''                if: Types\\arena_canonical\\start(arena canonical) != 0
                    Arena\\arena\\release(arena)
                    return: 0
                return: arena
            ---
        arena_item_view:
''',
'''                if: Types\\arena_canonical\\start(arena canonical) != 0
                    Arena\\arena\\release(arena)
                    return: 0
                if: canonical != 0
                    arena\\platforms := canonical\\platforms
                return: arena
            ---
        arena_item_view:
''')])
lay('stub.lm2', [(
'''                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: root = 0
                    Ownership\\arena\\release(arena)
''',
'''                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                # the platforms of the program, which main said to this arena: from the canonical one every arena of its Threads takes them (message.lm2)
                if: canonical != 0
                    canonical\\platforms := arena\\platforms
                if: root = 0
                    Ownership\\arena\\release(arena)
''')])
