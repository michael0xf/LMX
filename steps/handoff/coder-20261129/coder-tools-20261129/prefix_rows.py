# coder: the same as probes_to_rows.py for run directories named PREFIX-NAME (row_on_set.py names them so): copy the
# source and take the AFTER block of the interpreter's log as the .expected dump.
#   python -I prefix_rows.py PROBE_DIR RUN_DIR PREFIX OUT_DIR NAME [NAME ...]
import io
import os
import sys

probe, run, prefix, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
for name in sys.argv[5:]:
    source = io.open(probe + '/' + name + '.lm3', encoding='utf-8', newline='').read()
    assert '\r' not in source and source.endswith('\n'), name
    text = io.open('%s/%s%s/interp.log' % (run, prefix, name), encoding='utf-8', errors='replace').read()
    begin = text.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
    end = text.index('GRAPH-AFTER-END', begin)
    block = text[begin:end].replace('\r\n', '\n')
    assert block.endswith('\n'), name
    io.open(out + '/' + name + '.lm3', 'w', encoding='utf-8', newline='').write(source)
    io.open(out + '/' + name + '.expected', 'w', encoding='utf-8', newline='').write(block)
    print('%-44s source %5d bytes | expected %2d lines' % (name, len(source.encode('utf-8')), block.count('\n')))
