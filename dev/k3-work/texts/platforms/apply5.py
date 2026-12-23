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
lay('static.lm2', [(
'''                if: Static\\arena_type_negative_magnitude_to_int\\fits(arena Literal\\arena_spelled\\system(arena "long") negative magnitude) != 0
                    return: Literal\\arena_spelled\\system(arena "long")
''',
'''                # a number that a long has no room for on one platform of the product is a longlong on each
                if: Static\\arena_type_negative_magnitude_to_int\\fits(arena Literal\\arena_spelled\\system(arena "long") negative magnitude) != 0 && Static\\arena_type_magnitude_to_int\\parted(arena Literal\\arena_spelled\\system(arena "long") magnitude) = 0
                    return: Literal\\arena_spelled\\system(arena "long")
''')])
lay('l1_emit_expr.lm2', [(
'''                    if: plain = 0 && number = ((cast: (ulonglong) 1) << (8U * width - 1U))
''',
'''                    # a long of 4 bytes has its least value at 2^31: that number is written so on every machine
                    if: plain = 0 && (number = ((cast: (ulonglong) 1) << (8U * width - 1U)) || (number = 2147483648ULL && Static\\arena_type_to_int\\rank(arena target) = 2))
''')])
