# coder: give a tree row its canonical expectation from a measured run after checking the run against the values
# written before it: the three routes print the same AFTER block and the named lines stand in it exactly once.
#   python -I take_after.py RUN_DIR ROW_DIR NAME LINE [LINE ...]
import io
import sys

run, rows, name = sys.argv[1:4]
lines = sys.argv[4:]
block = None
for route in ('interp.log', 'native/run.log', 'forced/run.log'):
    text = io.open('%s/%s/%s' % (run, name, route), encoding='utf-8', errors='replace').read()
    b = text.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
    e = text.index('GRAPH-AFTER-END', b)
    current = text[b:e].replace('\r\n', '\n')
    if block is None:
        block = current
    assert current == block, '%s: the AFTER block of %s differs from the interpreter' % (name, route)
    assert 'graph: run answered' not in text and 'was stopped' not in text, '%s: %s does not end' % (name, route)
for line in lines:
    assert block.count(line + '\n') == 1, '%s: the AFTER block does not hold exactly once: %s' % (name, line)
source = io.open('%s/%s.lm3' % (rows, name), encoding='utf-8', newline='').read()
body_run = io.open('%s/%s/record.txt' % (run, name), encoding='utf-8', errors='replace').read()
assert '\r' not in source
io.open('%s/%s.expected' % (rows, name), 'w', encoding='utf-8', newline='').write(block)
print('%-28s three routes equal | %d expected lines | %d values checked' % (name, block.count('\n'), len(lines)))
