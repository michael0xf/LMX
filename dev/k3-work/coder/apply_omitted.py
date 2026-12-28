"""An input left out of a call through a pointer to a signature takes the CALLED method's default (LMX_semantics 7.2: the signature is a
requirement, the DATA of the method called gives defaults), so `return: p()` goes by the method's record, as `call(code)` does. Only a call
with no actual written at all, in `return:` position, so far; other forms keep their words. Over apply_229's apply_bare.
Usage: python3 -I apply_omitted.py TREE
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


swap('''        state_slot_to_ref_lmx_bare_call:
            state :@WalkState
''', '''        # the name of a pointer to a signature with inputs, called with no actual written: what is left out takes the CALLED method's defaults
        state_slot_to_ref_lmx_omitted_call:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            target:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                head :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: head = 0 || holder = 0 || length(holder) != 0U
                    return: 0
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := head
                state\\found := 0
                type :@KernelLmx 0
                if: Walk\\state_to_int\\find(state) = 1
                    type := state\\found
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: type = 0 || Calls\\arena_type_to_int_signature\\aimed(arena type) = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                over :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                of :@KernelTypeFields (cast: (@KernelTypeFields) over\\storage)
                shape :@KernelLmx (cast: (@KernelLmx) (of\\target)@)
                cells :@@ (cast: (@@) shape\\storage)
                at :size_t 0U
                while: at < length(shape)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    if: kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                        at := at + 1U
                        continue
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: word = 0 || Printer\\arena_name_word\\equals(arena word "return") = 0
                        return: head
                    at := at + 1U
                return: 0
        ---
        state_slot_to_ref_lmx_bare_call:
            state :@WalkState
''')
swap('''                        of_field :@KernelLmx 0
                        if: by_record = 0
                            of_field := Walk\\state_slot_to_ref_lmx_field_call\\read(state inner)
''', '''                        of_field :@KernelLmx 0
                        if: by_record = 0
                            of_field := Walk\\state_slot_to_ref_lmx_field_call\\read(state inner)
                        if: by_record = 0 && of_field = 0
                            by_record := Walk\\state_slot_to_ref_lmx_omitted_call\\target(state inner)
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied omitted')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'omitted-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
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
print('omitted rows written')
