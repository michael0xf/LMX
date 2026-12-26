#!/usr/bin/env python3
# `Name :: description` met as a statement by the interpreter: a declaration, as the translator has it (kernel/walk.lm2, «declares a signature»). usage: python3 -I apply_signature.py TREE
# «The operator `Name :: description` declares a constant name for a signature» (html/LMX_semantics.en.md :1028): it has no action where the run reaches it, in a root and in a body alike.
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'lmx-dev/kernel-3/kernel/interpreter.lm2'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'; s = b.decode('utf-8').replace('\r\n', '\n')
mark = '''                if: what = Builder\\cells\\word_while
                    return: looped()
                if: what = Builder\\cells\\word_return
                    return: answered()
'''
assert s.count(mark) == 1, s.count(mark)
add = '''                # `Name :: description` declares a signature (html/LMX_semantics.en.md :1028): nothing is done where the line is reached, as the translator writes nothing for it (kernel/walk.lm2)
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "::") != 0 && length((cast: (@KernelLmx) slot@)) = 2U
                    return: Interpreter\\flows\\next
'''
p.write_bytes(s.replace(mark, add + mark).replace('\n', nl).encode('utf-8')); print('applied signature')
