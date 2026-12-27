#!/usr/bin/env python3
# Item 36, sys.translate: an input or a result of a TYPE the unit declares by `fnptr:` (`admit :ThreadMail_ReceiveAdmit`) is a pointer, as a field of such a
# TYPE already is (census: mail, mail_admit_takes). usage: python3 -I apply_alias.py TREE (over the tree of 227)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), count, old)
    s = s.replace(old, new)


named = '''                        formal := SljitEmit\\written_type\\read((cast: (@@) node\\storage) + 1U)
                        # a TYPE the unit declares by `fnptr:` is a pointer in C
                        if: formal = 0 && lowered != 0 && Printer\\arena_place\\field(arena (cast: (@@) node\\storage) + 1U) = Printer\\field\\atom && SljitRecords\\function\\declared(lowered Names\\arena_slot\\lookup(arena (cast: (@@) node\\storage) + 1U)) != 0
                            formal := Types\\arena_item\\pointer(arena Literal\\arena_spelled\\system(arena "void"))
'''

# the two readers of a method's inputs are told the unit's lowered graph
once('''        count :@size_t
        return: @KernelLmx
        read:''', '''        count :@size_t
        lowered :@KernelLmx
        return: @KernelLmx
        read:''')
once('''        result :@@KernelLmx
        return: int
        read:''', '''        result :@@KernelLmx
        lowered :@KernelLmx
        return: int
        read:''')
once('''                        formal := SljitEmit\\written_type\\read((cast: (@@) node\\storage) + 1U)
''', named, 2)

# the callers
once('''            result_type :@KernelLmx SljitEmit\\signature\\read(n group (cast: (@@) (s + 135U)) (cast: (@@) (s + 3U)) @count)''', '''            lowered_of :@KernelLmx 0
            if: s[203] != 0
                lowered_of := (cast: (@KernelLmx) (cast: (@@) s[203])[1])
            result_type :@KernelLmx SljitEmit\\signature\\read(n group (cast: (@@) (s + 135U)) (cast: (@@) (s + 3U)) @count lowered_of)''')
once('''SljitEmit\\signature\\read(n group (cast: (@@) @types[0]) (cast: (@@) @names[0]) @count)''', '''SljitEmit\\signature\\read(n group (cast: (@@) @types[0]) (cast: (@@) @names[0]) @count (cast: (@KernelLmx) unit[1]))''')
once('''SljitUnit\\stated\\read(n declared (cast: (@@) @types[0]) @count @result_type) != 0''', '''SljitUnit\\stated\\read(n declared (cast: (@@) @types[0]) @count @result_type (cast: (@KernelLmx) unit[1])) != 0''', 2)

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied alias")
