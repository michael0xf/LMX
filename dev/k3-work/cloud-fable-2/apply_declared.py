#!/usr/bin/env python3
# A declared name keeps its meaning, also before `until:`; a name that nothing declares is told as that (FROM-OPUS.md, 26 December 13:28). Three things:
#   1. `Walk state_closed_to_int block`, which says whether `until:` may take the block before it, asks the question of the labels (apply_labels.py,
#      state_from_code_slot_name_to_int_label declared) and no longer `is_method`: a head that the program declares is its call, whatever the body of the method holds;
#   2. in that question a record that has the build of a label is no declaration only in the CODE of the method: in the DATA above a Frame of the name always declares;
#   3. the words of a refused call of a name (Walk state_group_name_to_ref_char sentence; mac, 25 December) say «The program has no method of this name.» also where the
#      only cell of that name in the program is the refused call itself, a head with a block: it was «A call of a method reached through a path is not written yet.»,
#      for the call counted as a declaration of its own name. The number of the refusal (15) and the interpreter's words stay.
# After apply_restart.py and apply_labels.py:    python3 -I apply_declared.py TREE
# Every place is found by its text and must stand there once: where it does not, the script stops and nothing of that file is written.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1]); K = TREE/'lmx-dev/kernel-3/kernel'


class File:
    def __init__(self, path):
        self.path = path
        raw = path.read_bytes()
        self.nl = '\r\n' if b'\r\n' in raw else '\n'
        self.s = raw.decode('utf-8').replace('\r\n', '\n')

    def swap(self, old, new):
        assert self.s.count(old) == 1, (self.path.name, self.s.count(old), old[:90])
        self.s = self.s.replace(old, new)

    def write(self):
        self.path.write_bytes(self.s.replace('\n', self.nl).encode('utf-8'))


w = File(K/'walk.lm2')

# 1. the block that `until:` may take
w.swap(r'''                # a head that names a method the program sees is its call: the levels of the method up to the root, the root's own cells past the kernel's; the block itself is no method of its name
                level :@KernelLmx state\method
                while: level != 0
                    cells :@@ (cast: (@@) level\storage)
                    at :size_t 0U
                    if: level\parent = 0
                        at := state\arena\system_end
                    while: at < length(level)
                        if: cells + at != slot && Printer\arena_place\field(arena cells + at) = Printer\field\frame && Names\arena_slot\lookup(arena cells + at) = head && UnitDeclarations\arena_slot_to_int\is_method(state\arena cells + at) != 0
                            return: 0
                        at := at + 1U
                    level := level\parent
                return: 1
''', r'''                # a head that the program declares is its call («A declared name keeps its meaning», LMX_semantics #transfer-labels), whatever the body of what it names holds:
                # the question that the labels ask
                if: Walk\state_from_code_slot_name_to_int_label\declared(state state\method 1 slot head) != 0
                    return: 0
                return: 1
''')

# 2. a record with the build of a label is a statement only in the CODE
w.swap(r'''                        if: cells + at != slot && Printer\arena_place\field(arena cells + at) = Printer\field\frame && Names\arena_slot\lookup(arena cells + at) = name && Walk\state_list_at_to_int_label\built(state level at) = 0
                            return: 1
''', r'''                        if: cells + at != slot && Printer\arena_place\field(arena cells + at) = Printer\field\frame && Names\arena_slot\lookup(arena cells + at) = name && (code = 0 || level != from || Walk\state_list_at_to_int_label\built(state level at) = 0)
                            return: 1
''')

# 3. the words of a refused call of a name: the call itself does not declare its name
w.swap(r'''                    else:
                        state\wanted := name
                        if: state\form = 0
                            state\form_group := group
                        return: Walk\state_form_to_int\note(state "call_method" "A call of a method reached through a path is not written yet.")
''', r'''                    else:
                        state\wanted := name
                        if: state\form = 0
                            state\form_group := group
                            state\form_slot := step
                        return: Walk\state_form_to_int\note(state "call_method" "A call of a method reached through a path is not written yet.")
''')
w.swap(r"""                if: Walk\arena_level_name_to_int\declared_below(arena top_level name) != 0
                    return: "A call of a method reached through a path is not written yet."
                return: "The program has no method of this name."
""", r"""                if: Walk\arena_level_name_slot_to_int\declared_else(arena top_level name state\form_slot) != 0
                    return: "A call of a method reached through a path is not written yet."
                return: "The program has no method of this name."
""")
w.swap(r"""        # how many operands a list holds: a Mix mark of a string and a comment are superstructures, which the base passes over
        arena_list_to_size_t:
""", r"""        # 1 where the name stands at this level or at one below it that it owns, in a cell other than the one at slot (the refused call, which declares nothing)
        arena_level_name_slot_to_int:
            arena :@KernelArena
            level :@KernelLmx
            name :@KernelLmx
            slot :@@
            return: int
            declared_else:
                cells :@@ (cast: (@@) level\storage)
                at :size_t 0U
                while: at < length(level)
                    if: cells + at != slot && Names\arena_slot\lookup(arena cells + at) = name
                        return: 1
                    held :@@ cells + at
                    if: held@ != 0 && Records\value\type_of((cast: (@byte) held@)) = Types\arena_to_ref_lmx\structure(arena)
                        inner :@KernelLmx (cast: (@KernelLmx) held@)
                        if: inner\parent = level && Walk\arena_level_name_slot_to_int\declared_else(arena inner name slot) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        # how many operands a list holds: a Mix mark of a string and a comment are superstructures, which the base passes over
        arena_list_to_size_t:
""")
w.write()
print('applied declared: walk.lm2')

f = File(K/'layout.lm2')
f.swap("""            form_group :@KernelLmx
""", """            form_group :@KernelLmx
            # the cell of the call whose refusal is told: it does not declare the name it calls
            form_slot :@@
""")
f.write()
print('applied declared: layout.lm2')

# ---------------------------------------------------------------- the programs of the checks and their rows: a row of a name that the table holds already is replaced
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE/'declared-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1].split('/')[-1]
    part = 'programs' if r.split('\t')[1].startswith('../programs/') else 'tests'
    if (HERE/'kernel-3'/part/f).is_file():
        (TREE/'lmx-dev/kernel-3'/part/f).write_bytes((HERE/'kernel-3'/part/f).read_bytes().replace(b'\r\n', b'\n'))
    assert (TREE/'lmx-dev/kernel-3'/part/f).is_file(), f
p = TREE/'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
mine = {r.split('\t')[0]: r for r in rows}
lines = [mine.pop(l.split('\t')[0], l) for l in lines]
lines += [r for r in rows if r.split('\t')[0] in mine]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('declared rows written:', len(rows))
