# dev/k3-work/haiku/family/gen_control_calls.py (haiku, 23 Dec 2026): the acceptance program of the control and call forms,
# from CONTROL-CALLS-FORMS-20261223.md (the sentences of html/LMX_semantics 5-7, 8.2, 11.4, 17.2 and the control table, and
# html/LMX_grammar 2.6). ONE program holds one method per form (c01..c23); each returns a value that only the right order or the
# right place gives. goto is not in the books and has no cell. The run compares each value with its expected value, prints the name
# of each cell that differs and returns 1 when one differs. The control is the same program with the expected value of the first
# cell (CONTROL) changed by +1: its run must print one difference and return 1.
#   python -I -B gen_control_calls.py <tests folder>
#   writes <tests>/family/control_calls_family.lm2 and <tests>/control/control_calls_control.lm2
#   and prints: cells: N, control: 1.
import io
import os
import sys

KEY = 'control_calls'
ROOT = 'ControlCalls'
CONTROL = 'c01'

# the forms the translator of 23 December does not write yet, from its refusals on 95a739610 with tool 7f54b4715:
# nested method calls (c04, c09, c20, c21), pointers to methods (c18, c19), a named actual in a path call (c22), and declared
# values computed in the frame (c14 and c15 through Hval and Ct; c23 through b :int a + 1). The native variant leaves them out.
NOT_NATIVE_TODAY = {'c04', 'c09', 'c14', 'c15', 'c18', 'c19', 'c20', 'c21', 'c22', 'c23'}
NOT_NATIVE_GROUPS = {'Hval', 'Ct', 'Upto', 'Dupin', 'Order', 'M1', 'M2'}

# the auxiliary Structures of the program, declared before the methods, each closed by the fence ---
GROUPS = [
    ['    Tri:', '        n :int', '        return: int', '        tri:', '            if: n < 1', '                return: 0',
     '            return: n + Tri\\tri(n - 1)', '    ---'],
    ['    Abc:', '        a :int', '        b :int', '        c :int', '        return: int', '        calc:',
     '            return: a * 100 + b * 10 + c', '    ---'],
    ['    Gl:', '        a :int 6', '        return: int', '        calc:', '            return: a', '    ---'],
    ['    Gv:', '        x :int 5', '        return: int', '        calc:', '            return: x', '    ---'],
    ['    Hval:', '        return: int', '        value:', '            return: 4', '    ---'],
    ['    Ct:', '        j :int Hval()', '        return: int', '        calc:', '            return: j', '    ---'],
    ['    Dup:', '        x :int 2', '        x :int 3', '        return: int', '        calc:', '            return: (1)x', '    ---'],
    ['    M1:', '        return: int', '        value:', '            return: 1', '    ---'],
    ['    M2:', '        return: int', '        value:', '            return: 2', '    ---'],
    # a named Structure with an until postcondition: a callable whose body is that loop (LMX_semantics 1618)
    ['    Upto:', '        n :int 0', '        return: int', '        step:', '            n := n + 1', '            until: n > 2',
     '            return: n', '    ---'],
    # two inputs share the name a: (1)a := value selects the second place (LMX_semantics 1131)
    ['    Dupin:', '        a :int 1', '        a :int 2', '        return: int', '        calc:',
     '            return: (0)a * 10 + (1)a', '    ---'],
    # a left-out input whose expression names the input declared before it: declaration order (LMX_semantics 1167)
    ['    Order:', '        a :int 4', '        b :int a + 1', '        return: int', '        calc:',
     '            return: a * 10 + b', '    ---'],
]

