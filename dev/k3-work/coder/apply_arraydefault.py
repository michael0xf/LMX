#!/usr/bin/env python3
# The default of an Array input is computed only where no argument was given (LMX_semantics :2000): its elements are written under `if: lm_in_x = 0`, the argument is copied after.
# usage: python3 -I apply_arraydefault.py TREE
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
def edit(name,pairs):
    p=K/name; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    s=b.decode('utf-8').replace('\r\n','\n')
    for old,new in pairs:
        assert s.count(old)==1,(name,s.count(old),old[:80])
        s=s.replace(old,new)
    p.write_bytes(s.replace('\n',nl).encode('utf-8'))
edit('layout.lm2',[('''            array_square :@@
''','''            array_square :@@
            # the input whose argument is copied over the Array being made: its elements are computed only where none was given
            unless_given :@KernelLmx
''')])
edit('walk.lm2',[('''                square :@@ state\\array_square
                state\\array_square := 0
''','''                square :@@ state\\array_square
                state\\array_square := 0
                unless_given :@KernelLmx state\\unless_given
                state\\unless_given := 0
'''),('''                checked_array :int Walk\\state_indent_size_name_to_int\\no_memory(state indent text 0U name)
                if: checked_array != 0
                    LowerOut\\text_to_int\\release(element_text)
                    return: checked_array
''','''                checked_array :int Walk\\state_indent_size_name_to_int\\no_memory(state indent text 0U name)
                if: checked_array != 0
                    LowerOut\\text_to_int\\release(element_text)
                    return: checked_array
                if: unless_given != 0 && (elements != 0U || source_cell != 0 || chars_text != 0)
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "if: lm_in_") != 0 || LowerOut\\text_lmx_to_int\\add(text unless_given) != 0 || LowerOut\\text_word_to_int\\add(text " = 0\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    indent := indent + 4U
'''),('''                    state\\array_name := input_name
                    made :int Walk\\state_slot_indent_text_to_int\\array_local(state input_cell indent text)
''','''                    state\\array_name := input_name
                    state\\unless_given := input_name
                    made :int Walk\\state_slot_indent_text_to_int\\array_local(state input_cell indent text)
''')])
print('applied arraydefault')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'arraydefault-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('arraydefault rows written')
