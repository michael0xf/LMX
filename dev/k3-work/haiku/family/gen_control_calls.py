# dev/k3-work/haiku/family/gen_control_calls.py (haiku, 23 Dec 2026): the acceptance programs of the control and call forms,
# from CONTROL-CALLS-FORMS-20261223.md and the book (html/LMX_semantics 5-7, 8.2, 11.4, 17.2 and the control table; html/LMX_grammar 2.6).
# FAMILY: the cells that hold on the pair 95a739610 (tool 7f54b4715), one method per form, with its control: the same program with the
# expected value of CONTROL changed by +1; its run must print one difference and return 1.
# SINGLE: each form the tool does not write yet, one row per form with only its own groups; the tool refuses it with the words of
# its refusal (refused:15). c23 (a declared value that names another input) leaves with join125 and is not in this table.
#   python -I -B gen_control_calls.py <tests folder>
#   writes <tests>/family/control_calls_family.lm2, <tests>/control/control_calls_control.lm2 and
#   <tests>/single/control_calls_single_cNN.lm2 for each single row; prints the counts.
import io
import os
import sys

KEY = 'control_calls'
ROOT = 'ControlCalls'
CONTROL = 'c01'

# the forms the tool does not write yet, one row each (refused):
# c14 and c15 hold in the family, since Hval is called through its method value
SINGLE = {'c04', 'c09', 'c18', 'c19', 'c20', 'c21', 'c22', 'c23', 'c24'}

# the named Structures of the program, in the order of the file; each with its name
GROUPS = [
    ('Tri', ['    Tri:', '        n :int', '        return: int', '        tri:', '            if: n < 1', '                return: 0',
             '            return: n + Tri\\tri(n - 1)', '    ---']),
    ('Abc', ['    Abc:', '        a :int', '        b :int', '        c :int', '        return: int', '        calc:',
             '            return: a * 100 + b * 10 + c', '    ---']),
    ('Gl', ['    Gl:', '        a :int 6', '        return: int', '        calc:', '            return: a', '    ---']),
    ('Gv', ['    Gv:', '        x :int 5', '        return: int', '        calc:', '            return: x', '    ---']),
    ('Dup', ['    Dup:', '        x :int 2', '        x :int 3', '        return: int', '        calc:', '            return: (1)x', '    ---']),
    ('Hval', ['    Hval:', '        return: int', '        value:', '            return: 4', '    ---']),
    ('Ct', ['    Ct:', '        j :int Hval\\value()', '        return: int', '        calc:', '            return: j', '    ---']),
    ('M1', ['    M1:', '        return: int', '        value:', '            return: 1', '    ---']),
    ('M2', ['    M2:', '        return: int', '        value:', '            return: 2', '    ---']),
    # a named Structure with an until postcondition: its body is the loop, an ordinary call executes it (LMX_semantics 1618);
    # the body is the deeper block after the scalar `return: int`, closed by `until:` at the level of the block (LMX_grammar 459, 557, 593)
    ('Upto', ['    Upto:', '        q :@int', '        step:', '            q@ := q@ + 1', '            until: q@ > 2',
              '    ---']),
    ('Dupin', ['    Dupin:', '        a :int 1', '        a :int 2', '        return: int', '        calc:',
               '            return: (0)a * 10 + (1)a', '    ---']),
    ('Order', ['    Order:', '        a :int 4', '        b :int a + 1', '        return: int', '        calc:', '            return: a * 10 + b', '    ---']),
    # an unread initial value leaves no trace: Mark keeps a pointer input and an unread declared value that would write it
    ('Mark', ['    Mark:', '        q :@int', '        one:', '            q@ := q@ + 1', '            return: 1', '        j :int one()', '        return: int', '        calc:', '            return: 7', '    ---']),
]

# the groups each cell needs: a group is written only when a cell of the program uses it
NEEDS = {
    'c08': ['Tri'], 'c10': ['Abc'], 'c11': ['Gl'], 'c12': ['Gl'], 'c13': ['Gv'], 'c16': ['Dup'], 'c17': ['Dup'],
    'c14': ['Hval', 'Ct'], 'c15': ['Hval', 'Ct'], 'c18': ['M1'], 'c19': ['M1', 'M2'], 'c20': ['Upto'], 'c22': ['Dupin'], 'c23': ['Order'], 'c24': ['Mark'],
}