# (method, form, statements of the method at 8 spaces, expected value); the forms in the order of the sentences
CELLS = [
    ('c01', 'if_else', ['t :int 0', 'if: 1 = 0', '    t := 1', 'else:', '    t := 2', 'return: t'], 2),
    ('c02', 'conditional_nested', ['return: 1 ? 0 ? 7 : 8 : 9'], 8),
    ('c03', 'while_zero', ['n :int 0', 'while: 0 < 0', '    n := n + 1', 'return: n'], 0),
    ('c04', 'until_once', ['n :int 0', 'loop:', '    n := n + 1', 'until: n > 0', 'return: n'], 1),
    ('c05', 'break_nearest', ['s :int 0', 'i :int 0', 'while: i < 3', '    j :int 0', '    while: j < 5', '        if: j = 2',
                              '            break', '        j := j + 1', '    s := s + j', '    i := i + 1', 'return: s'], 6),
    ('c06', 'continue_skip', ['i :int 0', 's :int 0', 'while: i < 5', '    i := i + 1', '    if: i = 3', '        continue',
                              '    s := s + i', 'return: s'], 12),
    ('c07', 'return_middle', ['n :int 0', 'while: n < 10', '    if: n = 4', '        return: n * 10', '    n := n + 1', 'return: 0'], 40),
    ('c08', 'recursion', ['return: Tri\\tri(3)'], 6),
    ('c09', 'nested_owner_places', ['t :int 3', 'inner:', '    return: t', 'return: inner()'], 3),
    ('c10', 'named_positional_mixed', ['return: Abc\\calc(a := 1, 2, 3)'], 123),
    ('c11', 'left_out_literal', ['return: Gl\\calc()'], 6),
    ('c12', 'supplied_skips_initializer', ['return: Gl\\calc(a := 9)'], 9),
    ('c13', 'graph_value', ['return: Gv\\x'], 5),
    ('c14', 'computed_declared_left_out', ['return: Ct\\calc()'], 4),
    ('c15', 'computed_declared_supplied', ['return: Ct\\calc(j := 9)'], 9),
    ('c16', 'i_name_one', ['return: Dup\\(1)x'], 3),
    ('c17', 'i_name_zero', ['return: Dup\\(0)x'], 2),
    ('c18', 'callable_pointer_first', ['p :@ @M1\\value', 'return: p()'], 1),
    ('c19', 'callable_pointer_retarget', ['p :@ @M1\\value', 'p := @M2\\value', 'return: p()'], 2),
    # until: a named Structure with until is a callable whose body is the loop (the second until cell, LMX_semantics 1618)
    ('c20', 'until_named_callable', ['return: Upto\\step()'], 3),
    # continue in an until loop: the postcondition is tested after continue (LMX_semantics 1630)
    ('c21', 'continue_in_until', ['n :int 0', 's :int 0', 'loop:', '    n := n + 1', '    if: n = 2', '        continue',
                                  '    s := s + n', 'until: n > 3', 'return: s'], 8),
    # (i)a := value meets the named actual (LMX_semantics 1131): the second of two same-name inputs
    ('c22', 'i_name_named_actual', ['return: Dupin\\calc((1)a := 9)'], 19),
    # a left-out input whose expression names the input declared before it: the order of declaration (LMX_semantics 1167)
    ('c23', 'left_out_names_first', ['return: Order\\calc()'], 45),
]


def program(control, cells=None, groups=None):
    cells = CELLS if cells is None else cells
    groups = GROUPS if groups is None else groups
    lines = ['# acceptance program %s of the control and call forms: one method per form; '
             'generated by gen_control_calls.py (haiku, 23 Dec 2026)' % ROOT]
    lines += [ROOT + ':', '    import: @layout']
    for group in groups:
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
    assert CONTROL in names
    write(os.path.join(tests, 'family', KEY + '_family.lm2'), program(control=False))
    write(os.path.join(tests, 'control', KEY + '_control.lm2'), program(control=True))
    native_cells = [c for c in CELLS if c[0] not in NOT_NATIVE_TODAY]
    native_groups = [g for g in GROUPS if g[0].strip().rstrip(':') not in NOT_NATIVE_GROUPS]
    write(os.path.join(tests, 'family', KEY + '_native_family.lm2'), program(control=False, cells=native_cells, groups=native_groups))
    write(os.path.join(tests, 'control', KEY + '_native_control.lm2'), program(control=True, cells=native_cells, groups=native_groups))
    print('native cells: %d' % len(native_cells))
    print('cells: %d, control: 1' % len(CELLS))


if __name__ == '__main__':
    main()
