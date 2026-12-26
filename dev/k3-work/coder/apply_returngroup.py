#!/usr/bin/env python3
# A group returned where the result TYPE has no route from it (`return: (1 2)` for `int`) is refused by words, as an assignment of it is; it built the group and returned its address.
# usage: python3 -I apply_returngroup.py TREE (over kernel 223)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                        state\\ret_done := 1
                        return: Walk\\state_group_return_text_to_int\\written(state inner indent text)
'''
assert s.count(old)==1,s.count(old)
new='''                        if: state\\group != 0
                            stepped_group :int state\\stepped
                            group_result :@KernelLmx Walk\\state_group_to_ref_lmx\\result(state state\\group)
                            state\\stepped := stepped_group
                            if: group_result != 0 && Walk\\state_route_into_to_int\\routed_into(state group_result inner) = 0
                                return: Walk\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the result")
'''+old
p.write_bytes(s.replace(old,new).replace('\n',nl).encode('utf-8'))
print('applied returngroup')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'returngroup-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('returngroup rows written')
