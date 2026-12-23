# dev/k3-work/haiku/translator-matrix/gen_cells.py
# The translator matrix for int (haiku, 22 December 2026): one small LMX program per cell
# (a form of the books in a row, its operand of a kind in a column), and the manifest of
# the cells with the value the form must give. Run from any folder:
#   python -I -B gen_cells.py <folder for the cells> <folder for the manifest>
# Every cell prints `matrix value N` from its run; the runner compares N with the manifest.
# The address of a field behind a pointer is spelled @(Cell\holder\fa): the prefix @ binds before the path \
# (LMX_grammar :745 and :1116, to address its place, use @(S\p)). The two shapes @Cell\holder\fa and @holder\fa
# stay as two rows of their own (rows shape_cell and shape_rel, columns P and Q).
# Column P: the holder holds only fields of literal values, which the kernel reads as constants (walk.lm2 :7374-7387;
# the address of such a group waits: "constant_written", one line for the whole column). Column Q: the same operand
# in a graph whose holder also has a method beside the fields, so that the places are read as places (opus, 22 December).
import io, os, sys

OPS = {'a': '6', 'b': '4', 'c': '3', 'i': '2'}  # the values of the four operands

# (row key, what the row is, its expected value, the columns it is not allowed in, the operands it uses)
ROWS = [
    ('return',  'return of the operand alone',              6,    set(), 'a'),
    ('decl',    'declaration with an initial value',        6,    set(), 'a'),
    ('assign',  'assignment to a local, source = operand',  6,    set(), 'a'),
    ('if',      'if: condition is the operand',             1,    set(), 'a'),
    ('while',   'while: condition compares with the operand', 6,  set(), 'a'),
    ('neg',     'unary minus',                              -6,   set(), 'a'),
    ('pos',     'unary plus',                               6,    set(), 'a'),
    ('not',     'unary logical not',                        0,    set(), 'a'),
    ('bnot',    'unary bitwise not',                        -7,   set(), 'a'),
    ('add',     'binary +',                                 10,   set(), 'ab'),
    ('sub',     'binary -',                                 2,    set(), 'ab'),
    ('mul',     'binary *',                                 24,   set(), 'ab'),
    ('div',     'binary /',                                 1,    set(), 'ab'),
    ('mod',     'binary %',                                 2,    set(), 'ab'),
    ('pow',     'binary ** (compound sign): refused:15 until the author answers (LMX_blog/q/current/power-numeric-contract-20261222.md)', 'refused:15', set(), 'ab'),
    ('shl',     'binary <<',                                24,   set(), 'ai'),
    ('shr',     'binary >>',                                1,    set(), 'ai'),
    ('band',    'binary &',                                 4,    set(), 'ab'),
    ('bor',     'binary |',                                 6,    set(), 'ab'),
    ('bxor',    'binary ^',                                 2,    set(), 'ab'),
    ('land',    'binary && (compound sign)',                1,    set(), 'ab'),
    ('lor',     'binary ||',                                1,    set(), 'ab'),
    ('eq',      'equality = (LMX spelling)',                0,    set(), 'ab'),
    ('ne',      'inequality !=',                            1,    set(), 'ab'),
    ('lt',      'binary <',                                 0,    set(), 'ab'),
    ('le',      'binary <= (compound sign)',                0,    set(), 'ab'),
    ('gt',      'binary >',                                 1,    set(), 'ab'),
    ('ge',      'binary >=',                                1,    set(), 'ab'),
    ('cond',    'conditional ? :',                          4,    set(), 'abc'),
    ('call',    'call with the operand as the actual',      6,    set(), 'a'),
    ('index',   'index of a table by the operand',          30,   set(), 'i'),
    ('path',    'path to a field of the graph',             6,    {'L', 'V', 'I', 'P', 'Q', 'A', 'C'}, ''),
    ('preinc',  'prefix ++ (needs a place)',                7,    {'L', 'C'}, 'a'),
    ('predec',  'prefix -- (needs a place)',                5,    {'L', 'C'}, 'a'),
    ('postinc', 'postfix ++ (needs a place)',               6,    {'L', 'C'}, 'a'),
    ('postdec', 'postfix -- (needs a place)',               6,    {'L', 'C'}, 'a'),
    # html/LMX_grammar :745: prefix @ binds before postfix @, which binds before the path \; so @holder\fa is (@holder)\fa, the value of fa
    # (an int, 6), and an int has no route into a pointer declaration: refused:11. The path through @Cell is not yet written (15, sonnet)
    ('shape_cell', 'the declaration spelled @Cell\\holder\\fa (no parentheses): refused:11 (the same reading of :745; today 15, name Cell)', 'refused:11',
        {'L', 'V', 'I', 'F', 'A', 'C'}, 'a'),
    ('shape_rel',  'the declaration spelled @holder\\fa: refused:11 (@holder\\fa is (@holder)\\fa, the value of fa: int 6, no route to a pointer)', 'refused:11',
        {'L', 'V', 'I', 'F', 'A', 'C'}, 'a'),
    # the right uses beside them (opus, 23 December): the value of the field, written as a use
    ('use_rel',  'the use v :int @holder\\fa: the value of fa, 6 (html/LMX_grammar :745)', 6,
        {'L', 'V', 'I', 'F', 'A', 'C'}, 'a'),
    ('use_cell', 'the use v :int @Cell\\holder\\fa: 6 once the path through @Cell is written (15 until the share of sonnet)', 6,
        {'L', 'V', 'I', 'F', 'A', 'C'}, 'a'),
]
# the columns: what the operand is
COLS = [
    ('L', 'a literal'),
    ('V', 'a local'),
    ('I', 'an input (a formal of the method)'),
    ('F', 'a field of the graph'),
    ('P', 'a field behind a pointer, the holder of literal fields only (constant_written)'),
    ('Q', 'a field behind a pointer, the holder with a method beside the fields'),
    ('A', 'an element of an Array'),
    ('C', 'the result of a call'),
]

