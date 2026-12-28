"""A list of names, `FxArity` `FxIndex` under `Lists\\some`, taken by path (`throws: copy(@(Lists\\some))`) is data, not a method: the unit does not walk it
as a method whose address a field holds (LMX_semantics 10.3.1; examples' finding, 28 December). Over 231. Usage: python3 -I apply_namelist.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/unit.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)


once('''        state_to_int_fields:
            state :@WalkState
''', '''        state_holder_to_int_names:
            state :@WalkState
            holder :@KernelLmx
            return: int
            # 1 where every cell of `holder` is a bare name, none a word that is a statement of its own: a list of names, as of failures, which is data
            listed:
                if: holder = 0
                    return: 0
                cells :@@ (cast: (@@) holder\\storage)
                found :int 0
                at :size_t 0U
                while: at < length(holder)
                    field :int Printer\\arena_place\\field(state\\arena cells + at)
                    if: field = Printer\\field\\atom
                        word :@KernelLmx Names\\arena_slot\\lookup(state\\arena cells + at)
                        if: word = 0 || Walk\\lmx_text_to_int\\among(word "return break continue redo retry throws catch throw success") != 0
                            return: 0
                        found := 1
                    else:
                        if: field != Printer\\field\\comment && field != Printer\\field\\skip
                            return: 0
                    at := at + 1U
                return: found
        ---
        state_to_int_fields:
            state :@WalkState
''')
once('''                    if: top != 0 && top = program_top && out = 0
                        state\\callee := one
''', '''                    if: out = 0 && Unit\\state_holder_to_int_names\\listed(state one) != 0
                        out := 1
                    if: top != 0 && top = program_top && out = 0
                        state\\callee := one
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied name list')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'namelist-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
    print('name list rows written')
