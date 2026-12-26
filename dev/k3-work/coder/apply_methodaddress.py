#!/usr/bin/env python3
# `@X` of one name of a Structure that holds methods is the address of the Structure (LMX_semantics :2279), with a result line or without: it was read as the value of a named block and
# refused. usage: python3 -I apply_methodaddress.py TREE (over kernel 223)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                if: addressed = 2
                    return: found
                if: Walk\\state_group_to_int\\declares_result(state found) != 0
                    return: 0
'''
assert s.count(old)==1,s.count(old)
new='''                if: addressed = 2
                    return: found
                # a Structure that holds methods is a Structure, not one of them: `@` of its name is its address
                if: addressed != 0 && steps = 0U && Walk\\state_holder_to_int\\holds_code(state found) != 0
                    group_above :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) found\\parent))
                    if: group_above != 0 && Printer\\arena_name_word\\equals(arena group_above "layout") != 0
                        return: 0
                    return: found
                if: Walk\\state_group_to_int\\declares_result(state found) != 0
                    return: 0
'''
p.write_bytes(s.replace(old,new).replace('\n',nl).encode('utf-8'))
print('applied methodaddress')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'methodaddress-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    src=HERE/'kernel-3'/f[3:] if f.startswith('../') else HERE/'kernel-3/tests'/f
    (TESTS/f).write_bytes(src.read_bytes().replace(b'\r\n',b'\n'))
q=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=q.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('methodaddress rows written')
