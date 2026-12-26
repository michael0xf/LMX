#!/usr/bin/env python3
# A declared name keeps its meaning, also before `until:`; a name that nothing declares is refused as that (FROM-OPUS.md, 26 December 13:28). Three things:
#   1. `Walk state_closed_to_int block`, which says whether `until:` may take the block before it, asks the question of the labels (apply_labels.py,
#      state_from_code_slot_name_to_int_label declared) and no longer `is_method`: a head that the program declares is its call, whatever the body of the method holds;
#   2. in that question a record that has the build of a label is no declaration only in the CODE of the method: in the DATA above a Frame of the name always declares;
#   3. the call of a bare name that nothing declares is refused by the words «the name is not declared» (11) on both roads, where it was «A call of a method reached
#      through a path is not written yet» (15) and «a call of what is not one method of the program is not interpreted yet».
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

# 3. the call of a bare name that nothing declares
w.swap(r'''                    else:
                        state\wanted := name
                        if: state\form = 0
                            state\form_group := group
                        return: Walk\state_form_to_int\note(state "call_method" "A call of a method reached through a path is not written yet.")
''', r'''                    else:
                        state\wanted := name
                        # a bare name that nothing declares: no Structure of the levels from the method up to the root, no place that is seen
                        if: group = state\group && seen_variable = 0 && state\method != 0 && Walk\state_from_code_slot_name_to_int_label\declared(state state\method 1 step name) = 0
                            return: Walk\state_rule_to_int\refuse(state "the name is not declared")
                        if: state\form = 0
                            state\form_group := group
                        return: Walk\state_form_to_int\note(state "call_method" "A call of a method reached through a path is not written yet.")
''')
w.write()
print('applied declared: walk.lm2')

i = File(K/'interpreter.lm2')
i.swap(r'''                if: callee = 0 || callee\parent = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\state_callee_actuals_labels_to_int\handed(state callee actuals labels)
''', r'''                if: callee = 0 || callee\parent = 0
                    # a bare name that nothing declares, in the translator's words
                    undeclared :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    if: callee = 0 && undeclared != 0 && word != 0 && Printer\arena_name\composite(arena word) = 0 && Walk\state_from_code_slot_name_to_int_label\declared(undeclared undeclared\method 0 slot word) = 0 && Interpreter\state_name_to_ref_ref\visible(state word) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "the name is not declared")
                    return: Interpreter\state_rule_to_int\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\state_callee_actuals_labels_to_int\handed(state callee actuals labels)
''')
i.write()
print('applied declared: interpreter.lm2')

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
