#!/usr/bin/env python3
# test_move_names.py (mac-haiku, 29 December 2026): checks move_names.py on small files in a scratch folder (nothing in the repository).
#   python3 -B test_move_names.py [SCRATCH_DIR]
import csv
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
SCRIPT = HERE / 'move_names.py'
DEFAULT_SCRATCH = '/private/tmp/claude-501/s/431164140249/scratchpad'

DEMO = ('Demo:\n    first := @remember\n    accumulate:\n        x :int 2\n    remember:\n        y :int 3\n'
        '    return: int\nend: Demo\n')
DEMO_OUT = ('Demo:\n    accumulate:\n        x :int 2\n    remember:\n        y :int 3\n'
            '    first := @remember\n    return: int\nend: Demo\n')

TWO = ('Demo:\n    a := @r1\n    b := @r2\n    r1:\n        v :int 1\n    r2:\n        w :int 2\n')
TWO_OUT = ('Demo:\n    r1:\n        v :int 1\n    a := @r1\n    r2:\n        w :int 2\n    b := @r2\n')


def table(path, rows):
    header = ['file', 'naming_line', 'naming_text', 'decl_line', 'decl_text', 'dangerous', 'by_index', 'outer_binding', 'note',
              'data_body', 'class']
    with open(path, 'w', encoding='utf-8', newline='') as handle:
        writer = csv.writer(handle, delimiter='\t', lineterminator='\n')
        writer.writerow(header)
        for row in rows:
            row = list(row)
            if len(row) == 9:
                row += ['data', 'A']  # the older rows of these tests are data lines of class A
            writer.writerow(row + [''] * (len(header) - len(row)))


def run(args):
    return subprocess.run([sys.executable, '-B', str(SCRIPT)] + args, capture_output=True, text=True)


def check(label, cond):
    print(('PASS ' if cond else 'FAIL ') + label)
    if not cond:
        raise SystemExit(1)


