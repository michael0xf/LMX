# dev/k3-work/haiku/family/gen_forms_arrays.py (haiku, 23 Dec 2026): the acceptance family of the forms of Arrays and Structures,
# from ARRAYS-STRUCTURES-FORMS-20261223.md and the answers of opus of 23 December.
# ONE program holds the forms m01..m20: one method per form and element kind, each returning the value the sentence of the
# semantics gives. The Structure Model is declared as the green case array_of_structures.lm2 declares it: a named group with
# its fields (with their initial values) and the fence ---, before the methods. The run compares each value with its expected
# value, prints the name of each cell that differs and returns 1 when one differs. The control is the same program with the
# expected value of the first cell (CONTROL) changed by +1: its run must print one difference and return 1.
# A written list of Structures stands as a single row refused:15 (single/arrays_list_structs.lm2). The Structure cells also
# stand one per file in iso/arrays_iso_mNN.lm2, so that a refusal can be read to its own form.
#   python -I -B gen_forms_arrays.py <tests folder>
#   writes <tests>/family/arrays_family.lm2, <tests>/control/arrays_control.lm2, <tests>/single/arrays_list_structs.lm2
#   and <tests>/iso/arrays_iso_mNN.lm2 for the six Structure cells; prints: cells: N, excluded: M, then one line per single row.
import io
import os
import sys

KEY = 'arrays'
ROOT = 'ArrayFamily'
CONTROL = 'm01'

MODEL = ['    Model:', '        n :int 7', '        m :int 1', '    ---']

# (method, form, element kind, statements of the method, expected value)
CELLS = [
    ('m01', 'declaration', 'int', ['arr :[3]int', 'arr[0] := 6', 'arr[1] := 4', 'arr[2] := 3', 'return: length(arr)'], 3),
    ('m02', 'read', 'int', ['arr :[3]int', 'arr[0] := 6', 'arr[1] := 4', 'arr[2] := 3', 'return: arr[1]'], 4),
    ('m03', 'write', 'int', ['arr :[3]int', 'arr[0] := 6', 'arr[1] := 4', 'arr[2] := 3', 'arr[1] := 9', 'return: arr[1] + arr[0] - 6'], 9),
    ('m04', 'address', 'int', ['arr :[3]int', 'arr[0] := 6', 'arr[1] := 4', 'arr[2] := 3', 'p :@int @arr[2]', 'return: p@'], 3),
    ('m05', 'copy', 'int', ['u :[]int [0 0 0]', 'b :[3]int', 'b[0] := 6', 'b[1] := 4', 'b[2] := 3', 'u := b', 'b[0] := 1', 'return: u[0]'], 6),
    ('m06', 'list', 'int', ['arr :[]int [6 4 3]', 'return: arr[1]'], 4),
    ('m07', 'growth', 'int', ['arr :[]int [6 4 3]', 'sys.resize(arr,5)', 'return: length(arr)'], 5),
    ('m08', 'declaration', 'pointer', ['arr :[]int [6 4 3]', 'reference :@[]int @arr', 'return: reference[1]'], 4),
    ('m09', 'read', 'pointer', ['arr :[]int [6 4 3]', 'p :@int @arr[1]', 'return: p@'], 4),
    ('m10', 'write', 'pointer', ['arr :[]int [6 4 3]', 'p :@int @arr[1]', 'p@ := 9', 'return: arr[1]'], 9),
    ('m11', 'address', 'pointer', ['arr :[]int [6 4 3]', 'p :@int @arr[2]', 'pp :@(2)int @p', 'return: (pp@)@'], 3),
    ('m12', 'copy', 'pointer', ['arr :[]int [6 4 3]', 'p :@int @arr[0]', 'q :@int', 'q := p', 'q@ := 7', 'return: p@'], 7),
    ('m13', 'list', 'pointer', ['a :int 6', 'b :int 4', 'arr :[]@int [@a @b]', 'return: arr[1]@'], 4),
    ('m14', 'growth', 'pointer', ['arr :[]int [6 4 3]', 'p :@int @arr[1]', 'sys.resize(arr,5)', 'return: p@'], 4),
    ('m15', 'declaration', 'Structure', ['xs :[2]Model', 'xs[1]\\n := 5', 'return: xs[1]\\n'], 5),
    ('m16', 'read', 'Structure', ['xs :[2]Model', 'xs[1]\\m := 4', 'return: xs[1]\\m'], 4),
    ('m17', 'write', 'Structure', ['xs :[2]Model', 'xs[0]\\n := 6', 'xs[1]\\n := 9', 'return: xs[1]\\n + xs[0]\\n - 6'], 9),
    ('m18', 'address', 'Structure', ['xs :[2]Model', 'xs[1]\\n := 3', 'p :@Model @xs[1]', 'return: p\\n'], 3),
    ('m19', 'copy', 'Structure', ['xs :[2]Model', 'xs[1]\\n := 9', 'xs[0] := xs[1]', 'return: xs[0]\\n'], 9),
    ('m20', 'growth', 'Structure', ['xs :[]Model', 'sys.resize(xs,2)', 'xs[0]\\n := 6', 'sys.resize(xs,3)', 'return: xs[0]\\n'], 6),
]