def operands(col):
    if col == 'L':
        return {'a': '6', 'b': '4', 'c': '3', 'i': '2'}
    if col in ('V', 'I'):
        return {'a': 'opa', 'b': 'opb', 'c': 'opc', 'i': 'opi'}
    if col == 'F':
        return {'a': 'Cell\\holder\\fa', 'b': 'Cell\\holder\\fb', 'c': 'Cell\\holder\\fc', 'i': 'Cell\\holder\\fi'}
    if col in ('P', 'Q'):
        return {'a': 'pa@', 'b': 'pb@', 'c': 'pc@', 'i': 'pi@'}
    if col == 'A':
        return {'a': 'arr[0]', 'b': 'arr[1]', 'c': 'arr[2]', 'i': 'arr[3]'}
    if col == 'C':
        return {'a': 'Cell\\getA\\value()', 'b': 'Cell\\getB\\value()', 'c': 'Cell\\getC\\value()', 'i': 'Cell\\getI\\value()'}
    raise KeyError(col)

def decls(col, row=None):
    if row in ('use_rel', 'use_cell'):
        return []  # the use rows are self-contained: their body declares the place
    if col in ('P', 'Q') and row == 'shape_cell':
        return ['pa :@int @Cell\\holder\\fa']
    if col in ('P', 'Q') and row == 'shape_rel':
        return ['pa :@int @holder\\fa']
    if col == 'V':
        return ['opa :int 6', 'opb :int 4', 'opc :int 3', 'opi :int 2']
    if col in ('P', 'Q'):
        return ['pa :@int @(Cell\\holder\\fa)', 'pb :@int @(Cell\\holder\\fb)',
                'pc :@int @(Cell\\holder\\fc)', 'pi :@int @(Cell\\holder\\fi)']
    if col == 'A':
        return ['arr :@int (cast: (@int) Memory\\count_size\\allocate(4U, sizeof(int)))',
                'arr[0] := 6', 'arr[1] := 4', 'arr[2] := 3', 'arr[3] := 2']
    return []