def main():
    scratch = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SCRATCH)
    work = pathlib.Path(tempfile.mkdtemp(prefix='nameorder-test-', dir=str(scratch)))
    # 1. one move, dry run then write
    f = work / 'demo.lm2'
    f.write_text(DEMO, encoding='utf-8')
    t = work / 'one.tsv'
    table(t, [['demo.lm2', '2', '    first := @remember', '5', '    remember:', 'no', 'no', 'no', 'model']])
    r = run(['--root', str(work), str(t)])
    check('dry run exits 0', r.returncode == 0)
    check('dry run changes nothing', f.read_text(encoding='utf-8') == DEMO)
    check('dry run reports one move', 'moved 1' in r.stdout)
    r = run(['--root', str(work), str(t), '--write'])
    check('write exits 0', r.returncode == 0)
    check('the naming line is under its declaration', f.read_text(encoding='utf-8') == DEMO_OUT)
    # 2. two moves in one file, numbers of the original file
    g = work / 'two.lm2'
    g.write_text(TWO, encoding='utf-8')
    t2 = work / 'two.tsv'
    table(t2, [['two.lm2', '2', '    a := @r1', '4', '    r1:', 'no', 'no', 'no', ''],
               ['two.lm2', '3', '    b := @r2', '6', '    r2:', 'yes', 'no', 'no', '']])
    r = run(['--root', str(work), str(t2), '--write'])
    check('two moves exit 0', r.returncode == 0)
    check('two moves land under their declarations', g.read_text(encoding='utf-8') == TWO_OUT)
    # 3. CRLF file keeps its line endings
    h = work / 'crlf.lm2'
    h.write_bytes(DEMO.replace('\n', '\r\n').encode('utf-8'))
    t3 = work / 'crlf.tsv'
    table(t3, [['crlf.lm2', '2', '    first := @remember', '5', '    remember:', 'no', 'no', 'no', '']])
    r = run(['--root', str(work), str(t3), '--write'])
    check('CRLF file: written with CRLF', h.read_bytes() == DEMO_OUT.replace('\n', '\r\n').encode('utf-8'))
    # 4. no final newline
    k = work / 'nonl.lm2'
    k.write_text(DEMO.rstrip('\n'), encoding='utf-8')
    t4 = work / 'nonl.tsv'
    table(t4, [['nonl.lm2', '2', '    first := @remember', '5', '    remember:', 'no', 'no', 'no', '']])
    r = run(['--root', str(work), str(t4), '--write'])
    check('no final newline is kept', k.read_text(encoding='utf-8') == DEMO_OUT.rstrip('\n'))
    # 5. a text that differs: refused, the file is not written
    m = work / 'stale.lm2'
    m.write_text(DEMO, encoding='utf-8')
    t5 = work / 'stale.tsv'
    table(t5, [['stale.lm2', '2', '    first := @other', '5', '    remember:', 'no', 'no', 'no', '']])
    r = run(['--root', str(work), str(t5), '--write'])
    check('a stale naming text is refused', 'refused 1' in r.stdout and r.returncode == 1)
    check('a refused file is not written', m.read_text(encoding='utf-8') == DEMO)
    # 6. a level read by index, and a binding to the outer declaration: held, not moved
    n = work / 'held.lm2'
    n.write_text(DEMO, encoding='utf-8')
    t6 = work / 'held.tsv'
    table(t6, [['held.lm2', '2', '    first := @remember', '5', '    remember:', 'no', 'yes', 'no', 'fable_pc'],
               ['held.lm2', '2', '    first := @remember', '5', '    remember:', 'no', 'no', 'yes', 'opus']])
    r = run(['--root', str(work), str(t6), '--write'])
    check('held moves: nothing written', n.read_text(encoding='utf-8') == DEMO and 'held 2' in r.stdout)
    # 7. the declaration is not moved and the block end is found by indentation (a comment at the block's level ends it)
    p = work / 'comment.lm2'
    p.write_text('Demo:\n    first := @remember\n    remember:\n        y :int 3\n    # the next level\n    return: int\n',
                 encoding='utf-8')
    t7 = work / 'comment.tsv'
    table(t7, [['comment.lm2', '2', '    first := @remember', '3', '    remember:', 'no', 'no', 'no', '']])
    r = run(['--root', str(work), str(t7), '--write'])
    check('the block ends before the comment at its own level',
          p.read_text(encoding='utf-8') == 'Demo:\n    remember:\n        y :int 3\n    first := @remember\n    # the next level\n    return: int\n')
    # 8. the guard: a line inside a method's code is refused whatever its flags, and nothing is written
    q = work / 'body.lm2'
    q.write_text(DEMO, encoding='utf-8')
    t8 = work / 'body.tsv'
    table(t8, [['body.lm2', '2', '    first := @remember', '5', '    remember:', 'yes', 'no', 'no', 'in a method', 'body', 'A']])
    r = run(['--root', str(work), str(t8), '--write'])
    check('a body row is refused, not moved', r.returncode == 1 and 'refused 1' in r.stdout)
    check('a body row changes no file', q.read_text(encoding='utf-8') == DEMO)
    # 9. a data row whose class is neither A, B nor agreed is refused
    s = work / 'class.lm2'
    s.write_text(DEMO, encoding='utf-8')
    t9 = work / 'class.tsv'
    table(t9, [['class.lm2', '2', '    first := @remember', '5', '    remember:', 'no', 'no', 'no', '', 'data', 'C']])
    r = run(['--root', str(work), str(t9), '--write'])
    check('a data row of another class is refused', r.returncode == 1 and s.read_text(encoding='utf-8') == DEMO)
    # 10. the agreed class moves a data row
    u = work / 'agreed.lm2'
    u.write_text(DEMO, encoding='utf-8')
    t10 = work / 'agreed.tsv'
    table(t10, [['agreed.lm2', '2', '    first := @remember', '5', '    remember:', 'no', 'no', 'no', 'agreed by name', 'data',
                 'agreed']])
    r = run(['--root', str(work), str(t10), '--write'])
    check('an agreed data row moves', r.returncode == 0 and u.read_text(encoding='utf-8') == DEMO_OUT)
    # 11. a table without the data_body and class columns is refused at once
    v = work / 'old.tsv'
    v.write_text('file\tnaming_line\tnaming_text\tdecl_line\tdecl_text\tdangerous\tby_index\touter_binding\tnote\n'
                 'demo.lm2\t2\t    first := @remember\t5\t    remember:\tno\tno\tno\tmodel\n', encoding='utf-8')
    r = run(['--root', str(work), str(v)])
    check('a table without data_body and class is refused', r.returncode != 0 and 'data_body' in r.stderr)
    print('all checks passed in', work)


if __name__ == '__main__':
    main()
