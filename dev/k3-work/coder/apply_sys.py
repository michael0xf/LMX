#!/usr/bin/env python3
# `sys.capacity(S)`, `sys.resize(S, n)`, `sys.reserve(S, n)` (html/operators/sys.en.md): operators declared in the module sys as methods over the kernel's own Arrays; and the walk
# gives the arena of the current Thread to any operator of sys whose first formal is `arena` and that is written without it (no list of names). The tests, their rows and the changed rows of the table are written too: python3 -I apply_sys.py TREE
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'; HERE=pathlib.Path(__file__).resolve().parent
def patch(name, pairs):
    p=K/name
    b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    s=b.decode('utf-8').replace('\r\n','\n')
    for old,new in pairs:
        assert s.count(old)==1,(name,old[:90],s.count(old)); s=s.replace(old,new)
    p.write_bytes(s.replace('\n',nl).encode('utf-8'))
SYS='''        ---
        # `sys.capacity(S)` (the page's table; LMX_semantics :2142 and the section on Arrays): a dynamic Array's capacity, its length where no reserve is recorded; a fixed Array has none,
        # so the program is stopped by words, as `sys.priority` stops it
        capacity:
            arena :@KernelArena
            operand :@KernelLmx
            return: size_t
            capacity:
                found :size_t 0U
                if: Arrays\\arena_item_result\\read(arena operand @found) != 0
                    Platform\\text\\warn("sys.capacity: a fixed Array, or no Array, has no capacity (LMX_semantics, Arrays)")
                    c.abort()
                return: found
        # `sys.resize(S, n)`: the length of a dynamic Array changes, the storage moves where it must, the descriptor and its TYPE stay
        resize:
            arena :@KernelArena
            operand :@KernelLmx
            count :size_t
            return: int
            resize:
                if: Arrays\\arena_item_count\\resize(arena operand count) != 0
                    Platform\\text\\warn("sys.resize: a fixed Array cannot be resized, or memory is short")
                    c.abort()
                return: 0
        # `sys.reserve(S, n)`: the reserve of a dynamic Array changes, its length and TYPE stay
        reserve:
            arena :@KernelArena
            operand :@KernelLmx
            count :size_t
            return: int
            reserve:
                if: Arrays\\arena_item_count\\reserve(arena operand count) != 0
                    Platform\\text\\warn("sys.reserve: a fixed Array has no reserve, or memory is short")
                    c.abort()
                return: 0
'''
patch('sys.lm2', [('''                Platform\\text\\warn("sys.priority: no operation of two arguments is spelled so (LMX_semantics, expression priority)")
                c.abort()
                return: 0
''', '''                Platform\\text\\warn("sys.priority: no operation of two arguments is spelled so (LMX_semantics, expression priority)")
                c.abort()
                return: 0
''' + SYS)])
patch('walk.lm2', [('''                if: given_count = 1U && counted = 2U && callee_word != 0 && group_word != 0 && (Printer\\arena_name_word\\equals(arena callee_word "translate") != 0 || Printer\\arena_name_word\\equals(arena callee_word "thread") != 0) && Printer\\arena_name_word\\equals(arena group_word "sys") != 0
                    own_arena := 1
                # `sys.priority(name)` (:739): the name alone; its method stands in the group of its own result
                if: given_count = 1U && counted = 2U && callee_word != 0 && group_word != 0 && Printer\\arena_name_word\\equals(arena callee_word "priority") != 0 && Printer\\arena_name_word\\equals(arena group_word "priority") != 0
                    own_arena := 1
''', '''                # the operators of the module sys take the arena first (sys.lm2): an operator written without it is given the arena of the current Thread. An operator whose result
                # is not the module's own stands in a group of its own inside sys, so the group of the method is sys or one that stands in sys
                of_sys :int 0
                if: group_word != 0 && Printer\\arena_name_word\\equals(arena group_word "sys") != 0
                    of_sys := 1
                if: of_sys = 0 && group != 0 && group\\parent != 0
                    around_word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) group\\parent))
                    if: around_word != 0 && Printer\\arena_name_word\\equals(arena around_word "sys") != 0
                        of_sys := 1
                if: of_sys != 0 && counted >= 1U && given_count + 1U = counted && names[0] != 0 && Printer\\arena_name_word\\equals(arena (cast: (@KernelLmx) names[0]) "arena") != 0
                    own_arena := 1
''')])
# the interpreter writes the arena by the same rule as the translator
p=K/'interpreter.lm2'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
i=s.index('                # `sys.translate(S)` and `sys.thread(S)`, written with the Structure alone')
j=s.index('                        written_count :size_t 0U\n', i)
new="""                # the operators of the module sys take the arena first (sys.lm2): an operator written without it is given the arena of the current Thread, as the translator writes it
                sys_group :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee\\parent))
                of_sys :int 0
                if: sys_group != 0 && Printer\\arena_name_word\\equals(arena sys_group "sys") != 0
                    of_sys := 1
                if: of_sys = 0 && callee\\parent != 0 && callee\\parent\\parent != 0
                    around_group :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee\\parent\\parent))
                    if: around_group != 0 && Printer\\arena_name_word\\equals(arena around_group "sys") != 0
                        of_sys := 1
                arena_first :int 0
                if: of_sys != 0 && inputs >= 1U
                    member_cells :@@ (cast: (@@) callee\\parent\\storage)
                    m :size_t 0U
                    while: m < length(callee\\parent)
                        member_kind :int Printer\\arena_place\\field(arena member_cells + m)
                        if: member_kind = Printer\\field\\declaration || member_kind = Printer\\field\\record
                            first_word :@KernelLmx Names\\arena_slot\\lookup(arena member_cells + m)
                            if: first_word != 0 && Printer\\arena_name_word\\equals(arena first_word "arena") != 0
                                arena_first := 1
                            break
                        m := m + 1U
                if: flow = Interpreter\\flows\\next && arena_first != 0
"""
s=s[:i]+new+s[j:]
for old,rep in (('                        if: written_count = 1U && arena_type = 0\n','                        if: written_count + 1U = inputs && arena_type = 0\n'),
                ('                        if: written_count = 1U && arena_type != 0\n','                        if: written_count + 1U = inputs && arena_type != 0\n')):
    assert s.count(old)==1,(old,s.count(old)); s=s.replace(old,rep)
