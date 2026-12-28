"""A block of the root named by a path whose cells are groups of fields alone is data (`sys.operators:`, LMX_semantics 6.2; opus,
28 December): nothing in it acts, so it is no statement of the root. It was written as a call because a dotted name is never taken for a
declaration. A path that a method answers stays a call. Over 229. Usage: python3 -I apply_registry.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)


swap('''                    if: Walk\\state_holder_name_body_to_int\\declares(state state\\method name body) != 0
                        return: 0
''', '''                    if: Walk\\state_holder_name_body_to_int\\declares(state state\\method name body) != 0
                        return: 0
                    # a block named by a path that acts nothing is registration data (`sys.operators:`)
                    if: Walk\\state_name_body_to_int_registry\\registry(state name body) != 0
                        return: 0
''')
swap('''        state_holder_name_body_to_int:
            state :@WalkState
''', '''        state_name_body_to_int_registry:
            state :@WalkState
            name :@KernelLmx
            body :@KernelLmx
            return: int
            # 1 where the block `a.b:` answers to no method and every cell of it is a group that holds declarations alone (comments aside): a registry that the translator may read, nothing that runs
            registry:
                arena :@KernelArena state\\arena
                if: name = 0 || body = 0 || length(body) = 0U || Printer\\arena_name\\composite(arena name) != 0
                    return: 0
                letters :@char (cast: (@char) name\\storage)
                dotted :int 0
                at :size_t 1U
                while: at + 1U < length(name)
                    if: letters[at] = '.' && Text\\value\\is_word_byte(letters[at - 1U]) != 0 && Scan\\character\\is_word_start_byte(letters[at + 1U]) != 0
                        dotted := 1
                    at := at + 1U
                if: dotted = 0 || Walk\\state_sys_to_ref_lmx\\method(state name) != 0 || Walk\\state_name_to_ref_lmx\\connected(state name) != 0
                    return: 0
                cells :@@ (cast: (@@) body\\storage)
                groups :size_t 0U
                at := 0U
                while: at < length(body)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: field = Printer\\field\\comment || field = Printer\\field\\skip
                        at := at + 1U
                        continue
                    if: field != Printer\\field\\frame
                        return: 0
                    group :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                    if: group = 0 || length(group) = 0U
                        return: 0
                    inner :@@ (cast: (@@) group\\storage)
                    held :size_t 0U
                    while: held < length(group)
                        kind :int Printer\\arena_place\\field(arena inner + held)
                        if: kind != Printer\\field\\declaration && kind != Printer\\field\\record && kind != Printer\\field\\comment && kind != Printer\\field\\skip
                            return: 0
                        held := held + 1U
                    groups := groups + 1U
                    at := at + 1U
                return: (cast: (int) (groups != 0U))
        ---
        state_holder_name_body_to_int:
            state :@WalkState
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied registry')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'registry-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('registry rows written')
