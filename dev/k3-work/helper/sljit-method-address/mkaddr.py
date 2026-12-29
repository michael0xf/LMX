#!/usr/bin/env python3
"""mkaddr.py BODY TREE CASE (helper, 27 December 2026): the census harness of census/run_whole.py for the method-address check (sljit_method_address),
the same form as mkdec.py for the decimal check. The harness (1) answers the C side first: SljitMethodAddress\\check\\run() must be 0 in the C that the
tool made of the body; (2) takes the text of the program (its includes, its body and the call of the entry) through sys.fromLmx, sys.translate and
SljitUnit\\compile\\made, as the census does, and (3) the code SLJIT makes must answer 0 too. A refusal of the translator or of the machine code is
printed with its words or its fault code. Writes TREE/lmx-dev/kernel-3/tests/CASE.lm2 and TREE/dump.tsv (one row, expected exit 0)."""
import os
import re
import sys

BODY, TREE, CASE = sys.argv[1:4]
ENTRY = 'SljitMethodAddress\\check\\run'
EXPECTED = '0'
RUN_WHOLE = '/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/census/run_whole.py'

template = re.search(r"HARNESS = r'''(.*?)'''", open(RUN_WHOLE, encoding='utf-8').read(), re.S).group(1)

# the C side first: its answer is compared with EXPECTED before the machine code is judged
anchor = '        arena :@KernelArena Thread\\item_to_ref_KernelArena'
assert template.count(anchor) == 1, 'the census template changed'
check = ('        c_answer :int ' + ENTRY + '()\n'
         '        if: c_answer != %(expected)s\n'
         '            c.printf("C-OTHER %%d\\n" c_answer)\n'
         '            return: 8\n')
template = template.replace(anchor, check + anchor)

# the body, the includes and the call of the entry: the text the census translates (comments and top-level calls left out, as in mkdec.py)
source = open(BODY, encoding='utf-8').read().replace('\r\n', '\n')
lines = [line for line in source.split('\n')
         if not line.startswith('#') and not re.match(r'^[A-Za-z_]\w*(\\\w+)*\(.*\)\s*$', line)]
includes = [line for line in lines if line.startswith('include:')]
body = '\n'.join(line for line in lines if not line.startswith('include:')).strip('\n')
text = '\n'.join(includes + [body, ENTRY + '()', ''])
quoted = text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
harness = template % {'includes': '\n'.join(includes), 'body': body, 'quoted': quoted, 'expected': EXPECTED,
                      'path': '', 'at': 0}

tests = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'tests')
open(os.path.join(tests, CASE + '.lm2'), 'w', encoding='utf-8', newline='\n').write('# with: sljit_emit.lm2;\n' + harness)
open(os.path.join(TREE, 'dump.tsv'), 'w', encoding='utf-8', newline='\n').write(
    CASE + '\t' + CASE + '.lm2\tSljitTime\\run\t0\tpackages: number sljit; method address in machine code\n')
print(f'written {CASE} bytes {len(harness)}')