def body(row, o, col):
    a, b, c, i = o['a'], o['b'], o['c'], o['i']
    simple = {
        'neg': 'return: -%s' % a, 'pos': 'return: +%s' % a, 'not': 'return: !%s' % a,
        'bnot': 'return: ~%s' % a,
        'preinc': 'return: ++%s' % a, 'predec': 'return: --%s' % a,
        'postinc': 'return: %s++' % a, 'postdec': 'return: %s--' % a,
        'add': 'return: %s + %s' % (a, b), 'sub': 'return: %s - %s' % (a, b),
        'mul': 'return: %s * %s' % (a, b), 'div': 'return: %s / %s' % (a, b),
        'mod': 'return: %s %% %s' % (a, b), 'pow': 'return: %s ** %s' % (a, b),
        'shl': 'return: %s << %s' % (a, i), 'shr': 'return: %s >> %s' % (a, i),
        'band': 'return: %s & %s' % (a, b), 'bor': 'return: %s | %s' % (a, b),
        'bxor': 'return: %s ^ %s' % (a, b), 'land': 'return: %s && %s' % (a, b),
        'lor': 'return: %s || %s' % (a, b), 'eq': 'return: %s = %s' % (a, b),
        'ne': 'return: %s != %s' % (a, b), 'lt': 'return: %s < %s' % (a, b),
        'le': 'return: %s <= %s' % (a, b), 'gt': 'return: %s > %s' % (a, b),
        'ge': 'return: %s >= %s' % (a, b), 'cond': 'return: %s ? %s : %s' % (a, b, c),
        'call': 'return: Cell\\id\\form(%s)' % a,
        'path': 'return: Cell\\holder\\fa',
        'return': 'return: %s' % a,
        'shape_cell': 'return: %s' % a, 'shape_rel': 'return: %s' % a,
    }
    if row in simple:
        return [simple[row]]
    if row == 'index':
        return ['tab :@int (cast: (@int) Memory\\count_size\\allocate(4U, sizeof(int)))',
                'tab[0] := 10', 'tab[1] := 20', 'tab[2] := 30', 'tab[3] := 40',
                'return: tab[%s]' % i]
    if row == 'assign':
        return ['t :int 0', 't := %s' % a, 'return: t']
    if row == 'if':
        return ['if: %s' % a, '    return: 1', 'return: 2']
    if row == 'while':
        return ['n :int 0', 'while: n < %s' % a, '    n := n + 1', 'return: n']
    if row == 'decl':
        return ['d :int %s' % a, 'return: d']
    if row == 'use_rel':
        return ['v :int @holder\\fa', 'return: v']
    if row == 'use_cell':
        return ['v :int @Cell\\holder\\fa', 'return: v']
    raise KeyError(row)

def cell_text(row, col, what):
    o = operands(col)
    lines = []
    lines.append('# matrix cell: form %s (%s), operand of the column %s (%s); int; generated by gen_cells.py' % (row, what, col, dict(COLS)[col]))
    holder = ['    holder:', '        fa :int 6', '        fb :int 4', '        fc :int 3', '        fi :int 2']
    if col == 'Q':
        # a method beside the fields: the holder is no group of literal places alone (opus, 22 December)
        holder += ['        tag:', '            return: int', '            value:', '                return: 1']
    lines += ['Cell:', '    import: @layout', '    return: int'] + holder
    lines += ['    getA:', '        return: int', '        value:', '            return: 6',
              '    getB:', '        return: int', '        value:', '            return: 4',
              '    getC:', '        return: int', '        value:', '            return: 3',
              '    getI:', '        return: int', '        value:', '            return: 2',
              '    id:', '        ida :int', '        return: int', '        form:', '            return: ida']
    if col == 'I':
        lines += ['    calc:', '        opa :int', '        opb :int', '        opc :int', '        opi :int',
                  '        return: int', '        form:']
        ind = '            '
        call = 'Cell\\calc\\form(6, 4, 3, 2)'
    else:
        lines += ['    calc:']
        ind = '        '
        call = 'Cell\\calc()'
    for d in decls(col, row):
        lines.append(ind + d)
    for b in body(row, o, col):
        lines.append(ind + b)
    lines += ['    run:', '        value :int %s' % call,
              '        Platform\\text_code\\line("matrix value" value)', '        return: 0', '']
    return '\n'.join(lines)

def main():
    cells_dir, manifest_dir = sys.argv[1], sys.argv[2]
    os.makedirs(cells_dir, exist_ok=True)
    os.makedirs(manifest_dir, exist_ok=True)
    man = []
    n = 0
    for row, what, exp, na_cols, _ops in ROWS:
        for col, _cw in COLS:
            if col in na_cols:
                man.append((row, col, '', '', 'NA', 'not allowed by the books in this column'))
                continue
            if row == 'path' and col != 'F':
                man.append((row, col, '', '', 'NA', 'a path is a field of the graph (column F)'))
                continue
            n += 1
            # each cell in its own folder: the closure of a case takes the files of its folder that define a group it
            # names, and every cell defines Cell, so cells sharing a folder would pull in each other's Cell
            sub = '%s_%s' % (row, col)
            os.makedirs(os.path.join(cells_dir, sub), exist_ok=True)
            name = sub + '/cell.lm2'
            io.open(os.path.join(cells_dir, name), 'w', encoding='utf-8', newline='\n').write(cell_text(row, col, what))
            man.append((row, col, str(exp), name, 'RUN', what))
    # fields are split by | (a shell read with a tab would merge the empty fields)
    io.open(os.path.join(manifest_dir, 'cells.psv'), 'w', encoding='utf-8', newline='\n').write(
        'row|column|expected|file|state\n' + '\n'.join('|'.join(x[:5]) for x in man) + '\n')
    print('cells written', n, 'manifest rows', len(man))

if __name__ == '__main__':
    main()
