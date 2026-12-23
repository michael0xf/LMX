# apply5.py FROM TO: over slices 1 to 4: an open number too large for a long of 4 bytes is a longlong on every machine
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
lay('literal.lm2', [(
'''                    if: Types\\item\\bytes(type) < sizeof(ulonglong)
                        type := Literal\\arena_spelled\\system(arena "longlong")
                        if: value > 9223372036854775807ULL
                            type := Literal\\arena_spelled\\system(arena "ulonglong")
''',
'''                    type := Literal\\arena_spelled\\system(arena "longlong")
                    if: value > 9223372036854775807ULL
                        type := Literal\\arena_spelled\\system(arena "ulonglong")
'''),(
'''each; an open one is held here by
                # the first TYPE that has the room on this machine
''',
'''each; an open one is a longlong
                # everywhere, which has the room on each platform: the C is one, whatever machine wrote it
''')])
