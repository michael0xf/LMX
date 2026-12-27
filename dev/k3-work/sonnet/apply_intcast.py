#!/usr/bin/env python3
# Item 36, sys.translate: an explicit cast of an integer to a pointer (`(cast: (@int) 7)`, census number_in_record) is the value as C gives it, sign-extended to the
# pointer's width. The other way, a pointer to a number, stays refused (apply_cast.py, DO NOT LAY). usage: python3 -I apply_intcast.py TREE
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                source :int SljitEmit\\kind\\plain(input_type)
                target :int SljitEmit\\kind\\plain(wanted)
'''
new = '''                source :int SljitEmit\\kind\\plain(input_type)
                target :int SljitEmit\\kind\\plain(wanted)
                # a number written as a pointer, as C writes it
                if: SljitEmit\\kind\\held(wanted) = 3 && (source = 1 || source = 2) && n[4] = 2U && sizeof(@) = 8U
                    if: source = 1
                        c.sljit_emit_op1(s[0], SljitEmit\\extend\\of(input_type), c.SLJIT_R0, 0, c.SLJIT_R0, 0)
                    return: 0
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied intcast")
