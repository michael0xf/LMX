# coder: give row files that have no .expected yet the AFTER block of an earlier run of the SAME program body (the
# comment header may differ): the program body (the text after the comment lines) of the row file and of the run's
# source must be byte-equal. The expectation is the canonical dump of that run.
#   python -I take_expected.py ROW_DIR SOURCE_DIR RUN_DIR PREFIX ROW_NAME=SOURCE_NAME [ROW_NAME=SOURCE_NAME ...]
import io
import os
import sys

rowdir, srcdir, rundir, prefix = sys.argv[1:5]


def body(text):
    return '\n'.join(l for l in text.split('\n') if not l.lstrip().startswith('#'))


for pair in sys.argv[5:]:
    row_name, source_name = pair.split('=')
    row = io.open('%s/%s.lm3' % (rowdir, row_name), encoding='utf-8', newline='').read()
    source = io.open('%s/%s.lm3' % (srcdir, source_name), encoding='utf-8', newline='').read()
    assert body(row) == body(source), 'program bodies differ: ' + pair
    target = '%s/%s.expected' % (rowdir, row_name)
    assert not os.path.exists(target), 'the row has an expectation already: ' + row_name
    log = io.open('%s/%s%s/interp.log' % (rundir, prefix, source_name), encoding='utf-8', errors='replace').read()
    b = log.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
    e = log.index('GRAPH-AFTER-END', b)
    block = log[b:e].replace('\r\n', '\n')
    io.open(target, 'w', encoding='utf-8', newline='').write(block)
    print('%-34s program body equal to the run source | expected %2d lines' % (row_name, block.count('\n')))
