#!/usr/bin/env python3
"""mkhand.py L2_SOURCE HAND_L1 TREE CASE (helper, 27 December 2026): the census harness of run_whole.py with a hand-written unit in place of
sys.translate. The harness has three parts: (1) the C side: the body (group CallIndexC, compiled by the tool) answers CallIndexC\\main\\run(), which must
be EXPECTED; (2) the hand-written level-1 text HAND_L1 is read by sys.fromLmx and compiled by SljitUnit\\compile\\made from the root R0\\R0\\R0, with no
translation in between; (3) the answer of that machine code must be EXPECTED too. Writes TREE/lmx-dev/kernel-3/tests/CASE.lm2 and TREE/dump.tsv (one row)."""
import os
import re
import sys

L2, HAND, TREE, CASE = sys.argv[1:5]
EXPECTED = '7107'
RUN_WHOLE = '/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/census/run_whole.py'

template = re.search(r"HARNESS = r'''(.*?)'''", open(RUN_WHOLE, encoding='utf-8').read(), re.S).group(1)

# the translation step of the census template: sys.translate, its refusals and CENSUS_L1, then sys.fromLmx of the level-1 text
start_marker = '        made :@KernelLmx sys.translate(graph)\n'
end_marker = '        lowered :@KernelLmx sys.fromLmx(arena answer\\l1)\n'
assert template.count(start_marker) == 1 and template.count(end_marker) == 1, 'the census template changed'
start = template.index(start_marker)
end = template.index(end_marker) + len(end_marker)
template = template[:start] + '        lowered :@KernelLmx graph\n' + template[end:]

# the C side answers first; a mismatch there is reported before the machine code is judged
anchor = '        arena :@KernelArena Thread\\item_to_ref_KernelArena'
assert template.count(anchor) == 1, 'the census template changed'
check = ('        c_answer :int CallIndexC\\main\\run()\n'
         '        if: c_answer != %(expected)s\n'
         '            c.printf("C-OTHER %%d\\n" c_answer)\n'
         '            return: 8\n')
template = template.replace(anchor, check + anchor)

# the body and the includes of the L2 source (comments and top-level calls left out, as in mkdump.py)
source = open(L2, encoding='utf-8').read().replace('\r\n', '\n')
program = [line for line in source.split('\n')
           if not line.startswith('#') and not re.match(r'^[A-Za-z_]\w*(\\\w+)*\(.*\)\s*$', line)]
includes = [line for line in program if line.startswith('include:')]
body = '\n'.join(line for line in program if not line.startswith('include:')).strip('\n')

hand = open(HAND, encoding='utf-8', newline='').read()
quoted = hand.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
harness = template % {'includes': '\n'.join(includes), 'body': body, 'quoted': quoted, 'expected': EXPECTED,
                      'path': '', 'at': 0}

tests = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'tests')
open(os.path.join(tests, CASE + '.lm2'), 'w', encoding='utf-8', newline='\n').write('# with: sljit_emit.lm2;\n' + harness)
open(os.path.join(TREE, 'dump.tsv'), 'w', encoding='utf-8', newline='\n').write(
    CASE + '\t' + CASE + '.lm2\tSljitTime\\run\t0\tpackages: sljit; run_whole\n')
print(f'written {CASE} bytes {len(harness)} expected {EXPECTED} hand lines {hand.count(chr(10)) + 1}')
