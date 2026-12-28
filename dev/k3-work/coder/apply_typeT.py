"""`type(A)` of a scalar input of an automatic TYPE (`T :lmx`, `A :T`) wrote the name T into C, which the specialized function does not
declare (mac-numbers, finds/scalar-type). The name stands only where the TYPE is not bound; bound, the value is read as any name's.
Over 229. Usage: python3 -I apply_typeT.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                    if: own_type != 0 && Walk\\state_type_read_to_int\\input_of(state state\\group own_type operands) != 0 && !(state\\auto_type != 0 && Walk\\arena_type_to_int\\array(arena state\\auto_type) != 0)
                        return: (cast: (int) (LowerOut\\text_name_to_int\\add(text own_type) != 0)) * 2
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, '''                    if: own_type != 0 && Walk\\state_type_read_to_int\\input_of(state state\\group own_type operands) != 0
                        if: state\\auto_type = 0
                            return: (cast: (int) (LowerOut\\text_name_to_int\\add(text own_type) != 0)) * 2
                        # a scalar TYPE that is bound: the TYPE by its name (an Array's is told by its header, below)
                        bound_name :@KernelLmx 0
                        # a scalar bound TYPE stands as its name's characters; an Array's or a pointer's as a TYPE record
                        if: Records\\value\\type_of((cast: (@byte) state\\auto_type)) != Types\\arena_to_ref_lmx\\meta(arena) && ((cast: (@char) state\\auto_type\\storage))@ != '@'
                            bound_name := state\\auto_type
                        if: bound_name != 0
                            bound_named :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Records" "through_to_ref_lmx")
                            if: bound_named = 0
                                return: Walk\\state_form_to_int\\note(state "type@" "A call of type@ is not written yet: the Records library method is missing.")
                            bound_kept :@KernelLmx state\\callee
                            state\\callee := bound_named
                            if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@) (0)), 0U, \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text bound_name) != 0 || LowerOut\\text_word_to_int\\add(text "\\", ") != 0 || LowerOut\\text_number_to_int\\write(text length(bound_name)) != 0 || LowerOut\\text_word_to_int\\add(text "U)") != 0
                                return: 2
                            state\\callee := bound_kept
                            return: 0
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied typeT')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'typeT-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir).mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('typeT rows written')
