#!/usr/bin/env python3
# `A :@ @X` at the root: the root is a Structure like the others, its records are aimed at the end of the build as everywhere. usage: python3 -I apply_root.py TREE
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'builder.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                # in the root of a file the declaration stays the code of the root, as every bare `@` there: the writer of the root has no text for a finished record of a void pointer yet
                if: bare != 0 && structure\\parent = 0
                    return: 0
'''
assert s.count(old)==1,s.count(old)
p.write_bytes(s.replace(old,'').replace('\n',nl).encode('utf-8'))
print('applied root')
# the code of the root writes such a record by its target's node in the graph of the program
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
mark='''                    spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena slot)
                    if: spelled = 0
                        return: Walk\\state_form_to_int\\note(state "record_text" "A record written as text is not written yet.")
'''
assert s.count(mark)==1,s.count(mark)
add='''                    # a bare `@` record (`A :@ @X`): the void pointer holds the address of a Structure, written by that Structure's node in the graph of the program
                    if: Records\\value\\type_of(Printer\\arena_slot_to_ref_byte\\recorded(arena slot)) = Types\\arena_to_ref_lmx\\pointer(arena)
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
s=s.replace(mark,add+mark)
p.write_bytes(s.replace('\n',nl).encode('utf-8'))
print('applied root walk')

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
