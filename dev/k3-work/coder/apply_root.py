#!/usr/bin/env python3
# `A :@ @X` at the root: the root is a Structure like the others, its records are aimed at the end of the build as everywhere, and the code of the root writes such a record by
# its target's node. A written number is an address too (LMX_semantics :1966): the builder now says which records hold an address it computed. Lays over 222 and over the older
# apply_root.py. usage: python3 -I apply_root.py TREE
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
def load(name):
    b=(K/name).read_bytes()
    return b.decode('utf-8').replace('\r\n','\n'), ('\r\n' if b'\r\n' in b else '\n')
def save(name,s,nl):
    (K/name).write_bytes(s.replace('\n',nl).encode('utf-8'))
def sub(s,old,new):
    assert s.count(old)==1,(s.count(old),old[:70])
    return s.replace(old,new)

s,nl=load('layout.lm2')
if 'aimed_addresses :@' not in s:
    s=sub(s,'            aimed_methods :@\n','            aimed_methods :@\n            # the records that the Builder made for an address it computed (`A :@ @X`): a chain of three words {record, next, kind: 1 data, 2 a method}, apart from a written number\n            aimed_addresses :@\n')
save('layout.lm2',s,nl)

s,nl=load('arena.lm2')
if 'aimed_addresses' not in s:
    s=sub(s,'                arena\\aimed_methods := 0\n','                arena\\aimed_methods := 0\n                arena\\aimed_addresses := 0\n')
save('arena.lm2',s,nl)

s,nl=load('builder.lm2')
border='''                # in the root of a file the declaration stays the code of the root, as every bare `@` there: the writer of the root has no text for a finished record of a void pointer yet
                if: bare != 0 && structure\\parent = 0
                    return: 0
'''
if border in s:
    s=sub(s,border,'')
def push(name,record,kind):
    return '''                    %s :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 3U * sizeof(@) sys.alignof(@)))
                    if: %s = 0
                        return: 1
                    %s[0] := (cast: (@) %s)
                    %s[1] := arena\\aimed_addresses
                    %s[2] := (cast: (@) (cast: (uintptr_t) %sU))
                    arena\\aimed_addresses := (cast: (@) %s)
''' % (name,name,name,record,name,name,kind,name)
data='''                slot@ := (cast: (@) record)
                if: bare != 0
''' + push('computed','record',1)
older_data='''                slot@ := (cast: (@) record)
                if: bare != 0
                    computed :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 2U * sizeof(@) sys.alignof(@)))
                    if: computed = 0
                        return: 1
                    computed[0] := (cast: (@) record)
                    computed[1] := arena\\aimed_addresses
                    arena\\aimed_addresses := (cast: (@) computed)
'''
query='''        arena_address_record_to_int:
            arena :@KernelArena
            record :@byte
            return: int
            # where the record holds an address that the Builder computed: 1 of data, 2 of a method; 0 for a number that was written
            aimed:
                link :@@ (cast: (@@) arena\\aimed_addresses)
                while: link != 0
                    if: link[0] = (cast: (@) record)
                        return: (cast: (int) (cast: (uintptr_t) link[2]))
                    link := (cast: (@@) link[1])
                return: 0
        ---
'''
older_query='''        arena_address_record_to_int:
            arena :@KernelArena
            record :@byte
            return: int
            # 1 where the record holds an address that the Builder computed, not a number that was written
            aimed:
                link :@@ (cast: (@@) arena\\aimed_addresses)
                while: link != 0
                    if: link[0] = (cast: (@) record)
                        return: 1
                    link := (cast: (@@) link[1])
                return: 0
        ---
'''
if older_data in s:
    s=sub(s,older_data,data)
elif data not in s:
    s=sub(s,'''                slot@ := (cast: (@) record)
''',data)
if older_query in s:
    s=sub(s,older_query,query)
elif query not in s:
    s=sub(s,'''        char_to_int:
''',query+'''        char_to_int:
''')
if 'computed_method' not in s:
    s=sub(s,'''                    arena\\aimed_methods := (cast: (@) link)
''','''                    arena\\aimed_methods := (cast: (@) link)
'''+push('computed_method','method_record',2))
if 'a method named at the root stays' not in s:
    s=sub(s,'''                    method_at :@KernelLmx reached
''','''                    # a method named at the root stays the code of the root: its address is that of its C function, which the code writes
                    if: bare != 0 && structure\\parent = 0
                        return: 0
                    method_at :@KernelLmx reached
''')
save('builder.lm2',s,nl)

s,nl=load('walk.lm2')
head='                    if: Records\\value\\type_of(Printer\\arena_slot_to_ref_byte\\recorded(arena slot)) = Types\\arena_to_ref_lmx\\pointer(arena)'
told=head+' && Builder\\arena_address_record_to_int\\aimed(arena Printer\\arena_slot_to_ref_byte\\recorded(arena slot)) = 1'
older_told=told[:-4]+' != 0'
if older_told in s:
    s=sub(s,older_told,told)
if told not in s:
    if head+'\n                        aimed_at' in s:
        s=sub(s,head+'\n                        aimed_at',told+'\n                        aimed_at')
    else:
        mark='''                    spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena slot)
                    if: spelled = 0
                        return: Walk\\state_form_to_int\\note(state "record_text" "A record written as text is not written yet.")
'''
        add='''                    # a bare `@` record whose address the Builder computed (`A :@ @X`): written by that Structure's node in the graph of the program
'''+told+'''
                        aimed_at :@@ (cast: (@@) Printer\\arena_slot_to_ref_byte\\recorded(arena slot))
                        aim :@KernelLmx (cast: (@KernelLmx) aimed_at@)
                        if: aim != 0
                            LowerOut\\text_count_to_int\\spaces(text indent)
                            if: Walk\\state_name_text_to_int\\declared(state name text) != 0 || LowerOut\\text_word_to_int\\add(text " :@KernelLmx ") != 0
                                return: 2
                            aim_written :int Walk\\state_owner_text_to_int\\graph_node(state aim text)
                            if: aim_written != 0
                                return: aim_written
                            if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                                return: 2
                            return: 0
'''
        s=sub(s,mark,add+mark)
# a value the Builder wrote for an input: a computed address is read in the graph (data) or is none here (a method), a written number goes on as its text
kind_lines='''                        if: Records\\value\\type_of(held_value) = Types\\arena_to_ref_lmx\\pointer(arena)
                            computed_kind :int Builder\\arena_address_record_to_int\\aimed(arena held_value)
                            if: computed_kind = 1
                                return: Walk\\state_owner_text_to_int\\graph_node(state (cast: (@KernelLmx) (cast: (@@) held_value)@) text)
                            if: computed_kind = 2
                                return: LowerOut\\text_char_to_int\\put(text '0') * 2
'''
if 'computed_kind :int' not in s:
    seam='''                        if: Records\\value\\type_of(held_value) = Types\\arena_to_ref_lmx\\pointer(arena)
                            return: LowerOut\\text_char_to_int\\put(text '0') * 2
'''
    if seam in s:
        s=sub(s,seam,kind_lines)
    else:
        mark='''                        source_text :@KernelLmx Printer\\arena_record_part_to_ref_lmx\\text(arena held_value Printer\\part\\value 0U)
'''
        s=sub(s,mark,kind_lines+mark)
save('walk.lm2',s,nl)
print('applied root')

# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'root-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    src=HERE/'kernel-3'/f[3:] if f.startswith('../') else HERE/'kernel-3/tests'/f
    (TESTS/f).write_bytes(src.read_bytes().replace(b'\r\n',b'\n'))
p=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('root rows written')
