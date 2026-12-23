# dev/k3-work/haiku/family/gen_matrix_int.py (haiku, 23 December 2026): the acceptance family of the matrix of int, made from
# the table of translator-matrix/gen_cells.py (its ROWS, operands, decls and body). ONE program holds the cells of the columns
# L (literal), V (local), I (formal of the calc group), F (field of the graph) and C (result of a call) that the table does not
# refuse: each cell is a method of its own (cNNN); the run compares each value with the expected value of the table, prints the
# name of each cell that differs and returns 1 when one differs. The control is the same program with the expected value of the
# first cell (CONTROL_CELL) changed by +1: its run must print exactly one difference and return 1.
# The forms are those of gen_cells.cell_text and gen_family_types.py: getA..getI and id are written once in the program; the I
# cells are the methods of one calc group, whose formals are opa..opi and whose actuals are 6, 4, 3, 2; the F cells read the
# fields of one holder, one field per operand letter that the cell uses; the V cells declare opa..opi. The condition of a
# conditional is written in brackets, as in the families of gen_types and gen_family_types. A refusal row (its expected value
# is a string) is not a cell: it is listed as excluded, once for each column of this matrix that it would have a cell in, or
# once without a column when the table marks it not allowed in every column of this matrix (the shape rows).
#   python -I -B gen_matrix_int.py <tests folder>
#   writes <tests folder>/int_family/family.lm2 and <tests folder>/int_control/control.lm2 and prints one line:
#   cells: N, excluded: M
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'translator-matrix'))
import gen_cells as G  # noqa: E402

KEY = 'int'
ROOT = 'IntFamily'
CONTROL_CELL = 'c001'  # the first cell of the family
COLUMNS = ['L', 'V', 'I', 'F', 'C']  # the columns of this matrix; the pointer columns P and Q are not in it
SKIPPED_ROWS = ('use_rel', 'use_cell')  # pointer uses: not in the int matrix
LETTERS = 'abci'  # the operands of the table, in its order
ACTUALS = ', '.join(G.OPS[letter] for letter in LETTERS)  # 6, 4, 3, 2: the actuals of the calc group
ID_LINES = ['    id:', '        ida :int', '        return: int', '        form:', '            return: ida']
CALC_HEAD = ['    calc:', '        opa :int', '        opb :int', '        opc :int', '        opi :int', '        return: int']


def is_refusal(expected):
    return isinstance(expected, str) and expected.startswith('refused')


def columns_of(row, na_cols):
    """the columns of this matrix in which a row has a cell: not in na_cols; the path row is column F only (gen_cells.main)"""
    return [col for col in COLUMNS if col not in na_cols and not (row == 'path' and col != 'F')]


def plan():
    """the cells in the order of the table, and the excluded entries (row, column or None, expected, what)"""
    cells, excluded = [], []
    for row, what, expected, na_cols, _ops in G.ROWS:
        if row in SKIPPED_ROWS:
            continue
        cols = columns_of(row, na_cols)
        if is_refusal(expected):
            for col in cols or [None]:
                excluded.append((row, col, expected, what))
        else:
            cells += [(row, col, expected, what) for col in cols]
    return cells, excluded


def to_root(line, n):
    """a line of cell n with the names of the program: its own field of the holder, then the name of the group"""
    for letter in LETTERS:
        line = line.replace('Cell\\holder\\f' + letter, '%s\\holder\\f%03d%s' % (ROOT, n, letter))
    return line.replace('Cell\\', ROOT + '\\')


def body_of(row, col, n):
    o = G.operands(col)
    if row == 'cond':  # the condition in brackets, as the family templates write it
        lines = ['return: (%s) ? %s : %s' % (o['a'], o['b'], o['c'])]
    else:
        lines = list(G.body(row, o, col))
    return [to_root(line, n) for line in lines]


def holder_of(col, n, body):
    """the fields of the holder that cell n reads: one per operand letter, with the value the table gives it"""
    if col != 'F':
        return []
    text = '\n'.join(body)
    return ['        f%03d%s :int %s' % (n, letter, G.OPS[letter]) for letter in LETTERS
            if '%s\\holder\\f%03d%s' % (ROOT, n, letter) in text]


def getter_lines():
    out = []
    for letter, name in zip(LETTERS, ['getA', 'getB', 'getC', 'getI']):
        out += ['    %s:' % name, '        return: int', '        value:', '            return: %s' % G.OPS[letter]]
    return out


def program(cells, control):
    holder, roots, calcs, runs = [], [], [], []
    for n, (row, col, expected, what) in enumerate(cells, 1):
        name = 'c%03d' % n
        body = body_of(row, col, n)
        holder += holder_of(col, n, body)
        if col == 'I':
            calcs += ['        %s:' % name] + ['            ' + line for line in body]
            call = '%s\\calc\\%s(%s)' % (ROOT, name, ACTUALS)
        else:
            roots += ['    %s:' % name] + ['        ' + line for line in G.decls(col, row) + body]
            call = '%s\\%s()' % (ROOT, name)
        exp = expected + (1 if control and name == CONTROL_CELL else 0)
        runs += ['        value := %s' % call,
                 '        if: value != %d' % exp,
                 '            Platform\\text_code\\line("differs %s_%s_%s", value)' % (KEY, row, col),
                 '            failed := failed + 1']
    lines = ['# acceptance program %s of the matrix of %s: one method per cell; generated by gen_matrix_int.py (haiku, 23 Dec 2026)'
             % (ROOT, KEY), '%s:' % ROOT, '    import: @layout', '    return: int', '    holder:'] + holder
    lines += getter_lines() + ID_LINES + CALC_HEAD + calcs + roots
    lines += ['    run:', '        value :int 0', '        failed :int 0'] + runs
    lines += ['        if: failed > 0', '            return: 1', '        return: 0', '']
    return '\n'.join(lines)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    if len(sys.argv) != 2:
        sys.exit('usage: python -I -B gen_matrix_int.py <tests folder>')
    tests = sys.argv[1]
    cells, excluded = plan()
    assert CONTROL_CELL in ['c%03d' % n for n in range(1, len(cells) + 1)]
    write(os.path.join(tests, KEY + '_family', 'family.lm2'), program(cells, control=False))
    write(os.path.join(tests, KEY + '_control', 'control.lm2'), program(cells, control=True))
    print('cells: %d, excluded: %d' % (len(cells), len(excluded)))


if __name__ == '__main__':
    main()