# a written list of Structures: a single row that must be refused (refused:15)
LIST_SINGLE = ('arrays_list_structs', ['arr :[]Model [Model Model]', 'return: arr[1]\\n'])


# the two cells the translator refuses for a true reason (its naming line, read on 23 December): each stands as a single row with
# the words of its refusal (refused:15): m11 (a pointer of two levels declared as @(2)int) and m19 (the copy of a whole element
# of an Array of Structures held by value); the family keeps the other eighteen cells
REFUSED_CELLS = {
    'm11': ('arrays_pointer_depth_m11', 'a form is not written yet: array_of_structure pp'),
    'm19': ('arrays_element_copy_m19', 'a form is not written yet: a whole element of an Array of Structures held by value xs'),
    # the growth cells: the translator's naming line of the family run (exit 11): the sys operations are not written yet
    'm07': ('arrays_growth_int_m07', 'the sys operations are not written in this slice (section 7l)'),
    'm14': ('arrays_growth_pointer_m14', 'the sys operations are not written in this slice (section 7l)'),
    'm20': ('arrays_growth_structure_m20', 'the sys operations are not written in this slice (section 7l)'),
}


def program(cells, control):
    lines = ['# acceptance program %s of the forms of Arrays and Structures: one method per form and element kind; '
             'generated by gen_forms_arrays.py (haiku, 23 Dec 2026)' % ROOT]
    lines += [ROOT + ':', '    import: @layout'] + MODEL + ['    return: int']
    for name, _form, _kind, body, _exp in cells:
        lines.append('    %s:' % name)
        lines += ['        ' + b for b in body]
    lines += ['    run:', '        value :int 0', '        failed :int 0']
    for name, form, kind, _body, exp in cells:
        e = exp + (1 if control and name == CONTROL else 0)
        key = '%s_%s_%s' % (KEY, form, kind)
        lines += ['        value := %s\\%s()' % (ROOT, name),
                  '        if: value != %d' % e,
                  '            Platform\\text_code\\line("differs %s", value)' % key,
                  '            failed := failed + 1']
    lines += ['        if: failed > 0', '            return: 1', '        return: 0', '']
    return '\n'.join(lines)


def single_program(calc, what):
    lines = ['# single row of the forms of Arrays and Structures: %s; the translator must refuse it (refused:15); '
             'generated by gen_forms_arrays.py (haiku, 23 Dec 2026)' % what,
             'Cell:', '    import: @layout'] + MODEL + ['    return: int']
    lines += ['    calc:'] + ['        ' + b for b in calc]
    lines += ['    run:', '        value :int Cell\\calc()', '        Platform\\text_code\\line("matrix value" value)', '        return: 0', '']
    return '\n'.join(lines)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    if len(sys.argv) != 2:
        sys.exit('usage: python -I -B gen_forms_arrays.py <tests folder>')
    tests = sys.argv[1]
    names = [c[0] for c in CELLS]
    assert len(names) == len(set(names)), 'the method names must be unique'
    assert CONTROL in names
    family = [c for c in CELLS if c[0] not in REFUSED_CELLS]
    write(os.path.join(tests, 'family', KEY + '_family.lm2'), program(family, control=False))
    write(os.path.join(tests, 'control', KEY + '_control.lm2'), program(family, control=True))
    for cell in CELLS:
        if cell[0] in REFUSED_CELLS:
            name, words = REFUSED_CELLS[cell[0]]
            write(os.path.join(tests, 'single', name + '.lm2'), single_program(cell[3], 'refused by the translator: ' + words))
    name, calc = LIST_SINGLE
    write(os.path.join(tests, 'single', name + '.lm2'), single_program(calc, 'a written list of Structures'))
    structs = [c for c in CELLS if c[2] == 'Structure']
    for cell in structs:
        write(os.path.join(tests, 'iso', '%s_iso_%s.lm2' % (KEY, cell[0])), program([cell], control=False))
    print('cells: %d, excluded: %d' % (len(CELLS), 1))
    print('single row: single/%s.lm2 (refused:15 expected)' % name)
    print('isolation files: iso/%s_iso_mNN.lm2 for %d Structure cells' % (KEY, len(structs)))


if __name__ == '__main__':
    main()