p.write_bytes(s.replace('\n',nl).encode('utf-8'))
# «a pointer place to an Array takes the descriptor the caller gives: no copy» (LMX_semantics :1983), as the translator passes it: where the interpreter hands an Array to a
# pointer to a Structure, the place takes the address of the Array's descriptor
p=K/'interpreter.lm2'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old=r"""                    if: Interpreter\state_record_value_to_int\loaded(state object value) != Interpreter\flows\next
                        return: 0
"""
assert s.count(old)==1,s.count(old)
new=r"""                    if: Interpreter\state_type_to_int\pointered(state type) != 0
                        wanted_record :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                        wanted_at :@KernelLmx (cast: (@KernelLmx) (wanted_record\target)@)
                        if: wanted_at != 0
                            at_fields :@KernelTypeFields (cast: (@KernelTypeFields) wanted_at\storage)
                            if: at_fields\family = Types\arena_to_ref_lmx\structure(arena)
                                descriptor :uintptr_t (cast: (uintptr_t) value\magnitude)
                                return: Records\arena_description_source\write(arena type @descriptor)
"""+old
s=s.replace(old,new)
p.write_bytes(s.replace('\n',nl).encode('utf-8'))
# the programs and the rows, with their final expectations
TESTS=TREE/'lmx-dev/kernel-3/tests'
for n in ('sys_array_grow','sys_array_fixed','interpreter_sys_array','interpreter_sys_array_fixed','sys_array_moved_storage',
          'single/arrays_growth_int_m07','single/arrays_growth_pointer_m14','single/arrays_growth_structure_m20'):
    (TESTS/(n+'.lm2')).write_bytes((HERE/'kernel-3/tests'/(n+'.lm2')).read_bytes().replace(b'\r\n',b'\n'))
# translate_asked asks sys.translate about a program that resizes an Array: it has no error row now
t=TESTS/'translate_asked.lm2'
u=t.read_bytes().decode('utf-8').split('\n')
hit=[i for i,l in enumerate(u) if 'sys.resize(arr,5)' in l and '1U, 11) != 1' in l]
assert len(hit)==1,hit
u[hit[0]]=u[hit[0]].replace('1U, 11) != 1','0U, 0) != 1')
t.write_bytes('\n'.join(u).encode('utf-8'))
p=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
change={'arrays_growth_int_m07':('0','sys.resize of a dynamic []int: the program says a wrong length'),
        'arrays_growth_pointer_m14':('0','the pointer to an element is taken again after sys.resize'),
        'arrays_growth_structure_m20':('abort','sys.resize of an Array of Structures adds empty elements: what the new ones are is not ruled yet'),
        'f04_k2_s2113_02a':('1','F04 K2: sys.capacity of a dynamic Array is at least its length')}
done=set()
for i,line in enumerate(lines):
    f=line.split('\t')
    if f[0] in change and len(f)>=4:
        f[3]=change[f[0]][0]; f[4:]=[change[f[0]][1]]; lines[i]='\t'.join(f); done.add(f[0])
have={l.split('\t')[0] for l in lines}
for r in (HERE/'sys-rows.tsv').read_text(encoding='utf-8').splitlines():
    if r and r.split('\t')[0] not in have:
        lines.append(r)
p.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('rows changed:', ' '.join(sorted(done)), '| not in the table:', ' '.join(sorted(set(change)-done)) or '-')
print('applied')
