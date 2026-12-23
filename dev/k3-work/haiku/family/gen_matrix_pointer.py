# dev/k3-work/haiku/family/gen_matrix_pointer.py (haiku, 23 December 2026): the acceptance program of the pointer matrix.
# The rows, the columns and the expected values come from translator-matrix/gen_pointer_double.py (PTR_ROWS, PTR_COLS,
# ptr_decls, graph_lines), not from this file. ONE program holds every cell: each cell is a method of the root group (cNNN)
# written in the form that ptr_cell gives its column. V and A declare their places inside the method. Q points at a field of
# the holder, and each Q cell has two fields of its own (a cell writes through its pointer, so no two cells may share a field).
# I takes its places as the formals of its group and calls form; each I cell has two places of its own, declared in the run,
# for the same reason. The run compares each value with the expected one, prints the name of each cell that differs and
# returns the count capped at 1. Beside it a control: the same program with the first cell's expected value changed by +1;
# its run must print one difference and exit 1.
# A column that the table does not allow for a row (its only) is skipped silently, as no cell; a row whose exp is a refusal
# (a string beginning with refused) is listed as excluded.
#   python -I -B gen_matrix_pointer.py <tests folder>
#   writes <tests folder>/pointer_family/family.lm2 and <tests folder>/pointer_control/control.lm2
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'translator-matrix'))
import gen_pointer_double as P  # noqa: E402

KEY = 'pointer'
ROOT = 'PointerFamily'
CONTROL_CELL = 'c001'
M = '    '  # the level of the groups under the root
IND = '        '  # the level of the lines of a method and of the run


def holder_parts():
    """the holder as graph_lines gives it: its head, its four fields and the method tag beside them, and the values of the
    fields; the getters and id of graph_lines are no part of the holder, and no cell of this program reads them"""
    g = P.graph_lines()
    h, t, e = g.index(M + 'holder:'), g.index(IND + 'tag:'), g.index(M + 'getA:')
    values = {}
    for line in g[h + 1:t]:
        name, typ, value = line.split()
        assert typ == ':int' and line.startswith(IND), line
        values[name] = value
    return g[h], g[h + 1:t], g[t:e], values


def operand_values():
    """the values of opa and opb as ptr_decls gives them for the V column ('opa :int 6')"""
    values = {}
    for line in P.ptr_decls('V'):
        name, typ, value = line.split()
        if typ == ':int':
            values[name] = value
    return values


def field_names(idx):
    """the two holder fields of the Q cell number idx"""
    return 'f%03da' % idx, 'f%03db' % idx


def operand_names(idx):
    """the two places of the I cell number idx, declared in the run"""
    return 'o%03da' % idx, 'o%03db' % idx


def build_cells():
    """the cells in the order of the table (row by row, column by column), and the excluded refusals"""
    cells, excluded = [], []
    for row, _what, body, exp, only in P.PTR_ROWS:
        for col, _cw in P.PTR_COLS:
            if only is not None and col not in only:
                continue  # the table does not allow this column for the row: not a cell
            if isinstance(exp, str):
                if exp.startswith('refused'):
                    excluded.append((row, col, exp))
                    continue
                raise ValueError('expected value of %s is neither a number nor a refusal: %r' % (row, exp))
            idx = len(cells) + 1
            cells.append({'idx': idx, 'name': 'c%03d' % idx, 'col': col, 'body': body, 'exp': exp,
                          'key': '%s_%s_%s' % (KEY, row, col)})
    return cells, excluded


def cell_lines(cell):
    """the method of one cell, in the form that ptr_cell gives its column"""
    name, col, body = cell['name'], cell['col'], cell['body']
    if col == 'I':
        head = [M + name + ':', IND + 'p :@int', IND + 'qs :@int', IND + 'q :@int', IND + 'return: int', IND + 'form:']
        return head + ['            ' + b for b in body]
    if col == 'Q':
        fa, fb = field_names(cell['idx'])
        decls = [d.replace('Cell\\holder\\fa', '%s\\holder\\%s' % (ROOT, fa))
                  .replace('Cell\\holder\\fb', '%s\\holder\\%s' % (ROOT, fb)) for d in P.ptr_decls('Q')]
        assert not any('Cell' in d for d in decls), decls
    else:
        decls = P.ptr_decls(col)
    return [M + name + ':'] + [IND + d for d in decls] + [IND + b for b in body]


def holder_lines(cells, head, fields, tag, values):
    """the one holder of the program: the graph's head, fields and tag; after the four fields, two fields for each Q cell,
    with the values of the graph's fa and fb (the places that the Q cells point at)"""
    extra = []
    for c in cells:
        if c['col'] == 'Q':
            fa, fb = field_names(c['idx'])
            extra += [IND + '%s :int %s' % (fa, values['fa']), IND + '%s :int %s' % (fb, values['fb'])]
    return [head] + fields + extra + tag


def run_lines(cells, control, ov):
    """the run: the places of the I cells, then each cell's value compared with its expected one"""
    lines = [M + 'run:', IND + 'value :int 0', IND + 'failed :int 0']
    for c in cells:
        if c['col'] == 'I':
            oa, ob = operand_names(c['idx'])
            lines += [IND + '%s :int %s' % (oa, ov['opa']), IND + '%s :int %s' % (ob, ov['opb'])]
    for c in cells:
        exp = c['exp'] + (1 if control and c['name'] == CONTROL_CELL else 0)
        if c['col'] == 'I':
            oa, ob = operand_names(c['idx'])
            call = '%s\\%s\\form(@%s, @%s, @%s)' % (ROOT, c['name'], oa, oa, ob)
        else:
            call = '%s\\%s()' % (ROOT, c['name'])
        lines += [IND + 'value := ' + call,
                  IND + 'if: value != %d' % exp,
                  IND + '    Platform\\text_code\\line("differs %s", value)' % c['key'],
                  IND + '    failed := failed + 1']
    lines += [IND + 'if: failed > 0', IND + '    return: 1', IND + 'return: 0']
    return lines


def program(cells, control, holder, ov):
    head = ['# acceptance program %s of the pointer matrix (gen_pointer_double.py): one method per cell; generated by '
            'gen_matrix_pointer.py (haiku, 23 Dec 2026)' % ROOT, ROOT + ':', M + 'import: @layout', M + 'return: int']
    lines = head + holder
    for c in cells:
        lines += cell_lines(c)
    lines += run_lines(cells, control, ov)
    return '\n'.join(lines) + '\n'


def main():
    if len(sys.argv) != 2:
        sys.exit('usage: python -I -B gen_matrix_pointer.py <tests folder>')
    tests = sys.argv[1]
    cells, excluded = build_cells()
    assert CONTROL_CELL in [c['name'] for c in cells]
    head, fields, tag, values = holder_parts()
    holder = holder_lines(cells, head, fields, tag, values)
    ov = operand_values()
    fam = os.path.join(tests, KEY + '_family')
    ctl = os.path.join(tests, KEY + '_control')
    os.makedirs(fam, exist_ok=True)
    os.makedirs(ctl, exist_ok=True)
    with io.open(os.path.join(fam, 'family.lm2'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(program(cells, False, holder, ov))
    with io.open(os.path.join(ctl, 'control.lm2'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(program(cells, True, holder, ov))
    print('cells: %d, excluded: %d' % (len(cells), len(excluded)))


if __name__ == '__main__':
    main()