# (method, form, statements of the method at 8 spaces, expected value)
CELLS = [
    ('c01', 'if_else', ['t :int 0', 'if: 1 = 0', '    t := 1', 'else:', '    t := 2', 'return: t'], 2),
    ('c02', 'conditional_nested', ['return: 1 ? 0 ? 7 : 8 : 9'], 8),
    ('c03', 'while_zero', ['n :int 0', 'while: 0 < 0', '    n := n + 1', 'return: n'], 0),
    # an anonymous until body: the deeper block after the scalar `n :int 0`, closed by `until:` at its level
    ('c04', 'until_once', ['n :int 0', '---', '    n := n + 1', 'until: n > 0', 'return: n'], 1),
    ('c05', 'break_nearest', ['s :int 0', 'i :int 0', 'while: i < 3', '    j :int 0', '    while: j < 5', '        if: j = 2',
                              '            break', '        j := j + 1', '    s := s + j', '    i := i + 1', 'return: s'], 6),
    ('c06', 'continue_skip', ['i :int 0', 's :int 0', 'while: i < 5', '    i := i + 1', '    if: i = 3', '        continue',
                              '    s := s + i', 'return: s'], 12),
    ('c07', 'return_middle', ['n :int 0', 'while: n < 10', '    if: n = 4', '        return: n * 10', '    n := n + 1', 'return: 0'], 40),
    ('c08', 'recursion', ['return: Tri\\tri(3)'], 6),
    # a nested method is described in DATA, before the first line of CODE (`return: inner()` is the first line of CODE)
    ('c09', 'nested_owner_places', ['t :int 3', 'inner:', '    return: t', 'return: inner()'], 3),
    ('c10', 'named_positional_mixed', ['return: Abc\\calc(a := 1, 2, 3)'], 123),
    ('c11', 'left_out_literal', ['return: Gl\\calc()'], 6),
    ('c12', 'supplied_skips_initializer', ['return: Gl\\calc(a := 9)'], 9),
    ('c13', 'graph_value', ['return: Gv\\x'], 5),
    ('c14', 'computed_declared_left_out', ['return: Ct\\calc()'], 4),
    ('c15', 'computed_declared_supplied', ['return: Ct\\calc(j := 9)'], 9),
    ('c16', 'i_name_one', ['return: Dup\\(1)x'], 3),
    ('c17', 'i_name_zero', ['return: Dup\\(0)x'], 2),
    ('c18', 'callable_pointer_first', ['p :@ @(M1\\value)', 'return: p()'], 1),
    ('c19', 'callable_pointer_retarget', ['p :@ @(M1\\value)', 'p := @(M2\\value)', 'return: p()'], 2),
    ('c20', 'until_named_callable', ['n :int 0', 'Upto\\step(@n)', 'return: n'], 3),
    ('c21', 'continue_in_until', ['n :int 0', 's :int 0', '---', '    n := n + 1', '    if: n = 2', '        continue', '    s := s + n',
                                  'until: n > 3', 'return: s'], 8),
    ('c22', 'i_name_named_actual', ['return: Dupin\\calc((1)a := 9)'], 19),
    ('c23', 'left_out_names_first', ['return: Order\\calc()'], 45),
    # an unread left-out input whose initial value would leave a trace: not computed (the author's ruling, 23 December, 10:21)
    ('c24', 'unread_left_out_no_trace', ['n :int 0', 'Mark\\calc(@n)', 'return: n'], 0),
]


def groups_for(cells):
    needed = set()
    for name, _form, _body, _exp in cells:
        needed.update(NEEDS.get(name, []))
    return [lines for gname, lines in GROUPS if gname in needed]


def program(cells, control):
    lines = ['# acceptance program %s of the control and call forms: one method per form; '
             'generated by gen_control_calls.py (haiku, 23 Dec 2026)' % ROOT]
    lines += [ROOT + ':', '    import: @layout']
    for group in groups_for(cells):
        lines += group
    lines += ['    return: int']
    for name, _form, body, _exp in cells:
        lines.append('    %s:' % name)
        lines += ['        ' + b for b in body]
    lines += ['    run:', '        value :int 0', '        failed :int 0']
    for name, form, _body, exp in cells:
        e = exp + (1 if control and name == CONTROL else 0)
        key = '%s_%s' % (KEY, form)
        lines += ['        value := %s\\%s()' % (ROOT, name),
                  '        if: value != %d' % e,
                  '            Platform\\text_code\\line("differs %s", value)' % key,
                  '            failed := failed + 1']
    lines += ['        if: failed > 0', '            return: 1', '        return: 0', '']
    return '\n'.join(lines)


def single_program(cell):
    name, form, body, exp = cell
    lines = ['# single row of the control and call forms: %s; '
             'generated by gen_control_calls.py (haiku, 23 Dec 2026)' % form]
    lines += [ROOT + ':', '    import: @layout']
    for group in groups_for([cell]):
        lines += group
    lines += ['    return: int', '    %s:' % name]
    lines += ['        ' + b for b in body]
    lines += ['    run:', '        value :int %s\\%s()' % (ROOT, name),
              '        Platform\\text_code\\line("matrix value", value)', '        if: value != %d' % exp, '            return: 1', '        return: 0', '']
    return '\n'.join(lines)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    if len(sys.argv) != 2:
        sys.exit('usage: python -I -B gen_control_calls.py <tests folder>')
    tests = sys.argv[1]
    names = [c[0] for c in CELLS]
    assert len(names) == len(set(names)), 'the method names must be unique'
    assert CONTROL in names and SINGLE <= set(names)
    family = [c for c in CELLS if c[0] not in SINGLE]
    singles = [c for c in CELLS if c[0] in SINGLE]
    write(os.path.join(tests, 'family', KEY + '_family.lm2'), program(family, control=False))
    write(os.path.join(tests, 'control', KEY + '_control.lm2'), program(family, control=True))
    for cell in singles:
        write(os.path.join(tests, 'single', '%s_single_%s.lm2' % (KEY, cell[0])), single_program(cell))
    print('family cells: %d, control: 1, singles: %d' % (len(family), len(singles)))


if __name__ == '__main__':
    main()
