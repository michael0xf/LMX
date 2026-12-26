#!/usr/bin/env python3
# `sys.capacity`, `sys.reserve` and `sys.resize` of an Array of written extents are refused at translation: its length is immutable and it has no capacity (LMX_semantics :2168);
# one known only at run is stopped there by its own words. usage: python3 -I apply_sysfixed.py TREE
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                if: of_sys != 0 && counted >= 1U && given_count + 1U = counted && names[0] != 0 && Printer\\arena_name_word\\equals(arena (cast: (@KernelLmx) names[0]) "arena") != 0
                    own_arena := 1
'''
assert s.count(old)==1,s.count(old)
new=old+'''                if: of_sys != 0 && callee_word != 0 && (Printer\\arena_name_word\\equals(arena callee_word "capacity") != 0 || Printer\\arena_name_word\\equals(arena callee_word "reserve") != 0 || Printer\\arena_name_word\\equals(arena callee_word "resize") != 0)
                    # the operand is the first value written, or the second where the arena is written before it
                    operand_skip :size_t (cast: (size_t) (own_arena = 0))
                    operand_at :size_t 0U
                    operand_found :int 0
                    while: operand_at < length(holder) && operand_found = 0
                        operand_kind :int Printer\\arena_place\\field(arena actuals + operand_at)
                        if: operand_kind != Printer\\field\\mark && operand_kind != Printer\\field\\string_mark && operand_kind != Printer\\field\\comment && operand_kind != Printer\\field\\skip
                            if: operand_skip = 0U
                                operand_found := 1
                                continue
                            operand_skip := operand_skip - 1U
                        operand_at := operand_at + 1U
                    if: operand_found != 0
                        written_array :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state actuals + operand_at)
                        if: written_array != 0 && Walk\\state_array_lengths_to_int\\written(state written_array written_array) != 0
                            state\\wanted := callee_word
                            return: Walk\\state_rule_to_int\\refuse(state "a fixed Array has no capacity and no reserve, and its length does not change (LMX_semantics :2168)")
'''
p.write_bytes(s.replace(old,new).replace('\n',nl).encode('utf-8'))
print('applied sysfixed')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'sysfixed-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    (TESTS/f).write_bytes((HERE/'kernel-3/tests'/f).read_bytes().replace(b'\r\n',b'\n'))
q=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=q.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
# the old row waited for a stop at run: the same program is refused at translation now
lines=['sys_array_fixed\tsys_array_fixed.lm2\tSysArrayFixed\\run\trefused:11 a fixed Array has no capacity and no reserve, and its length does not change (LMX_semantics :2168)\ta fixed Array refuses sys.resize with words at translation' if l.split('\t')[0]=='sys_array_fixed' else l for l in lines]
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('sysfixed rows written')
