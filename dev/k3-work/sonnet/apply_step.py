#!/usr/bin/env python3
# Item 36 / census of 225: a step (`\storage`, `\field`) from an expression that gives an address: the result of a call (`Records\owner\present(x)\storage`, the field read
# in place of 225) and an element taken by an index (`(((cast: (@@KernelLmx) p))[i])\storage`). The emitter typed the base of a step only for a name and a cast.
# usage: python3 -I apply_step.py TREE
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                return: SljitEmit\\written_type\\read(typed)
            return: 0
'''
new = '''                return: SljitEmit\\written_type\\read(typed)
            # an element taken by an index: the TYPE that the pointer indexed points at
            if: Printer\\arena_place\\field(arena at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena name "var[]") != 0
                @@: base := 0, last := 0
                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) at@) @base @last) != 2U
                    return: 0
                pointer :@KernelLmx SljitRecords\\owner\\read(s n base)
                if: pointer = 0 || SljitEmit\\kind\\held(pointer) != 3
                    return: 0
                pointer_fields :@KernelTypeFields (cast: (@KernelTypeFields) pointer\\storage)
                return: (cast: (@KernelLmx) (pointer_fields\\target)@)
            # a call of a method the unit states a prototype of (a call like any other): the TYPE of its result
            if: Printer\\arena_place\\field(arena at) = Printer\\field\\frame && s[203] != 0
                unit :@@ (cast: (@@) s[203])
                declared :@KernelLmx SljitUnit\\prototype\\find((cast: (@KernelLmx) unit[1]) name)
                if: declared != 0
                    types :[32]@
                    count :size_t 0U
                    result_type :@KernelLmx 0
                    if: SljitUnit\\stated\\read(n declared (cast: (@@) @types[0]) @count @result_type) != 0
                        return: 0
                    return: result_type
            return: 0
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied step")
